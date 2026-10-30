import argparse
import csv
import logging
import re
import subprocess
import sys
import time
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path
 
import requests
from bs4 import BeautifulSoup
 
URL = "https://okul.com.tr/aileler-icin/makaleleri/ozel-okul-fiyatlari-500"
DATA_SUBDIR = Path("InflationItems/Datas/10_Education/Private_Primary_School")
FILE_PREFIX = "private_primary_school"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; OzU-AI201-InflationResearch/1.0; academic research)",
    "Accept-Language": "tr-TR,tr;q=0.9",
}
MIN_PRICE, MAX_PRICE = 50_000, 5_000_000   # makul yıllık ilkokul ücreti sınırı (TL)
MIN_ROWS = 10                              # bunun altında çıkarsak sayfa yapısı bozulmuştur
CATEGORY_NUMBER = 10
SUB_CATEGORY_NUMBER = 1010201  # 1010201 = Private primary school fee
CSV_COLUMNS = [
    "product_name", "price", "category_number", "sub_category_number",
    "price_max", "yemek_ucreti", "kdv_dahil", "yemek_dahil",
    "okul", "kampus", "kademe", "donem", "kaynak_guncelleme", "url", "date",
]
 
log = logging.getLogger("private_primary_school")
 
 
# --------------------------------------------------------------------------- yardımcılar
def tr_lower(s):
    """Türkçe uyumlu küçük harf (İ/I sorunu)."""
    return s.replace("İ", "i").replace("I", "ı").lower()
 
 
def clean(s):
    return re.sub(r"\s+", " ", (s or "").replace("\xa0", " ")).strip()
 
 
NUM_RE = re.compile(r"\d[\d.,]*\d|\d")
 
 
def parse_number(tok):
    """'1.010.000' -> 1010000.0 ; '448.037,59' -> 448037.59 ; '577,675' -> 577675.0 ; belirsizse None."""
    tok = tok.strip(".,")
    has_dot, has_comma = "." in tok, "," in tok
    try:
        if has_dot and has_comma:
            last = max(tok.rfind("."), tok.rfind(","))
            dec = tok[last + 1:]
            ip = re.sub(r"[.,]", "", tok[:last])
            if len(dec) in (1, 2):
                return float(f"{ip}.{dec}")
            if len(dec) == 3:
                return float(ip + dec)
            return None
        if has_dot:
            if re.fullmatch(r"\d{1,3}(\.\d{3})+", tok):
                return float(tok.replace(".", ""))
            if re.fullmatch(r"\d+\.\d{1,2}", tok):
                return float(tok)
            return None
        if has_comma:
            if re.fullmatch(r"\d{1,3}(,\d{3})+", tok):
                return float(tok.replace(",", ""))
            if re.fullmatch(r"\d+,\d{1,2}", tok):
                return float(tok.replace(",", "."))
            return None
        return float(tok)
    except ValueError:
        return None
 
 
def extract_prices(text):
    """Hücre metninden (min, max) döndürür; bulunamazsa None. 1000'den küçük sayılar (yüzde, taksit) atılır."""
    values, bad = [], 0
    for tok in NUM_RE.findall(text or ""):
        v = parse_number(tok)
        if v is None:
            bad += 1
        elif v >= 1000:
            values.append(v)
    if bad:
        log.debug("Ayrıştırılamayan sayı parçası (%d adet): %r", bad, text)
    if not values:
        return None
    return min(values), max(values)
 
 
KDV_NEG = re.compile(
    r"kdv\s*(dahil\s*değil|hariç|dahil\s*edilmemiş|dahil\s*olmamakla|dahil\s*olmayan)|\+\s*kdv"
)
KDV_POS = re.compile(r"kdv\s*dahil")
 
 
def detect_kdv(cell_text, section_text):
    """'evet' | 'hayır' | 'bilinmiyor'. Hücredeki '+ KDV' her şeyi geçer; sonra bölüm metni."""
    c = tr_lower(cell_text or "")
    if KDV_NEG.search(c):
        return "hayır"
    t = tr_lower(section_text or "")
    if KDV_NEG.search(t):
        return "hayır"
    if KDV_POS.search(t):
        return "evet"
    return "bilinmiyor"
 
 
