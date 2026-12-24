"""
daily_index_inflation.py — monthly inflation from store-weighted daily price indices.

A second method next to turkey_inflation.py (which it imports and does not change). Method: README.md.

    python Inflations/Codes/DailyIndex/daily_index_inflation.py                  # every month
    python Inflations/Codes/DailyIndex/daily_index_inflation.py --month 2026-11
    python Inflations/Codes/DailyIndex/daily_index_inflation.py --as-of 2026-12-17

Writes to Inflations/Datas/Final_Reports/ (or --out):
    daily_index_monthly.csv             headline per month
    daily_index_monthly_divisions.csv   the same per COICOP division
"""
from __future__ import annotations

import argparse
import hashlib
import logging
import os
import pickle
import re
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CODES = HERE.parent
ROOT = CODES.parent.parent
sys.path.insert(0, str(CODES))
import turkey_inflation as ti  # noqa: E402

DATAS = ROOT / "InflationItems" / "Datas"
AUDIT = ROOT / "InflationItems" / "Logs" / "Audit" / "daily_audit_history.csv"
OUT = ROOT / "Inflations" / "Datas" / "Final_Reports"
CACHE = Path(os.environ.get("DAILY_INDEX_CACHE", Path.home() / ".cache" / "inflation_daily_index"))
CACHE_VERSION = 1            # raise when the store-level calculation changes

FIRST_MONTH = "2026-03"
DAY = pd.Timedelta(days=1)
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")
CONTAINERS = {"productdata", "archive", "datas"}   # folders that hold a store's files, not stores
NAME_COLS = ["product_name", "price_name", "name", "isim", "ad", "ürün adı", "product name"]
PRICE_COLS = ["price", "price (tl)", "fiyat", "product_price", "product cost"]
CODE_COLS = ["sub_category_number", "subcategory_number"]

# Store index
LOG_OUTLIER = np.log(1 + ti._OUTLIER_THRESHOLD / 100.0)
MAX_GAP = 45                 # days of interpolation between two observations
MAX_ANCHOR_GAP = 100         # days between two monthly anchors
N_MIN = 3                    # products per subclass
MIN_LINK = {"01": 30}        # matched products needed for a comparison to count
MIN_LINK_DEFAULT = 10
MIN_CLASSIFIED = 0.40
AGG_LEVEL = {"03": 4}        # clothing names rarely say men/women, so use the 4-digit class
UNMATCHED = {"03"}           # compare all listed items, so new-season prices count
CELL_DIGITS, CELL_MIN = 7, 5

# Monthly figure
MIN_COVER = 0.5              # share of days a store needs in the selection window
MIN_DAYS = 0.9               # share of days a division needs
MATCH_RATIO, BREAK_PP = 0.5, 10.0   # broken scraper: products halve AND price moves > 10 %
ROSTER_DAYS = 14
# October and November 2026 use the fixed store selection of the December 2026 forecast report (stores
# in the daily audit on 17 Dec 2026, judged on 2 Oct – 1 Dec), so the division figures match it.
GAP_MONTHS = {"2026-06", "2026-07", "2026-08"}   # scraping gap, about 3 June – 11 August 2026
PUBLISHED = {m: ("2026-10-02", "2026-12-01", "2026-12-17") for m in ("2026-10", "2026-11")}

DIVISIONS = {p.name[:2]: p for p in sorted(DATAS.iterdir()) if p.is_dir() and re.match(r"^\d\d_", p.name)} \
    if DATAS.exists() else {}


def level(div: str) -> int:
    return AGG_LEVEL.get(div, 5)


def _load_tree() -> pd.DataFrame:
    t = pd.read_csv(CODES / "product-to-ctagory" / "tuik_cpi_categories_comma.csv", dtype=str, encoding="utf-8-sig")
    t["w"] = pd.to_numeric(t["weight"].str.replace(",", "."), errors="coerce")
    return t


TREE = _load_tree()
SUB_W = {r.code: r.w for r in TREE.itertuples() if len(r.code) == level(r.code[:2]) and r.w > 0}
DIV_W = pd.Series(SUB_W).groupby(lambda c: c[:2]).sum()
DIV_W = DIV_W / DIV_W.sum()


