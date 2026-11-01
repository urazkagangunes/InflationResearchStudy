"""
group10_inflation.py — Comprehensive TÜİK Group 10 (Education Services) CPI & Inflation Calculator

Calculates daily, 7-day, 15-day, and 30-day inflation metrics for TÜİK COICOP Group 10
(Education Services / Eğitim Hizmetleri) with official 2026 TÜİK basket weight: 2.0215%.

Official 2026 TÜİK COICOP Breakdown:
  10101 (1010101): Anaokulu ücreti (Preschool fee)                           [Weight: 0.2398%]
  10102 (1010201): Özel ilkokul ücreti (Private primary school fee)          [Weight: 0.4586%]
  10200 (1020001): Özel ortaokul ücreti (Private lower secondary school fee) [Weight: 0.27395%]
  10200 (1020002): Özel lise ücreti (Private upper secondary school fee)     [Weight: 0.27395%]
  10400 (1040001): Özel üniversite ücreti (Private university tuition fee)    [Weight: 0.7252%]
  10400 (1040002): Açıköğretim katkı ücreti (Open education contribution fee)[Weight: 0.0500%]
  Total Sub-category Weight: 2.0215% (100.0% of Group 10)

Methodology:
  1. Stage 1 dedup  – duplicate rows within a store are averaged.
  2. Matching       – current vs baseline snapshot matching on (canonical_key, subcat).
  3. Outlier filter – price changes > 80% excluded.
  4. Stage 2 dedup  – cross-store averaging per item.
  5. Metrics        – Dutot (basic index), Carli (avg inflation), Median,
                      and TÜİK official sub-weight weighted CPI.
"""

from __future__ import annotations

import argparse
import csv
import logging
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from statistics import median

# Path setup
_THIS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = next((p for p in _THIS_DIR.parents if (p / ".git").exists()), _THIS_DIR.parents[2])

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("Group10Inflation")

# Official 2026 TÜİK sub-category basket weights within Group 10 (Total: 2.0215%)
# Key: 7-digit item code or 5-digit group code
TUIK_SUB_WEIGHTS = {
    "1010101": ("Anaokulu ücreti (Preschool fee)", 0.2398),
    "1010201": ("Özel ilkokul ücreti (Private primary school fee)", 0.4586),
    "1020001": ("Özel ortaokul ücreti (Private lower secondary school fee)", 0.27395),
    "1020002": ("Özel lise ücreti (Private upper secondary school fee)", 0.27395),
    "1040001": ("Özel üniversite ücreti (Private university tuition fee)", 0.7252),
    "1040002": ("Açıköğretim öğrenci katkı ücreti (Open education fee)", 0.0500),
}

# Fallback store mapping for older files where sub_category_number might be missing
STORE_DEFAULT_SUBCAT = {
    "OkulComTr_Preschool": "1010101",
    "Preschool_Education": "1010101",
    "Primary_Education": "1010201",
    "Private_Primary_School": "1010201",
    "MajorChains_Primary": "1010201",
    "OkulComTr_Ortaokul": "1020001",
    "OkulComTr_Lise": "1020002",
    "Prestigious_HighSchools": "1020002",
    "Private_University": "1040001",
    "Top_Foundation_Universities": "1040001",
    "Open_Education": "1040002",
}

DATA_ROOT = _PROJECT_ROOT / "InflationItems/Datas/10_Education"
OUT_DIR = _PROJECT_ROOT / "Inflations/Datas/10_Education"

_NAME_ALIASES = ("product_name", "product name", "isim", "urun_adi", "name", "title", "school_name", "okul_adi")
_PRICE_ALIASES = ("price", "product cost", "fiyat", "normal_price", "tuition", "fee")


def _norm(text: str) -> str:
    """Normalize string for educational product matching."""
    s = text.lower().strip()
    s = s.replace("ı", "i").replace("ğ", "g").replace("ü", "u").replace("ş", "s").replace("ö", "o").replace("ç", "c")
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return " ".join(s.split())