def period_start(text):
    m = re.search(r"(20\d{2})\s*[-–]\s*(20\d{2})", text or "")
    return int(m.group(1)) if m else None
 
 
def academic_start(today):
    return today.year if today.month >= 6 else today.year - 1
 
 
NOISE = re.compile(
    r"(20\d{2}\s*[-–]\s*20\d{2}|\b20\d{2}\b|Eğitim\s*[-–]?\s*Öğretim|Eğitim Dönemi|Yeni Kayıt|"
    r"Fiyatları|Fiyatlar|Ücretleri|Ücretler|Taksitli|Dönemi|\bYılı\b)",
    re.I,
)
 
 
GENERIC = {"eğitim", "öğretim", "yılı", "yeni", "kayıt", "ücreti", "ücret", "fiyat", "dönemi", "ve", "yemek", "ücretleri"}
 
 
def tidy_title(text, okul=""):
    t = NOISE.sub(" ", clean(text))
    t = clean(re.sub(r"[|:()\-–]+\s*$", "", t))
    if okul and tr_lower(t).startswith(tr_lower(okul)):
        t = clean(t[len(okul):])
    t = t.strip(" -–|:")
    if all(w in GENERIC for w in tr_lower(t).split()):  # geriye sadece genel kelimeler kaldıysa
        return ""
    return t
 
 
def okul_from_h2(h2_text):
    t = re.sub(r"\s*(Fiyatları|Fiyatlar|Fiyat Listesi|Ücretleri)\b.*$", "", clean(h2_text), flags=re.I)
    return clean(t)
 
 
def is_ilkokul(label, level_header=""):
    t = tr_lower(label)
    if "ilkokul" in t:
        return True
    # SEV tarzı: sütun başlığı "Sınıf", satırlar "1. Sınıf" ... "4. Sınıf"
    return bool(re.match(r"^\s*[1-4]\s*\.?\s*sınıf", t)) and "sınıf" in tr_lower(level_header)
 
 
# --------------------------------------------------------------------------- sayfa alma
def fetch_html(url, retries=3, timeout=45):
    last = None
    for i in range(1, retries + 1):
        try:
            r = requests.get(url, headers=HEADERS, timeout=timeout)
            r.raise_for_status()
            r.encoding = r.encoding or "utf-8"
            if "doğrulama" in r.text[:2000].lower() or "captcha" in r.text[:4000].lower():
                raise RuntimeError("Bot doğrulaması (CAPTCHA) ile karşılaşıldı, sayfa alınamadı.")
            return r.text
        except Exception as e:  # noqa: BLE001
            last = e
            log.warning("Deneme %d/%d başarısız: %s", i, retries, e)
            time.sleep(3 * i)
    raise RuntimeError(f"Sayfa alınamadı: {last}")
 
 
# --------------------------------------------------------------------------- HTML -> bölümler
def iter_blocks(root):
    for el in root.find_all(["h1", "h2", "h3", "h4", "p", "div", "table"]):
        if el.find_parent(["footer", "nav", "header"]):
            continue
        if el.find_parent("table"):
            continue
        if el.name == "div" and el.find(["p", "div", "table", "h1", "h2", "h3", "h4", "ul", "ol"]):
            continue
        yield el
 
 
def looks_like_caption(text):
    t = clean(text)
    if not t or len(t) > 140 or t.endswith("."):
        return False
    tl = tr_lower(t)
    if "iletişime geç" in tl:
        return False
    return bool(re.search(r"kampüs|dönem|fiyat|ücret", tl))
 
 