# ── Product name → TÜİK subclass (only for products without a usable code) ────
_STOP = {"diger", "urun", "urunu", "urunleri", "malzemeleri", "malzemesi", "icin", "ucreti",
         "hizmetleri", "hizmeti", "takimi", "eti", "vb", "vb.", "ve", "ile", "satilan",
         "yerlerde", "dahil", "turu", "turleri", "cesitleri"}
_QUALIFIERS = {"erkek", "kadin", "kiz", "cocuk", "bebek"}
_EXTRA = [   # common words missing from TÜİK's item names
    ("0312", ["jean", "kot", "bluz", "yelek", "sort", "bermuda", "atlet", "blazer", "trenckot",
              "hoodie", "kapri", "jogger", "boxer", "sutyen", "kulot", "body", "triko", "crop",
              "polo", "t-shirt", "tshirt", "tunik", "kimono", "palto", "parka", "pardesu",
              "sweat", "esofman", "takim"]),
    ("0313", ["sal", "kravat", "sapka", "bere", "eldiven", "atki", "fular", "papyon"]),
    ("0321", ["sneaker", "cizme", "sandalet", "loafer", "babet", "terlik", "makosen", "espadril",
              "ayakkabi", "bot"]),
]


def _token_regex(t: str) -> re.Pattern:
    # long words drop their last 2 letters so suffixed forms match (ayakkabisi → ayakkabi)
    stem = t[:-2] if len(t) >= 6 else t
    return re.compile(rf"\b{re.escape(stem)}" if len(stem) >= 4 else rf"\b{re.escape(stem)}\b")


@lru_cache(maxsize=None)
def _patterns() -> list[tuple[str, list[re.Pattern]]]:
    """(subclass, regexes that must all match), most specific first."""
    pats = []
    for code, name in TREE.loc[TREE.code.str.len() == 7, ["code", "turkish_name"]].itertuples(index=False):
        div = code[:2]
        for part in re.split(r",|/| ve ", re.sub(r"\(.*?\)", " ", name)):
            toks = [t for t in re.findall(r"[a-z0-9]+", ti._norm(part)) if t not in _STOP and len(t) >= 2]
            if div in AGG_LEVEL:
                toks = [t for t in toks if t not in _QUALIFIERS]
            if toks:
                pats.append((code[:level(div)], [_token_regex(t) for t in toks], sum(map(len, toks))))
    pats += [(target, [_token_regex(w)], len(w)) for target, words in _EXTRA for w in words]
    pats.sort(key=lambda p: -p[2])
    return [(c, r) for c, r, _ in pats if c in SUB_W]


@lru_cache(maxsize=None)
def _exact_map() -> dict[str, str]:
    m = pd.read_csv(CODES / "product-to-ctagory" / "product-category-map.csv", dtype=str)
    m["k"] = m["collected_string"].map(ti._norm)
    m = m.dropna(subset=["matched_category_code"]).drop_duplicates("k")
    return dict(zip(m["k"], m["matched_category_code"]))


def classify(names: list[str], div: str) -> dict[str, str | None]:
    exact, out, todo = _exact_map(), {}, []
    for n in dict.fromkeys(names):
        c = exact.get(n)
        if isinstance(c, str) and c[:2] == div:
            out[n] = c[:level(div)]
        else:
            todo.append(n)
    pats = [(c, r) for c, r in _patterns() if c[:2] == div]
    for n in todo:
        out[n] = next((c for c, regs in pats if all(r.search(n) for r in regs)), None)
    return out


# ── One store: files → log-index ──────────────────────────────────────────────
def store_of(rel: Path) -> str | None:
    dirs = rel.parts[:-1]
    if not dirs or any(p in ti._SKIP_SUBDIRS for p in dirs[1:]):
        return None
    return "/".join(p for p in dirs if p.lower() not in CONTAINERS) or None