def _parse_price(val: any) -> float | None:
    """Parses numeric price from various string formats (e.g. '₺295.000,00', '150,000 TL')."""
    if val is None:
        return None
    s = str(val).strip().replace("₺", "").replace("TL", "").replace("TRY", "").strip()
    if not s or s.startswith("-"):
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        p = float(s)
        return p if p > 0 else None
    except ValueError:
        return None


def _read_csv_file(fpath: Path, store: str) -> list[dict]:
    """Reads a CSV into list of standardized dicts with subcategory routing."""
    rows = []
    default_subcat = STORE_DEFAULT_SUBCAT.get(store, "1010101")
    try:
        with fpath.open(encoding="utf-8-sig", errors="ignore") as fh:
            reader = csv.reader(fh)
            first = next(reader, None)
            if not first:
                return []

            first_lower = [c.strip().strip('"').lower() for c in first]
            has_header = bool(set(first_lower) & set(_NAME_ALIASES)) and bool(set(first_lower) & set(_PRICE_ALIASES))

            subcat_idx = None
            if has_header:
                name_idx = next(i for i, a in enumerate(first_lower) if a in _NAME_ALIASES)
                price_idx = next(i for i, a in enumerate(first_lower) if a in _PRICE_ALIASES)
                if "sub_category_number" in first_lower:
                    subcat_idx = first_lower.index("sub_category_number")
            else:
                name_idx = 0
                price_idx = 1
                if len(first) >= 4 and len(first[3].strip()) >= 4:
                    subcat_idx = 3

            for line in reader:
                if len(line) <= max(name_idx, price_idx):
                    continue
                p = _parse_price(line[price_idx])
                if not p:
                    continue
                raw_name = line[name_idx].strip()
                c_key = _norm(raw_name)
                if not c_key:
                    continue

                actual_subcat = default_subcat
                if subcat_idx is not None and len(line) > subcat_idx:
                    raw_sc = line[subcat_idx].strip()
                    if raw_sc in TUIK_SUB_WEIGHTS:
                        actual_subcat = raw_sc
                    elif len(raw_sc) >= 3:
                        # Match prefix
                        for k in TUIK_SUB_WEIGHTS:
                            if k.startswith(raw_sc) or raw_sc.startswith(k[:3]):
                                actual_subcat = k
                                break

                # Additional heuristic for Kolejo which has both lise and ortaokul
                if "lise" in fpath.name.lower():
                    actual_subcat = "1020002"
                elif "ortaokul" in fpath.name.lower():
                    actual_subcat = "1020001"

                rows.append({
                    "product_name": raw_name,
                    "canonical_key": c_key,
                    "price": p,
                    "store": store,
                    "subcat": actual_subcat
                })
    except Exception as exc:
        logger.warning("[%s] Error reading %s: %s", store, fpath.name, exc)
    return rows


def load_all_group10_data(date_str: str) -> tuple[dict[tuple[str, str], tuple[str, float]], dict[str, int]]:
    """
    Loads all Group 10 datasets for date_str.
    Returns:
      - dict mapping (canonical_key, subcat) -> (sample_name, averaged_price)
      - dict counts per subcat
    """
    raw_by_store: dict[tuple[str, str, str], list[float]] = defaultdict(list)
    name_lookup: dict[tuple[str, str], str] = {}
    counts_by_subcat = {k: 0 for k in TUIK_SUB_WEIGHTS}

    if not DATA_ROOT.exists():
        return {}, counts_by_subcat

    for sdir in sorted(DATA_ROOT.iterdir()):
        if not sdir.is_dir():
            continue
        store_name = sdir.name
        matches = sorted(sdir.glob(f"*{date_str}*.csv"))
        for csv_path in matches:
            items = _read_csv_file(csv_path, store_name)
            for item in items:
                ck = item["canonical_key"]
                sc = item["subcat"]
                st = item["store"]
                if sc in counts_by_subcat:
                    counts_by_subcat[sc] += 1
                raw_by_store[(ck, sc, st)].append(item["price"])
                if (ck, sc) not in name_lookup:
                    name_lookup[(ck, sc)] = item["product_name"]

    if not raw_by_store:
        return {}, counts_by_subcat

    # Stage 1: within-store mean
    store_means: dict[tuple[str, str], list[float]] = defaultdict(list)
    for (ck, sc, st), prices in raw_by_store.items():
        store_means[(ck, sc)].append(sum(prices) / len(prices))

    # Stage 2: cross-store mean
    final_prices: dict[tuple[str, str], tuple[str, float]] = {}
    for (ck, sc), s_means in store_means.items():
        avg_price = sum(s_means) / len(s_means)
        final_prices[(ck, sc)] = (name_lookup.get((ck, sc), ck), avg_price)

    return final_prices, counts_by_subcat