TEXTROW_RE = re.compile(r"ilkokul[^\d\n]{0,60}\d{1,3}[.,]\d{3}")
 
 
def build_sections(root):
    sections, cur, h3 = [], None, ""
    for el in iter_blocks(root):
        name = el.name
        if name == "h2":
            title = clean(el.get_text(" "))
            skip = bool(re.search(r"ortalama|sıkça|sss|yorum", tr_lower(title)))
            cur = {"h2": title, "okul": okul_from_h2(title), "skip": skip, "items": []}
            sections.append(cur)
            h3 = ""
            continue
        if cur is None:
            continue
        if name in ("h3", "h4"):
            h3 = clean(el.get_text(" "))
            cur["items"].append(("h", h3))
        elif name == "table":
            cur["items"].append(("table", el))
        else:  # p / yaprak div
            lines = [clean(x) for x in el.get_text("\n").split("\n")]
            lines = [x for x in lines if x]
            rows = [x for x in lines if TEXTROW_RE.search(tr_lower(x))]
            if rows:
                cur["items"].append(("textrows", rows))
            else:
                txt = clean(el.get_text(" "))
                if txt:
                    cur["items"].append(("p", txt, looks_like_caption(txt)))
    return sections
 
 
def table_rows(tbl):
    rows = []
    for tr in tbl.find_all("tr"):
        cells = [clean(c.get_text(" ")) for c in tr.find_all(["th", "td"])]
        if any(cells):
            rows.append(cells)
    return rows
 
 
EXCL_HDR = ("takviye", "kitap", "kırtasiye", "toplam", "yatılı", "yatakhane", "etüt", "kahvaltı",
            "bilgi", "taksit sayısı", "indirim", "servis")
 
 
def pick_columns(header):
    h = [tr_lower(c) for c in header]
    price = yemek = None
    yemek_dahil_hdr = False
    for i, c in enumerate(h):
        if "yemek" in c and "eğitim ve yemek" not in c:
            if yemek is None:
                yemek = i
            continue
        if any(x in c for x in EXCL_HDR):
            continue
        if "eğitim ve yemek" in c:
            yemek_dahil_hdr = True
        if price is None and (("eğitim" in c and ("ücret" in c or "fiyat" in c)) or c.startswith("fiyat")):
            price = i
    if price is None:  # örn. "Peşin Ödeme" / "Taksitli Ödeme"
        for i, c in enumerate(h):
            if i == yemek or any(x in c for x in EXCL_HDR):
                continue
            if re.search(r"peşin|taksitli|ücret|tutar|ödeme", c):
                price = i
                break
    return price, yemek, yemek_dahil_hdr
 
 
def has_header(row):
    joined = tr_lower(" ".join(row))
    return bool(re.search(r"seviye|kademe|sınıf|kampüs|eğitim|fiyat|ücret", joined)) and not re.search(r"\d{1,3}[.,]\d{3}", joined)
 
 
def find_caption(items, idx, style):
    """Tablo/metin satırı (items[idx]) için başlık/kampüs adı."""
    if style == "before":
        j = idx - 1
        if j >= 0 and items[j][0] == "p" and items[j][2]:
            return items[j][1]
        return ""
    for j in range(idx + 1, len(items)):
        it = items[j]
        if it[0] in ("table", "textrows", "h"):
            return ""
        if it[0] == "p":
            if it[2]:
                return it[1]
            if "iletişime geç" in tr_lower(it[1]) or len(it[1]) < 3:
                continue
            return ""
    return ""
 
 