def _load_file(f: Path) -> pd.DataFrame | None:
    try:
        df = pd.read_csv(f, dtype=str, on_bad_lines="skip", encoding="utf-8-sig")
    except Exception:
        return None
    cols = {c.strip().lstrip("\ufeff").lower(): c for c in df.columns}
    nc, pc, cc = (next((cols[o] for o in opts if o in cols), None) for opts in (NAME_COLS, PRICE_COLS, CODE_COLS))
    if nc is None or pc is None:
        return None
    out = pd.DataFrame({"key": df[nc].astype(str).map(ti._norm), "price": df[pc].map(ti._parse_price),
                        "code": df[cc].astype(str).str.strip() if cc else None})
    out = out[(out.key != "") & (out.key != "nan")].dropna(subset=["price"])
    return out if not out.empty else None


def _load_store(files: list[Path], div: str) -> dict[str, pd.DataFrame]:
    """date → DataFrame(index = product name; price, sub, cell). Same name twice in a day → median."""
    raw: dict[str, list[pd.DataFrame]] = {}
    for f in files:
        d = _load_file(f)
        if d is not None:
            raw.setdefault(DATE_RE.search(f.name).group(1), []).append(d)
    days = {}
    for date, parts in raw.items():
        g = pd.concat(parts).groupby("key").agg(price=("price", "median"), code=("code", "first"))
        c = g["code"].fillna("").astype(str).str.replace(r"\D", "", regex=True)
        lost = ~c.str.startswith(div) & ("0" + c).str.startswith(div)      # restore a dropped leading zero
        sub = c.where(~lost, "0" + c).str[:level(div)]
        g["sub"] = sub.where(sub.isin(SUB_W) & (sub.str[:2] == div))
        cell = c.where(c.str.startswith(div), "0" + c)
        g["cell"] = cell.where(cell.str.startswith(div) & (cell.str.len() >= CELL_DIGITS))
        days[date] = g.drop(columns="code")
    names = classify([n for g in days.values() for n in g.index[g["sub"].isna()]], div)
    for g in days.values():
        g["sub"] = g["sub"].fillna(pd.Series(g.index.map(names), index=g.index))
    return days


def _matched(p0: pd.DataFrame, p1: pd.DataFrame, sub_w: dict, min_link: int) -> tuple[float, int] | None:
    """Same products on both days: Jevons per subclass, subclasses weighted by TÜİK."""
    m = p1.join(p0[["price"]].rename(columns={"price": "p0"}), how="inner")
    m["lr"] = np.log(m["price"] / m["p0"])
    m = m[m["lr"].abs() <= LOG_OUTLIER]
    if len(m) < min_link:
        return None
    agg = m.dropna(subset=["sub"]).groupby("sub")["lr"].agg(["mean", "size"])
    agg = agg[agg["size"] >= N_MIN]
    if m["sub"].notna().mean() >= MIN_CLASSIFIED and len(agg):
        w = agg.index.map(sub_w).to_numpy(dtype=float)
        return float(np.log((w * np.exp(agg["mean"])).sum() / w.sum())), len(m)
    return float(m["lr"].mean()), len(m)


def _unmatched(p0: pd.DataFrame, p1: pd.DataFrame, sub_w: dict, min_link: int, lv: int) -> tuple[float, int] | None:
    """All listed products: geometric mean price per 7-digit item. Following only the same clothes
    tracks them into markdowns and never sees the new season's prices."""
    c0, c1 = (p.assign(lp=np.log(p["price"])).dropna(subset=["cell"]).groupby("cell")["lp"].agg(["mean", "size"])
              for p in (p0, p1))
    j = c0.join(c1, lsuffix="0", rsuffix="1", how="inner")
    j = j[(j["size0"] >= CELL_MIN) & (j["size1"] >= CELL_MIN)]
    j = j.assign(lr=j["mean1"] - j["mean0"], g=j.index.str[:lv])
    j = j[(j["lr"].abs() <= LOG_OUTLIER) & j["g"].isin(sub_w)]
    n = int(j[["size0", "size1"]].min(axis=1).sum())
    if j.empty or n < min_link:
        return None
    g = j.groupby("g")["lr"].mean()
    w = g.index.map(sub_w).to_numpy(dtype=float)
    return float(np.log((w * np.exp(g)).sum() / w.sum())), n