def calculate_group10_inflation(target_date: str | None = None,
                                compare_date: str | None = None,
                                outlier_threshold: float = 80.0) -> None:
    """Calculates Group 10 inflation metrics for daily, 7d, 15d, and 30d intervals."""
    base_date = datetime.strptime(target_date, "%Y-%m-%d") if target_date else datetime.today()
    today_str = base_date.strftime("%Y-%m-%d")

    logger.info("Loading Group 10 data for current date: %s", today_str)
    curr_data, counts_curr = load_all_group10_data(today_str)
    if not curr_data:
        logger.warning("No data found for %s in %s. Aborting.", today_str, DATA_ROOT)
        return

    logger.info("Current snapshot: %d unique education items across Group 10.", len(curr_data))
    for sc, count in counts_curr.items():
        logger.info("   Sub-category %s (%s): %d raw items", sc, TUIK_SUB_WEIGHTS[sc][0], count)

    intervals = []
    if compare_date:
        intervals.append((compare_date, f"Custom ({compare_date})"))
    else:
        for days, label in [(1, "1d"), (7, "7d"), (15, "15d"), (30, "30d")]:
            c_date = (base_date - timedelta(days=days)).strftime("%Y-%m-%d")
            intervals.append((c_date, label))

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    summary_rows = []

    for comp_str, interval_label in intervals:
        logger.info("Comparing with baseline date: %s (%s)...", comp_str, interval_label)
        past_data, counts_past = load_all_group10_data(comp_str)
        if not past_data:
            logger.info("No data found for baseline date %s — skipping.", comp_str)
            continue

        # Match keys
        matched = []
        for (ck, sc), (name_c, price_c) in curr_data.items():
            if (ck, sc) in past_data:
                _, price_p = past_data[(ck, sc)]
                pct_change = ((price_c - price_p) / price_p) * 100
                if abs(pct_change) <= outlier_threshold:
                    matched.append({
                        "canonical_key": ck,
                        "subcat": sc,
                        "product_name": name_c,
                        "price_past": price_p,
                        "price_current": price_c,
                        "price_diff": price_c - price_p,
                        "pct_change": pct_change,
                    })

        if not matched:
            logger.warning("No matched products between %s and %s.", today_str, comp_str)
            continue

        # Basic Index (Dutot)
        sum_curr = sum(m["price_current"] for m in matched)
        sum_past = sum(m["price_past"] for m in matched)
        dutot_index = ((sum_curr / sum_past) - 1) * 100 if sum_past > 0 else 0.0

        # Carli Index (Arithmetic Mean of changes)
        carli_index = sum(m["pct_change"] for m in matched) / len(matched)

        # Median Index
        median_index = median([m["pct_change"] for m in matched])

        # TÜİK Sub-category Weighted Laspeyres Index
        subcat_changes: dict[str, list[float]] = defaultdict(list)
        for m in matched:
            subcat_changes[m["subcat"]].append(m["pct_change"])

        weighted_sum = 0.0
        covered_weight = 0.0
        for sc, (desc, w) in TUIK_SUB_WEIGHTS.items():
            if sc in subcat_changes and subcat_changes[sc]:
                sc_mean = sum(subcat_changes[sc]) / len(subcat_changes[sc])
                weighted_sum += sc_mean * w
                covered_weight += w

        tuik_weighted_cpi = (weighted_sum / covered_weight) if covered_weight > 0 else carli_index

        logger.info("--------------------------------------------------")
        logger.info("GROUP 10 INFLATION RESULTS [%s vs %s] (%s):", today_str, comp_str, interval_label)
        logger.info("  Matched Items Count  : %d", len(matched))
        logger.info("  Dutot (Basic) Index  : %+.2f%%", dutot_index)
        logger.info("  Carli (Avg) Index    : %+.2f%%", carli_index)
        logger.info("  Median Change        : %+.2f%%", median_index)
        logger.info("  TÜİK Weighted CPI    : %+.2f%% (Normalized basket weight: %.4f%% / 2.0215%%)",
                    tuik_weighted_cpi, covered_weight)
        for sc, (desc, w) in TUIK_SUB_WEIGHTS.items():
            if sc in subcat_changes:
                sc_mean = sum(subcat_changes[sc]) / len(subcat_changes[sc])
                logger.info("    -> Subcat %s (%s, w=%.4f%%): %+.2f%% (%d items)",
                            sc, desc.split('(')[0].strip(), w, sc_mean, len(subcat_changes[sc]))
        logger.info("--------------------------------------------------")

        summary_rows.append({
            "target_date": today_str,
            "compare_date": comp_str,
            "interval": interval_label,
            "matched_items": len(matched),
            "dutot_index": round(dutot_index, 4),
            "carli_index": round(carli_index, 4),
            "median_index": round(median_index, 4),
            "tuik_weighted_cpi": round(tuik_weighted_cpi, 4),
            "basket_weight_covered": round(covered_weight, 4),
        })

        # Save product-level matched details
        detail_path = OUT_DIR / f"group10_matched_{today_str}_vs_{comp_str}.csv"
        with open(detail_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=[
                "product_name", "subcat", "price_past", "price_current", "price_diff", "pct_change"
            ])
            writer.writeheader()
            for m in matched:
                writer.writerow({
                    "product_name": m["product_name"],
                    "subcat": m["subcat"],
                    "price_past": round(m["price_past"], 2),
                    "price_current": round(m["price_current"], 2),
                    "price_diff": round(m["price_diff"], 2),
                    "pct_change": round(m["pct_change"], 4),
                })

    if summary_rows:
        summary_path = OUT_DIR / "group10_inflation_summary.csv"
        existing_rows = []
        if summary_path.exists():
            with open(summary_path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                existing_rows = list(reader)

        # Merge and upsert
        keys = {(r["target_date"], r["compare_date"]) for r in summary_rows}
        merged = [r for r in existing_rows if (r["target_date"], r["compare_date"]) not in keys]
        merged.extend(summary_rows)

        with open(summary_path, "w", encoding="utf-8", newline="") as f:
            fieldnames = [
                "target_date", "compare_date", "interval", "matched_items",
                "dutot_index", "carli_index", "median_index", "tuik_weighted_cpi",
                "basket_weight_covered"
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for r in merged:
                writer.writerow(r)
        logger.info("Saved Group 10 inflation summary to %s", summary_path)


def main():
    parser = argparse.ArgumentParser(description="TÜİK Group 10 (Education) CPI Calculator")
    parser.add_argument("--date", type=str, default=None, help="Target date YYYY-MM-DD")
    parser.add_argument("--compare", type=str, default=None, help="Compare date YYYY-MM-DD")
    parser.add_argument("--outlier-threshold", type=float, default=80.0, help="Outlier threshold pct (default: 80)")
    args = parser.parse_args()

    calculate_group10_inflation(args.date, args.compare, args.outlier_threshold)


if __name__ == "__main__":
    main()