def process_section(sec, target, rows_out, stats, url, updated):
    okul = sec["okul"]
    items = sec["items"]
    sec_period = period_start(sec["h2"])
    sec_text = " ".join(it[1] for it in items if it[0] == "p")
 
    first = next((i for i, it in enumerate(items) if it[0] in ("table", "textrows")), None)
    if first is None:
        return
    style = "before" if (first > 0 and items[first - 1][0] == "p" and items[first - 1][2]) else "after"
 
    cur_h = ""
    for idx, it in enumerate(items):
        if it[0] == "h":
            cur_h = it[1]
            continue
        if it[0] not in ("table", "textrows"):
            continue
 
        caption = find_caption(items, idx, style)
        eff = next((p for p in (period_start(caption), period_start(cur_h), sec_period) if p), None)
        if eff is not None and eff != target:
            stats["atlanan_donem"] += 1
            log.debug("Dönem uyuşmuyor (%s != %s), atlandı: %s | %s", eff, target, okul, caption or cur_h)
            continue
        donem = f"{target}-{target + 1}" if eff == target else "belirsiz"
        h_part = tidy_title(cur_h, okul) if cur_h else ""
        c_part = tidy_title(caption, okul)
        variant = " / ".join(x for x in (h_part, c_part) if x and tr_lower(x) != tr_lower(okul))
 
        candidates = []  # (label, price_cell, yemek_cell, kdv_cell_text, yemek_dahil, kaynak)
        if it[0] == "textrows":
            for line in it[1]:
                m = re.search(r"\d", line)
                label = clean(line[:m.start()]) if m else line
                candidates.append((label, line[m.start():] if m else "", "", line, "bilinmiyor", "metin", ""))
        else:
            trs = table_rows(it[1])
            if not trs:
                continue
            header = trs[0] if has_header(trs[0]) else None
            body = trs[1:] if header else trs
            level_hdr = header[0] if header else ""
            price_i, yemek_i, y_hdr = pick_columns(header) if header else (1, None, False)
            wide_i = None
            if header and price_i is None:
                for i, c in enumerate(header):
                    if tr_lower(c).strip() == "ilkokul":
                        wide_i = i
            if header and price_i is None and wide_i is None:
                stats["fiyat_kolonu_yok"] += 1
                log.warning("Fiyat sütunu bulunamadı: %s | %s | başlık=%s", okul, variant, header)
                continue
            for r in body:
                if wide_i is not None:  # satır = kampüs, sütun = kademe
                    if wide_i < len(r):
                        candidates.append(("İlkokul", r[wide_i], "", r[wide_i], "bilinmiyor", "tablo", r[0]))
                    continue
                if not r or not is_ilkokul(r[0], level_hdr):
                    continue
                pc = r[price_i] if price_i is not None and price_i < len(r) else ""
                yc = r[yemek_i] if yemek_i is not None and yemek_i < len(r) else ""
                if y_hdr:
                    yd = "evet"
                elif yemek_i is not None:
                    yd = "hayır"
                elif re.search(r"sadece yemek ücreti dahil", tr_lower(sec_text)):
                    yd = "evet"
                else:
                    yd = "bilinmiyor"
                label = r[0] if "ilkokul" in tr_lower(r[0]) else f"İlkokul {r[0]}"
                candidates.append((label, pc, yc, pc, yd, "tablo", ""))
 
        for label, pcell, ycell, kdv_cell, yd, kaynak, row_campus in candidates:
            pr = extract_prices(pcell)
            if not pr:
                stats["fiyat_yok"] += 1
                log.debug("Fiyat yok: %s | %s | %r", okul, label, pcell)
                continue
            pmin, pmax = pr
            if pmin < MIN_PRICE or pmax > MAX_PRICE:
                stats["makul_degil"] += 1
                log.warning("Makul olmayan fiyat atlandı: %s | %s | %r", okul, label, pcell)
                continue
            yr = extract_prices(ycell) if ycell else None
            ymin = yr[0] if yr else ""
            if yr and yr[0] > pmax:
                stats["yemek_buyuk"] += 1
                log.warning("Yemek ücreti > eğitim ücreti (sütunlar ters olabilir), atlandı: %s | %s", okul, label)
                continue
            kdv = detect_kdv(kdv_cell, sec_text + " " + caption)
            name_parts = [okul, variant, row_campus, label]
            seen, parts = set(), []
            for p in name_parts:
                p = clean(p)
                if p and tr_lower(p) not in seen:
                    seen.add(tr_lower(p))
                    parts.append(p)
            rows_out.append({
                "product_name": " | ".join(parts),
                "price": int(pmin) if pmin == int(pmin) else pmin,
                "price_max": int(pmax) if pmax == int(pmax) else pmax,
                "yemek_ucreti": int(ymin) if ymin != "" and ymin == int(ymin) else ymin,
                "kdv_dahil": kdv,
                "yemek_dahil": yd,
                "okul": okul,
                "kampus": " / ".join(x for x in (variant, row_campus) if x),
                "kademe": label,
                "donem": donem,
                "kaynak_guncelleme": updated,
                "url": url,
            })
            stats["kayit"] += 1
 
 