def _store_levels(days: dict[str, pd.DataFrame], div: str) -> tuple[dict[str, tuple[int, float]], list[tuple[str, int]]]:
    """{date: (segment, log level)} and [(date, matched products)]. Each day is compared with the
    store's first day of that month, and those first days are chained month to month."""
    sub_w = {c: w for c, w in SUB_W.items() if c[:2] == div}
    min_link = MIN_LINK.get(div, MIN_LINK_DEFAULT)

    def rel(a: str, b: str):
        r = _unmatched(days[a], days[b], sub_w, min_link, level(div)) if div in UNMATCHED else None
        return r if r is not None else _matched(days[a], days[b], sub_w, min_link)

    def gap(a: str, b: str) -> int:
        return (pd.Timestamp(b) - pd.Timestamp(a)).days

    months: dict[str, list[str]] = {}
    for d in sorted(days):
        months.setdefault(d[:7], []).append(d)
    out, links = {}, []
    seg, lvl, prev = 0, 0.0, None
    for ds in months.values():
        a = ds[0]
        if prev is not None:
            res, base = (rel(prev, a) if gap(prev, a) <= MAX_ANCHOR_GAP else None), lvl
            if res is None:      # bridge from the last linked day before a gap
                last = max((d for d in out if out[d][0] == seg), default=None)
                if last not in (None, prev) and gap(last, a) <= MAX_ANCHOR_GAP:
                    res = rel(last, a)
                    if res is not None:
                        base = out[last][1]
                        links.append((a, res[1]))
            else:
                links.append((a, res[1]))
            if res is None:
                seg, lvl = seg + 1, 0.0
            else:
                lvl = base + res[0]
        prev = a
        out[a] = (seg, lvl)
        for d in ds[1:]:
            res = rel(a, d)
            if res is not None:
                out[d] = (seg, lvl + res[0])
                links.append((d, res[1]))
    return out, links


def _store_task(div: str, store: str, files: list[Path]) -> tuple[str, str, dict, list]:
    sig = hashlib.sha256(repr((CACHE_VERSION, [(str(f.relative_to(DATAS)), f.stat().st_size) for f in files])).encode()).hexdigest()
    cf = CACHE / f"{div}_{hashlib.sha256(store.encode()).hexdigest()[:16]}.pkl"
    if cf.exists():
        try:
            c = pickle.loads(cf.read_bytes())
            if c["sig"] == sig:
                return div, store, c["levels"], c["links"]
        except Exception:
            pass                 # unreadable cache: compute again
    levels, links = _store_levels(_load_store(files, div), div)
    CACHE.mkdir(parents=True, exist_ok=True)
    tmp = cf.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_bytes(pickle.dumps({"sig": sig, "levels": levels, "links": links}))
    tmp.replace(cf)
    return div, store, levels, links


def _daily_returns(levels: dict[str, tuple[int, float]], days: pd.DatetimeIndex) -> pd.Series:
    """Daily % log changes; the level is interpolated over gaps of up to MAX_GAP days."""
    out = pd.Series(np.nan, index=days)
    obs = [(pd.Timestamp(d), s, v) for d, (s, v) in sorted(levels.items())]
    for (d0, s0, v0), (d1, s1, v1) in zip(obs[:-1], obs[1:]):
        n = (d1 - d0).days
        if s0 == s1 and n <= MAX_GAP:
            out[pd.date_range(d0 + DAY, d1)] = (v1 - v0) / n * 100
    return out


def build(as_of: str | None = None, workers: int = 6) -> tuple[dict[str, pd.DataFrame], dict[str, pd.DataFrame]]:
    """Per division: daily % log changes by store, and median matched products by store and month."""
    tasks: dict[tuple[str, str], list[Path]] = {}
    for div, folder in DIVISIONS.items():
        for f in sorted(folder.rglob("*.csv")):
            d, store = DATE_RE.search(f.name), store_of(f.relative_to(folder))
            if d and store and (as_of is None or d.group(1) <= as_of):
                tasks.setdefault((div, store), []).append(f)
    # largest first, so one big store is not left running alone at the end
    order = sorted(tasks, key=lambda k: -sum(f.stat().st_size for f in tasks[k]))
    print(f"{len(tasks)} stores, {sum(map(len, tasks.values()))} files, {workers} workers", flush=True)
    res: dict[str, dict] = {}
    with ProcessPoolExecutor(workers) as ex:
        futs = [ex.submit(_store_task, *k, tasks[k]) for k in order]
        for i, fu in enumerate(as_completed(futs), 1):
            div, store, levels, links = fu.result()
            res.setdefault(div, {})[store] = (levels, links)
            if i % 50 == 0:
                print(f"  {i}/{len(futs)} stores", flush=True)
    returns, matched = {}, {}
    for div, stores in sorted(res.items()):
        dates = [d for lv, _ in stores.values() for d in lv]
        if not dates:
            continue
        days = pd.date_range(min(dates), max(dates))
        r = pd.DataFrame({s: _daily_returns(stores[s][0], days) for s in sorted(stores)}, index=days)
        returns[div] = r.dropna(axis=1, how="all")
        lk = pd.DataFrame([(s, d[:7], n) for s, (_, ls) in stores.items() for d, n in ls], columns=["store", "m", "n"])
        matched[div] = lk.groupby(["store", "m"])["n"].median().unstack()
    return returns, matched


# ── Store weights (branch counts) ─────────────────────────────────────────────
@lru_cache(maxsize=None)
def _weights() -> pd.DataFrame:
    w = pd.concat([pd.read_csv(HERE / f"weights_{k}.csv", dtype={"division": str}) for k in ("food", "nonfood")],
                  ignore_index=True)
    w["division"] = w["division"].str.zfill(2)
    w["branch_count"] = pd.to_numeric(w["branch_count"], errors="coerce")
    unknown = w["branch_count"].isna() | (w["branch_count"] <= 0)
    for i, r in w[unknown].iterrows():     # unknown count: segment median, else division minimum
        known = w[(w.division == r.division) & ~unknown]
        seg = known.loc[known.segment == r.segment, "branch_count"]
        w.loc[i, "branch_count"] = seg.median() if len(seg) else known["branch_count"].min() if len(known) else 1.0
    return w


def store_weights(div: str, stores: list[str]) -> pd.Series:
    """Branch-count weights that keep each segment's share (discount, regional, …)."""
    names = [s.rsplit("/", 1)[-1] for s in stores]
    if len(set(names)) < len(names):
        names = list(stores)
    w = _weights()
    w = w[w.division == div].set_index("store_dir")
    if w.empty:
        return pd.Series(1.0 / len(stores), index=stores)
    x = pd.Series([w["branch_count"].get(n, np.nan) for n in names], dtype=float).fillna(w["branch_count"].median())
    seg = pd.Series([w["segment"].get(n, "unknown") for n in names])
    total = seg.map(w.groupby("segment")["branch_count"].sum()).fillna(0)
    out = total * x / x.groupby(seg).transform("sum")
    return pd.Series((out / out.sum()).to_numpy(), index=stores)


# ── Monthly inflation ─────────────────────────────────────────────────────────
def _pct(logsum: float) -> float:
    return float((np.exp(logsum / 100) - 1) * 100)


def _roster(div: str, returns: pd.DataFrame, as_of: str) -> set[str]:
    """Stores with a successful file in the ROSTER_DAYS days to as_of, per the daily audit."""
    a = pd.read_csv(AUDIT, encoding="utf-8-sig", dtype=str)
    a = a[(a["category"].str[:2] == div) & (a["date"] <= as_of)]
    if a.empty:
        return set()
    rel = a["subcategory"].fillna("").str.cat(a["store"], sep="/").str.strip("/")
    t = pd.to_datetime(a["date"])
    ok = (t > t.max() - ROSTER_DAYS * DAY) & (a["status"] == "SUCCESS")
    names = {store_of(Path(r) / "x.csv") for r in rel[ok]}
    # stores the audit lists by top folder while the files are one level down (Hepsiemlak/<city>)
    end = min(returns.index[-1], pd.Timestamp(as_of))
    recent = returns.loc[end - (ROSTER_DAYS - 1) * DAY:end].notna().any()
    return names | {s for s in returns if "/" in s and s.rsplit("/", 1)[0] in set(rel) and recent[s]}