def parse_page(html, target, url=URL):
    soup = BeautifulSoup(html, "html.parser")
    root = soup.find("article") or soup.find("main") or soup
    m = re.search(r"Güncellenme:?\s*(\d{1,2}\s+[A-Za-zÇĞİÖŞÜçğıöşü]+\s+\d{4})", soup.get_text(" "))
    updated = clean(m.group(1)) if m else ""
    sections = build_sections(root)
    rows, stats = [], Counter()
    for sec in sections:
        if sec["skip"]:
            continue
        sp = period_start(sec["h2"])
        if sp is not None and sp != target:
            stats["atlanan_bolum"] += 1
            log.info("Bölüm atlandı (dönem %s): %s", sp, sec["h2"])
            continue
        process_section(sec, target, rows, stats, url, updated)
    # product_name tekilleştirme (deterministik)
    counts = Counter()
    for r in rows:
        counts[r["product_name"]] += 1
        if counts[r["product_name"]] > 1:
            r["product_name"] += f" #{counts[r['product_name']]}"
    return rows, stats, len(sections)
 
 
# --------------------------------------------------------------------------- repo / git / zamanlama
def find_repo_root():
    here = Path(__file__).resolve().parent
    for p in (here, *here.parents, Path.cwd(), *Path.cwd().parents):
        if (p / "InflationItems").is_dir():
            return p
    return Path.cwd()
 
 
def _git(root, *args):
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
 
 
def git_publish(root, path, message):
    """pull --rebase -> add -> commit (sadece bu dosya) -> push. Başarılıysa True."""
    r = _git(root, "pull", "--rebase", "--autostash")
    if r.returncode != 0:
        log.error("git pull başarısız: %s", (r.stderr or r.stdout).strip())
        return False
    rel = str(Path(path).resolve().relative_to(Path(root).resolve()))
    r = _git(root, "add", "--", rel)
    if r.returncode != 0:
        log.error("git add başarısız: %s", (r.stderr or r.stdout).strip())
        return False
    r = _git(root, "commit", "-m", message, "--", rel)
    if r.returncode != 0:
        if "nothing to commit" in (r.stdout + r.stderr).lower():
            log.info("Commit edilecek değişiklik yok.")
            return True
        log.error("git commit başarısız: %s", (r.stderr or r.stdout).strip())
        return False
    for attempt in (1, 2):
        r = _git(root, "push")
        if r.returncode == 0:
            log.info("git push tamam.")
            return True
        log.warning("git push başarısız (deneme %d): %s", attempt, (r.stderr or r.stdout).strip())
        _git(root, "pull", "--rebase", "--autostash")
    return False
 
 
def next_run(hhmm, now=None):
    now = now or datetime.now()
    h, m = (int(x) for x in hhmm.split(":"))
    nxt = now.replace(hour=h, minute=m, second=0, microsecond=0)
    return nxt if nxt > now else nxt + timedelta(days=1)
 
 