def _is_broken(store: str, r: pd.DataFrame, matched: pd.DataFrame, months: list[pd.Period]) -> bool:
    """Matched products halve (or double) against the month before AND the price moves > 10 %."""
    for m in months:
        try:
            n0, n1 = matched.at[store, str(m - 1)], matched.at[store, str(m)]
        except KeyError:
            continue
        x = r.loc[(r.index > m.start_time) & (r.index <= (m + 1).start_time), store].sum()
        if np.isfinite(n0) and np.isfinite(n1) and min(n0, n1) < MATCH_RATIO * max(n0, n1) and abs(_pct(x)) > BREAK_PP:
            return True
    return False


def division_change(div: str, r: pd.DataFrame, matched: pd.DataFrame, month: pd.Period, end: pd.Timestamp,
                    basis: str, published: bool = True) -> tuple[float, int, list[str], pd.Series | None]:
    """(% change, stores used, broken stores dropped, daily % log changes).
    basis "average": mean level of the month / mean level of the month before (TÜİK's definition).
    basis "first":   1st of the next month / 1st of the month (the ASYU 2026 paper's windows);
                     for a month that is not over, only the daily changes so far."""
    first, nxt = month.start_time, (month + 1).start_time
    if basis == "first":
        base, stop, check = first, min(nxt, end), [month]
        if stop <= base:
            return np.nan, 0, [], None
    else:
        base, stop, check = (month - 1).start_time, min(nxt - DAY, end), [month - 1, month]
    cand, span = list(r.columns), (base + DAY, stop)
    if published and str(month) in PUBLISHED:
        s0, s1, as_of = PUBLISHED[str(month)]
        roster = _roster(div, r, as_of)
        cand, span = [s for s in cand if s in roster], (pd.Timestamp(s0), pd.Timestamp(s1))
        check = [pd.Period(s0, "M"), pd.Period(s1, "M") - 1]
    cover = r[cand].reindex(pd.date_range(*span)).notna().mean()
    keep = [s for s in cand if cover[s] >= MIN_COVER]
    broken = [s for s in keep if _is_broken(s, r, matched, check)]
    keep = [s for s in keep if s not in broken]
    if not keep:
        return np.nan, 0, broken, None
    x, w = r[keep].reindex(pd.date_range(base + DAY, stop)), store_weights(div, keep)
    daily = (x * w).sum(axis=1, min_count=1) / x.notna().mul(w).sum(axis=1).replace(0, np.nan)
    if daily.notna().mean() < MIN_DAYS:
        return np.nan, 0, broken, None
    if basis == "first":
        return (_pct(daily.sum()) if stop == nxt else np.nan), len(keep), broken, daily
    lvl = np.exp(pd.concat([pd.Series([0.0], index=[base]), daily.fillna(0).cumsum()]) / 100)
    return float((lvl[lvl.index >= first].mean() / lvl[lvl.index < first].mean() - 1) * 100), len(keep), broken, daily


def headline(changes: pd.Series) -> tuple[float, float]:
    """TÜİK-weighted mean over the divisions that have a value, and their share of the basket (%).
    Weights are renormalised: a missing division is left out, never counted as 0 %."""
    v = changes.dropna()
    w = DIV_W.reindex(v.index)
    return (float((v * w).sum() / w.sum()), float(w.sum() * 100)) if len(v) else (np.nan, 0.0)