# --------------------------------------------------------------------------- ana akış
def run_once(a):
    """Bir tur: sayfayı al, ayrıştır, CSV yaz (ve istenirse git ile gönder). Başarılıysa True."""
    root = find_repo_root()
    out_dir = a.out_dir or (root / DATA_SUBDIR)
    today = date.today()
    target = a.donem or academic_start(today)
    debug_path = Path(f"debug_okul_com_tr_{today.isoformat()}.html")
    try:
        html = a.html.read_text(encoding="utf-8") if a.html else fetch_html(a.url)
    except Exception as e:  # noqa: BLE001
        log.error("%s", e)
        return False
    if a.save_html:
        debug_path.write_text(html, encoding="utf-8")
 
    rows, stats, n_sec = parse_page(html, target, a.url)
    log.info("Bölüm: %d | kayıt: %d | istatistik: %s", n_sec, len(rows), dict(stats))
    if len(rows) < a.min_rows:
        debug_path.write_text(html, encoding="utf-8")
        log.error("Yalnızca %d kayıt çıktı (en az %d bekleniyor). Sayfa yapısı değişmiş olabilir; "
                  "HTML %s dosyasına kaydedildi. CSV YAZILMADI.", len(rows), a.min_rows, debug_path)
        return False
 
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{FILE_PREFIX}_{today.isoformat()}.csv"  # YYYY-MM-DD zorunlu
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CSV_COLUMNS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            r["category_number"] = CATEGORY_NUMBER
            r["sub_category_number"] = SUB_CATEGORY_NUMBER
            r["date"] = today.isoformat()
            w.writerow({k: r.get(k, "") for k in CSV_COLUMNS})
    log.info("Yazıldı: %s (%d satır, %d okul)", out, len(rows), len({r['okul'] for r in rows}))
 
    if a.git:
        return git_publish(root, out, f"Add private primary school fee data {today.isoformat()}")
    return True
 
 
def main():
    ap = argparse.ArgumentParser(description="okul.com.tr özel ilkokul ücretleri scraper'ı")
    ap.add_argument("--out-dir", type=Path, help="Çıktı klasörü (varsayılan: <repo>/" + str(DATA_SUBDIR) + ")")
    ap.add_argument("--url", default=URL)
    ap.add_argument("--html", type=Path, help="Ağ yerine yerel HTML dosyası kullan (test)")
    ap.add_argument("--donem", type=int, help="Hedef eğitim yılı başlangıcı, örn. 2026 (2026-2027)")
    ap.add_argument("--min-rows", type=int, default=MIN_ROWS)
    ap.add_argument("--git", action="store_true", help="CSV'yi yazdıktan sonra git pull/commit/push yap")
    ap.add_argument("--schedule", metavar="HH:MM",
                    help="Her gün bu saatte (yerel saat) çalış; süreç sürekli açık kalır")
    ap.add_argument("--run-now", action="store_true", help="--schedule ile: önce hemen bir kez çalıştır")
    ap.add_argument("--save-html", action="store_true", help="Ham HTML'i debug için kaydet")
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args()
    logging.basicConfig(level=logging.DEBUG if a.verbose else logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s")
 
    if not a.schedule:
        sys.exit(0 if run_once(a) else 1)
 
    if not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", a.schedule):
        ap.error("--schedule HH:MM biçiminde olmalı, örn. 06:00")
    if a.run_now:
        run_once(a)
    while True:  # hata olsa bile döngü devam eder, ertesi gün tekrar dener
        nxt = next_run(a.schedule)
        log.info("Sonraki çalışma: %s", nxt.strftime("%Y-%m-%d %H:%M"))
        while datetime.now() < nxt:
            time.sleep(min(60, max(1, (nxt - datetime.now()).total_seconds())))
        try:
            ok = run_once(a)
        except Exception:  # noqa: BLE001
            log.exception("Beklenmeyen hata")
            ok = False
        if not ok:
            log.error("Bugünkü tur başarısız oldu; yarın tekrar denenecek.")
 
 
if __name__ == "__main__":
    main()
 