def chained(daily: dict[str, pd.Series]) -> tuple[float, int]:
    """Chained inflation: (1 + d1)(1 + d2)…(1 + dn) − 1 in %, and n. d_t is the headline inflation of
    day t: the TÜİK-weighted mean of the divisions' daily % changes, weights renormalised per day."""
    if not daily:
        return np.nan, 0
    d = np.expm1(pd.DataFrame(daily) / 100)
    w = DIV_W.reindex(d.columns)
    day = (d * w).sum(axis=1, min_count=1) / d.notna().mul(w).sum(axis=1).replace(0, np.nan)
    return float(((1 + day.dropna()).prod() - 1) * 100), int(day.notna().sum())


def quality(month: pd.Period, end: pd.Timestamp, food_stores: int, coverage: float) -> str:
    if food_stores < 3 or coverage < 30:
        return "unusable"
    if end < month.end_time.normalize():
        return "provisional"
    return "weak" if food_stores < 10 or str(month) in GAP_MONTHS else "ok"


def monthly(returns: dict, matched: dict, months: list[str] | None = None,
            published: bool = True) -> tuple[pd.DataFrame, pd.DataFrame]:
    last = {d: r.dropna(how="all").index[-1] for d, r in returns.items()}
    newest = max(last.values())
    end = min(t for t in last.values() if t >= newest - 5 * DAY)   # last day the live divisions share
    rows, heads = [], []
    for m in pd.period_range(FIRST_MONTH, end, freq="M"):
        if months and str(m) not in months:
            continue
        days = {}
        for div, r in returns.items():
            row = {"month": str(m), "division": div, "weight": round(DIV_W[div] * 100, 4)}
            for basis, col in (("average", "avg"), ("first", "first")):
                v, n, bad, daily = division_change(div, r, matched[div], m, end, basis, published)
                if basis == "first" and daily is not None:
                    days[div] = daily
                row |= {f"mom_{col}": v, f"n_stores_{col}": n, f"broken_{col}": ";".join(bad)}
            rows.append(row)
        g = pd.DataFrame([x for x in rows if x["month"] == str(m)]).set_index("division")
        h = {"month": str(m), "data_until": str(min(end, m.end_time.normalize()).date())}
        for col in ("avg", "first"):
            v, cov = headline(g[f"mom_{col}"])
            food = int(g[f"n_stores_{col}"].get("01", 0))
            stop = end if col == "avg" else end - DAY          # "first" also needs the 1st of the next month
            h |= {f"mom_{col}": v, f"coverage_{col}": round(cov, 2), f"food_stores_{col}": food,
                  f"quality_{col}": quality(m, stop, food, cov)}
        ch, n = chained(days)
        h |= {"mom_chained": ch, "days_chained": n, "coverage_chained": round(DIV_W.reindex(list(days)).sum() * 100, 2)}
        heads.append(h)
    return pd.DataFrame(heads), pd.DataFrame(rows)


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description="Monthly inflation from store-weighted daily price indices")
    p.add_argument("--month", action="append", metavar="YYYY-MM", help="only this month (repeatable)")
    p.add_argument("--as-of", metavar="YYYY-MM-DD", help="ignore price files after this day")
    p.add_argument("--no-published", action="store_true",
                   help="select stores for Oct and Nov 2026 month by month, like every other month")
    p.add_argument("--workers", type=int, default=min(6, max(1, (os.cpu_count() or 2) - 2)))
    p.add_argument("--out", type=Path, default=OUT)
    a = p.parse_args(argv)
    logging.basicConfig(level=logging.ERROR)
    head, div = monthly(*build(a.as_of, a.workers), months=a.month, published=not a.no_published)
    if head.empty:
        sys.exit("No month to calculate.")
    a.out.mkdir(parents=True, exist_ok=True)
    for name, new, keys in (("daily_index_monthly.csv", head, ["month"]),
                            ("daily_index_monthly_divisions.csv", div, ["month", "division"])):
        f = a.out / name
        if a.month and f.exists():       # a partial run keeps the other months
            old = pd.read_csv(f, dtype={"division": str})
            new = pd.concat([old[~old["month"].isin(a.month)], new]).sort_values(keys)
        new.to_csv(f, index=False, float_format="%.6f")
        print("wrote", f)
    print(head.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
