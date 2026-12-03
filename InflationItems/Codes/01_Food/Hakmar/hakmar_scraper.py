# -*- coding: utf-8 -*-
"""
Hakmar Express - Gıda ve alkolsüz içecek fiyat scraper'ı (API ile, tarayıcısız)

Konum:       Bu dosya repoda InflationItems/Codes/01_Food/Hakmar/ klasöründe durmalı.

Çıktı (tek dosya, başka dosya yazılmaz):
  InflationItems/Datas/01_Food/Hakmar/hakmar_YYYY-MM-DD.csv   (tarih İstanbul saatine göre)
  -> product_name, price, category_number, sub_category_number
  (Grup 01'in ortak formatı, bkz. Codes/01_Food/coicop_food/README.md)

Çalışma mantığı:
  1. Menüden en alt kategoriler alınır, gıda dışı olanlar anahtar kelimeyle ayıklanır.
  2. Her kategori sayfa sayfa okunur (sayfa 0,5 sn arayla, tek tek). 429/5xx gelirse
     Retry-After kadar beklenir. Bir sayfa yine alınamazsa ya da kategoride sitenin
     söylediği (paging.totalRecords) kadar ürün gelmezse kategori yarım kaydedilmez,
     "başarısız" sayılır.
  3. Her başarılı kategoriden sonra günün CSV'si baştan yazılır (yarıda kesilirse veri kalır).
  4. Başarısız kategoriler 60 sn sonra bir kez daha denenir. Hâlâ eksik varsa listelenir
     ve program çıkış kodu 1 ile biter.
  5. Dosyaya yalnızca TÜİK kodu 01 (gıda ve alkolsüz içecek) ya da 0 (sepette karşılığı yok)
     olan ürünler yazılır; başka gruba düşen ürünler (05, 13 ...) atılır.
"""
import csv
import re
import sys
import time
from pathlib import Path
from urllib.parse import quote

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Codes/01_Food
import coicop_food  # noqa: E402
import coicop  # noqa: E402  (coicop_food bunu yolu ayarlayarak yükler; sepet listesi için)

API = "https://api.hakmarexpress.com.tr/api"
STORE = "Hakmar"
PREFIX = "hakmar"
TODAY = coicop_food.today()                               # İstanbul saatine göre
OUT_CSV = coicop_food.daily_path(STORE, PREFIX, TODAY)    # Datas/01_Food/Hakmar/hakmar_<tarih>.csv

SLEEP = 0.5
MAX_PAGES = 60              # kategori başına güvenlik sınırı (en büyük kategori ~6 sayfa)
MAX_RETRIES = 5
RETRY_BACKOFF = 5           # sn; her denemede iki katına çıkar (5, 10, 20, 40)
RETRY_BACKOFF_MAX = 60
FAILED_RETRY_PAUSE = 60     # başarısız kategorileri tekrar denemeden önce bekleme
MISSING_RATIO = 0.02        # ikinci okumadan sonra kategoride %2'ye kadar eksik kabul edilir (stok değişimi)
MISSING_MIN = 5             # küçük kategorilerde de en az 5 ürünlük eksik kabul edilir
MIN_ROW_RATIO = 0.8         # dünkü dosyanın %80'inden az satır olursa uyarı
KEEP_CATEGORIES = {"01", "0"}   # 01 = gıda ve alkolsüz içecek, 0 = sepette karşılığı yok

HEADERS = {
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "tr-TR,tr;q=0.9",
    "Cache-Control": "no-cache, no-store, must-revalidate",
    "Origin": "https://www.hakmarexpress.com.tr",
    "Referer": "https://www.hakmarexpress.com.tr/",
    "User-Agent": ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"),
}

# Bu kelimeleri içeren ANA kategoriler tamamen dışarıda kalır
MAIN_EXCLUDE = ["temizlik", "deterjan", "kisisel bakim", "kozmetik", "kagit", "ev",
                "evcil", "pet", "kedi", "kopek", "alkol", "sigara", "tutun", "kirtasiye",
                "elektronik", "oyuncak", "hirdavat", "tekstil", "giyim"]
# Bu kelimeleri içeren ALT kategoriler dışarıda kalır (ör. Bebek > Bebek Bezi)
LEAF_EXCLUDE = MAIN_EXCLUDE + ["bira", "sarap", "raki", "viski", "votka", "bezi", "bezleri", "mendil",
                               "sampuan", "bakim", "sac", "dis", "agiz", "parfum",
                               "deodorant", "tiras", "makyaj", "banyo", "camasir",
                               "bulasik", "hijyen", "pil", "ampul", "aksesuar", "pamuk"]

# Ana ürün listesi dışındaki "önerilen ürünler" bölümleri
SKIP_COMPONENTS = {"products-with-sections"}

session = requests.Session()
session.headers.update(HEADERS)


# ---------- yardımcılar ----------
def norm(s):
    s = (s or "").replace("I", "ı").replace("İ", "i").lower()
    for a, b in zip("çğıöşüâî", "cgiosuai"):
        s = s.replace(a, b)
    return " ".join(re.split(r"[^a-z0-9]+", s)).strip()


def has_kw(text, kws):
    padded = f" {norm(text)} "
    words = padded.split()
    for kw in kws:
        if " " in kw:
            if f" {kw} " in padded:
                return True
        elif any((w.startswith(kw) if len(kw) >= 4 else w == kw) for w in words):
            return True
    return False


class FetchError(Exception):
    """Bir istek tüm denemelere rağmen alınamadı ya da kategori eksik geldi."""


def _retry_wait(response, attempt):
    """Retry-After başlığı varsa ona uyar, yoksa 5, 10, 20, 40 sn bekler (en fazla 60)."""
    if response is not None:
        retry_after = response.headers.get("Retry-After", "").strip()
        if retry_after.isdigit():
            return min(float(retry_after), RETRY_BACKOFF_MAX)
    return min(RETRY_BACKOFF * 2 ** (attempt - 1), RETRY_BACKOFF_MAX)


def get_json(path, extra_headers=None):
    """API'den JSON alır. 429/403/5xx ve ağ hatalarında bekleyip tekrar dener;
    yine olmazsa FetchError fırlatır (yarım veri ile devam edilmez)."""
    last_error = ""
    for attempt in range(1, MAX_RETRIES + 1):
        r = None
        try:
            r = session.get(f"{API}/{path}", headers=extra_headers or {}, timeout=30)
            if r.status_code in (403, 429) or r.status_code >= 500:
                last_error = f"HTTP {r.status_code}"
            elif r.status_code >= 400:
                raise FetchError(f"HTTP {r.status_code}: {path}")
            else:
                return r.json()
        except (requests.RequestException, ValueError) as e:
            last_error = str(e)
        if attempt == MAX_RETRIES:
            break
        wait = _retry_wait(r, attempt)
        print(f"    ! {last_error} ({attempt}/{MAX_RETRIES}), {wait:.0f} sn sonra tekrar: {path}")
        time.sleep(wait)
    raise FetchError(f"{MAX_RETRIES} denemede alınamadı ({last_error}): {path}")


# ---------- TÜİK alt kategori eşleştirmesi ----------
# Her site kategorisi için kurallar sırayla denenir, ilk eşleşen kod yazılır.
# "a+b" = ürün adında hem a hem b geçmeli. "*" = kategori içindeki varsayılan kod.
# Hiçbir kurala uymayan ya da TÜİK listesinde karşılığı olmayan ürünler 0 alır.
SUBCAT_RULES = {
    "Sebze": [("lahana", "0117123"), ("carliston", "0117211"), ("biber", "0117215"),
              ("dereotu", "0119401"), ("maydanoz", "0119401"), ("maydonoz", "0119401"),
              ("domates", "0117241"), ("fasulye", "0117312"), ("gobek", "0117141"),
              ("kivircik", "0117141"), ("marul", "0117141"), ("ispanak", "0117151"),
              ("havuc", "0117410"), ("kabak", "0117253"), ("karnabahar", "0117131"),
              ("limon", "0116221"), ("yesil sogan", "0"), ("sogan", "0117431"),
              ("patates", "0117511"), ("patlican", "0117234"), ("mantar", "0117452"),
              ("salatalik", "0117222"), ("pirasa", "0117445"), ("turp", "0117416"),
              ("sarimsak", "0117421"), ("*", "0")],
    "Meyve": [("elma", "0116311"), ("muz", "0116121"), ("mandalina", "0116241"),
              ("portakal", "0116231"), ("nar", "0116591"), ("armut", "0116321"),
              ("ayva", "0116321"), ("uzum", "0116511"), ("seftali", "0116351"),
              ("cilek", "0116451"), ("kivi", "0116521"), ("kavun", "0116531"),
              ("karpuz", "0116541"), ("limon", "0116221"), ("*", "0")],
    "Beyaz Et": [("ciger", "0112401"), ("doner", "0112590"), ("*", "0112246")],
    "Kırmızı Et": [("kofte", "0112593"), ("*", "0112214")],
    "Et Şarküteri": [("sucuk", "0112311"), ("sosis", "0112511"), ("pilic+salam", "0112392"),
                     ("hindi+salam", "0112392"), ("salam", "0112312"),
                     ("kavurma", "0112593"), ("*", "0")],
    "Bal": [("*", "0118313")],
    "Helva, Tahin & Pekmez": [("tahin ve pekmez", "0"), ("petek", "0118313"),
                              ("pekmez", "0118397"), ("tahin", "0118408"),
                              ("peynir helva", "0"), ("kagit helva", "0"),
                              ("cekme helva", "0"), ("helva", "0118916"), ("*", "0")],
    "Kahvaltılık Gevrek": [("*", "0111401")],
    "Krem Çikolata & Ezmeler": [("fistik ezme", "0"), ("kakao", "0118593"),
                                ("nutella", "0118593"), ("krem", "0118593"),
                                ("findik ezme", "0118401"), ("*", "0")],
    "Peynir": [("krem", "0114504"), ("labne", "0114504"), ("ucgen", "0114504"),
               ("tulum", "0114503"), ("kasar", "0114502"), ("tost", "0114502"),
               ("kaskaval", "0114502"), ("cecil", "0114505"), ("orgu", "0114505"),
               ("tel", "0114505"), ("burgu", "0114505"), ("topi", "0114505"),
               ("lor", "0114505"), ("tava", "0114505"), ("anadolu", "0114505"),
               ("beyaz", "0114501"), ("ezine", "0114501"), ("salamura", "0114501"),
               ("surbeni", "0114501"), ("suzme", "0114501"),
               ("olgunlastirilmis", "0114501"), ("lokum", "0114501"), ("*", "0")],
    "Reçel & Marmelat": [("*", "0118391")],
    "Süt": [("devam sutu", "0"), ("cilek", "0114703"), ("kakao", "0114703"),
            ("muz", "0114703"), ("cikolata", "0114703"), ("icimino", "0114703"),
            ("kido", "0114703"), ("aroma", "0114703"), ("yarim yagli", "0114201"),
            ("1 5 yagli", "0114201"), ("0 5 yagli", "0114201"),
            ("2 5 yagli", "0114201"), ("*", "0114111")],
    "Tereyağı": [("*", "0115211")],
    "Yoğurt": [("puding", "0114701"), ("*", "0114601")],
    "Yumurta": [("*", "0114811")],
    "Zeytin": [("*", "0117476")],
    "Kaymak & Krema": [("pasta kremasi", "0119904"), ("*", "0114331")],
    "Margarin": [("*", "0115301")],
    "Fırından": [("kruvasan", "0111392"), ("kek", "0111392"), ("kizarmis ekmek", "0"),
                 ("simit", "0111399"), ("ekme", "0111311"), ("lavas", "0111311"),
                 ("tortilla", "0111311"), ("hamburger", "0111311"),
                 ("sandvic", "0111311"), ("denge", "0111311"), ("*", "0")],
    "Kuruyemiş": [("leblebi sekeri", "0"), ("karisik", "0"), ("kokteyl", "0"),
                  ("favori", "0"), ("kaju", "0"), ("antep fisti", "0116854"),
                  ("fisti", "0116886"), ("ceviz", "0116862"), ("badem", "0116811"),
                  ("findik", "0116843"), ("kabak cekirdeg", "0116891"),
                  ("leblebi", "0116897"), ("cekirdek", "0116898"),
                  ("aycekirdeg", "0116898"), ("*", "0")],
    "Cips": [("fisti", "0116886"), ("patlamis", "0"), ("*", "0117998")],
    "Çikolata, Gofret & Bar": [("protein", "0"), ("tahil bar", "0"), ("yulaf", "0"),
                               ("corny", "0"), ("nesfit", "0"), ("mixmey", "0"),
                               ("delly", "0"), ("tadimca", "0"), ("meyve bar", "0"),
                               ("koz helva", "0"), ("krem cikolata", "0118593"),
                               ("findik kremasi", "0118593"), ("cokokrem", "0118593"),
                               ("sut burger", "0111392"), ("kek", "0111392"),
                               ("pingui", "0111392"), ("bisk", "0111393"),
                               ("kraker", "0111394"), ("gofret", "0111396"),
                               ("gofrik", "0111396"), ("gofibon", "0111396"),
                               ("wafer", "0111396"), ("kitkat", "0111396"),
                               ("dido", "0111396"), ("cokonat", "0111396"),
                               ("*", "0118512")],
    "Bisküvi & Kek": [("protein", "0"), ("gofret", "0111396"), ("kraker", "0111394"),
                      ("crax", "0111394"), ("cizi", "0111394"), ("kek", "0111392"),
                      ("dankek", "0111392"), ("popkek", "0111392"), ("topkek", "0111392"),
                      ("paykek", "0111392"), ("kruvasan", "0111392"),
                      ("kuruvasan", "0111392"), ("browni", "0111392"),
                      ("donut", "0111392"), ("magma", "0111392"), ("luppo", "0111392"),
                      ("sut dilimi", "0111392"), ("rulo pasta", "0111392"),
                      ("kat kat tat", "0111392"), ("*", "0111393")],
    "Kraker": [("*", "0111394")],
    "Şekerleme": [("kayisi", "0116793"), ("lokum", "0118991"), ("pestil", "0"),
                  ("cokopestil", "0"), ("cevizli sucuk", "0"), ("pismaniye", "0"),
                  ("cezerye", "0"), ("sakiz", "0118994"), ("*", "0118995")],
    "Sakız": [("*", "0118994")],
    "Mısır & Pirinç Patlağı": [("*", "0")],
    "Makarna & Mantı": [("noodle", "0"), ("sehriye", "0111502"),
                        ("manti makarna", "0111501"), ("manti", "0119195"),
                        ("*", "0111501")],
    "Bakliyat": [("pirinc", "0111121"), ("bulgur", "0111192"), ("fasulye", "0117611"),
                 ("nohut", "0117632"), ("mercimek", "0117643"), ("*", "0")],
    "Sıvı Yağ": [("aycicek", "0115112"), ("zeytin", "0115131"), ("*", "0")],
    "Tuz, Baharat & Harç": [("nohut", "0117632"), ("kavurma", "0112593"),
                            ("limon tuzu", "0"), ("tuz", "0119311"),
                            ("karbonat", "0119902"), ("kus uzum", "0116711"),
                            ("hindistan cevizi", "0"), ("*", "0119402")],
    "Bulyon": [("*", "0")],
    "Meze, Hazır Yemek & Donuk": [("corba", "0119161"), ("su boreg", "0119192"),
                                  ("pizza", "0119145"), ("pilic", "0112590"),
                                  ("nugget", "0112590"), ("schnitzel", "0112590"),
                                  ("cig kofte", "0119195"), ("icli kofte", "0119195"),
                                  ("kuru patlican", "0"), ("doner", "0112593"),
                                  ("kofte", "0112593"), ("borek", "0119195"),
                                  ("manti", "0119195"), ("hingel", "0119195"),
                                  ("sarma", "0119195"), ("dolma", "0119195"),
                                  ("pilaki", "0119195"), ("lahmacun", "0119195"),
                                  ("salata", "0119195"), ("sandvic", "0119195"),
                                  ("pasta", "0111392"), ("tiramisu", "0111392"),
                                  ("trilece", "0111392"), ("sufle", "0111392"),
                                  ("haslanmis", "0117923"), ("*", "0")],
    "Sos": [("ketcap+mayonez", "0"), ("domates rende", "0117923"),
            ("ketcap", "0119396"), ("mayonez", "0119397"), ("sirke", "0119393"),
            ("*", "0")],
    "Un": [("galeta", "0"), ("pirinc", "0"), ("misir", "0"), ("*", "0111211")],
    "Şeker": [("kup", "0118122"), ("*", "0118121")],
    "Sağlıklı Yaşam Ürünleri": [("*", "0")],
    "Kuru Meyve & Sebze": [("uzum", "0116711"), ("hurma", "0116791"),
                           ("kayisi", "0116793"), ("*", "0")],
    "Konserve": [("ton", "0113315"), ("tursu", "0117992"), ("biber salca", "0"),
                 ("salca", "0117995"), ("hazir yemek", "0119195"), ("*", "0117923")],
    "Tatlı & Pasta Malzemeleri": [("danette", "0114701"), ("dolcia", "0114701"),
                                  ("puding", "0119904"), ("profiterol", "0111392"),
                                  ("sutlac", "0114701"), ("kazandibi", "0114701"),
                                  ("sutlu tatli", "0114701"), ("kabartma", "0119902"),
                                  ("maya", "0119902"), ("karbonat", "0119902"),
                                  ("santi", "0119904"), ("jel", "0119904"),
                                  ("pastaci kremasi", "0119904"), ("pasta", "0111392"),
                                  ("ekler", "0111392"), ("*", "0")],
    "Çay": [("*", "0123021")],
    "Kahve & Toz İçecek": [("krema", "0"), ("soguk kahve", "0"), ("salep", "0"),
                           ("limon", "0"), ("turk kahve", "0122011"),
                           ("filtre", "0122011"), ("*", "0122012")],
    "Enerji İçeceği": [("*", "0126002")],
    "Maden Suyu": [("*", "0125002")],
    "Gazsız İçecek": [("kefir", "0"), ("ayran", "0114605"), ("salgam", "0"),
                      ("soguk cay", "0123034"), ("ice tea", "0123034"),
                      ("fuse", "0123034"), ("bubble", "0"), ("limonata", "0126002"),
                      ("multi vitamin", "0126002"), ("*", "0121001")],
    "Gazlı İçecek": [("kola", "0126003"), ("cola", "0126003"), ("pepsi", "0126003"),
                     ("*", "0126002")],
    "Su": [("*", "0125001")],
    "Dondurma": [("kulah", "0"), ("*", "0118601")],
    "Bebek Maması": [("bebek sutu", "0119212"), ("devam sutu", "0119212"), ("*", "0")],
}
_RULES = {norm(k): v for k, v in SUBCAT_RULES.items()}

# Kurallardaki her kod TÜİK 2026 sepetinde olmalı (coicop_food ile aynı kontrol)
for _leaf, _rules in SUBCAT_RULES.items():
    for _kw, _code in _rules:
        if _code != "0" and _code not in coicop.BASKET:
            raise ValueError(f"SUBCAT_RULES['{_leaf}'] '{_kw}': {_code} 2026 sepetinde yok")


def _kw_in(kw, padded_name):
    return all(f" {part}" in padded_name for part in kw.split("+"))


def matching_rule(leaf_category, product_name):
    """Ürüne uyan ilk kural: (anahtar kelime, 7 haneli kod). Uyan kural yoksa (None, '0')."""
    rules = _RULES.get(norm(leaf_category))
    if not rules:
        return None, "0"
    padded = f" {norm(product_name)}"
    for kw, code in rules:
        if kw == "*" or _kw_in(kw, padded):
            return kw, code
    return None, "0"


def assign_subcategory(leaf_category, product_name):
    """Ürünün TÜİK 7 haneli kodunu döndürür; karşılık yoksa '0'."""
    return matching_rule(leaf_category, product_name)[1]


def codes_for(leaf_category, product_name):
    """(category_number, sub_category_number): kendi 7 haneli kodumuz varsa o,
    yoksa ortak coicop_food kuralları. Bir anahtar kelime kuralı bilinçli olarak "0"
    diyorsa (gıda ama sepette yok, ör. kaju) ve ortak kurallar 01 dışı bir kod verirse
    ürün atılmaz, "0" olarak kalır."""
    kw, code = matching_rule(leaf_category, product_name)
    if code != "0":
        return code[:2], code
    cat_no, sub_no = coicop_food.codes(product_name, leaf_category, STORE)
    if kw not in (None, "*") and cat_no not in KEEP_CATEGORIES:
        return coicop_food.NO_MATCH
    return cat_no, sub_no


# ---------- kategoriler ----------
def get_leaf_categories():
    data = get_json("home/initialize-v2")
    mains = data.get("category", {}).get("mainCategories", [])

    leaves = []

    def collect(cat, main_name, path):
        subs = cat.get("categories") or []
        if not subs:
            leaves.append({"main": main_name, "leaf": cat["name"], "path": path,
                           "slug": cat["slug"], "count": cat.get("productCount") or 0})
        for s in subs:
            collect(s, main_name, f"{path} > {s['name']}")

    for m in mains:
        if m.get("isDivider"):
            continue
        collect(m, m["name"], m["name"])

    rows = []
    for c in leaves:
        if has_kw(c["main"], MAIN_EXCLUDE):
            c["secildi"], c["neden"] = False, "ana kategori gıda dışı"
        elif has_kw(c["leaf"], LEAF_EXCLUDE):
            c["secildi"], c["neden"] = False, "alt kategori gıda dışı"
        else:
            c["secildi"], c["neden"] = True, ""
        rows.append(c)
    return [c for c in rows if c["secildi"]], rows


# ---------- ürünler ----------
def find_cards(obj, out, skip_sections):
    if isinstance(obj, dict):
        if skip_sections and obj.get("component") in SKIP_COMPONENTS:
            return
        if obj.get("component") == "product-card" and isinstance(obj.get("product"), dict):
            out.append(obj["product"])
            return
        for v in obj.values():
            find_cards(v, out, skip_sections)
    elif isinstance(obj, list):
        for v in obj:
            find_cards(v, out, skip_sections)


def read_pages(cat, products, seen):
    """Kategorinin tüm sayfalarını bir kez okur, yeni ürünleri products'a ekler ve
    sitenin bildirdiği ürün sayısını (paging.totalRecords) döndürür.
    Not: menüdeki productCount listelenmeyen ürünleri de sayar, o yüzden kullanılmaz."""
    slug = cat["slug"]
    total = None
    for page in range(1, MAX_PAGES + 1):
        data = get_json(f"home/slug/{slug}?", {
            "x-encoded-url": quote(f"{slug}?", safe=""),
            "x-page-number": str(page),
        })
        paging = data.get("paging") or {}
        total = paging.get("totalRecords", total)
        cards = []
        find_cards(data, cards, skip_sections=True)
        for p in cards:
            if p.get("id") not in seen:
                seen.add(p.get("id"))
                products.append(p)
        if not paging.get("hasNextPage"):
            break
        time.sleep(SLEEP)
    else:
        raise FetchError(f"{cat['path']}: {MAX_PAGES} sayfa sınırı aşıldı")
    if total is None:
        raise FetchError(f"{cat['path']}: sayfa bilgisi (paging) gelmedi, site yapısı değişmiş olabilir")
    return total


def fetch_category(cat):
    """Kategorinin tüm sayfalarını okur. Sitenin bildirdiği sayıdan az ürün gelirse
    kategoriyi bir kez daha okur: sıralama sayfalar okunurken kayabildiği için ilk
    turda kaçan ürünler ikinci turda gelir. Hâlâ eksik kalan, stok değişimi payından
    (en az MISSING_MIN, en çok toplamın MISSING_RATIO'su) fazlaysa ya da bir sayfa
    alınamazsa FetchError fırlatır."""
    products, seen = [], set()
    total = read_pages(cat, products, seen)
    if len(products) < total:
        time.sleep(SLEEP)
        total = read_pages(cat, products, seen)
    missing = total - len(products)
    if missing > max(MISSING_MIN, total * MISSING_RATIO):
        raise FetchError(f"{cat['path']}: sitede {total} ürün var, {len(products)} tanesi okunabildi")
    if missing > 0:
        print(f"    ~ {cat['path']}: sitede {total} ürün var, {len(products)} okundu "
              f"({missing} eksik, stok değişimi payı içinde)")
    return products


def write_csv(rows):
    """Günün CSV'sini baştan yazar (coicop_food.write_csv ile aynı kurallar: fiyat iki
    ondalık, adı ya da fiyatı olmayan satır atılır, aynı ad iki kez gelirse ilki kalır).
    Kendi TÜİK kodlarımızı koruyabilmek için coicop_food.write_csv yerine kullanılır."""
    seen, count = set(), 0
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_CSV, "w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(coicop_food.FIELDS)
        for name, price, cat_no, sub_no in rows:
            name = " ".join(str(name or "").split())
            price = coicop_food.parse_price(price)
            if not name or price is None or name in seen:
                continue
            seen.add(name)
            writer.writerow([name, f"{price:.2f}", cat_no, sub_no])
            count += 1
    return count


def previous_row_count():
    """Bugünden önceki son günün dosyası ve satır sayısı (yoksa None)."""
    pattern = re.compile(rf"{PREFIX}_\d{{4}}-\d{{2}}-\d{{2}}\.csv")
    earlier = sorted(p for p in OUT_CSV.parent.glob(f"{PREFIX}_*.csv")
                     if pattern.fullmatch(p.name) and p.name < OUT_CSV.name)
    if not earlier:
        return None
    with open(earlier[-1], encoding="utf-8-sig") as fh:
        return earlier[-1].name, max(sum(1 for _ in fh) - 1, 0)


def scrape(categories, rows, seen_ids, dropped):
    """Kategorileri sırayla okur, başarılı olanların ürünlerini rows'a ekler ve
    dosyayı yeniden yazar. Başarısız kategorileri döndürür."""
    failed = []
    for i, cat in enumerate(categories, 1):
        try:
            items = fetch_category(cat)
        except FetchError as e:
            print(f"[{i}/{len(categories)}] ! {e}")
            failed.append(cat)
            continue
        added = 0
        for p in items:
            pid = p.get("id")
            if pid in seen_ids or p.get("price") is None:
                continue
            seen_ids.add(pid)
            name = (p.get("name") or "").strip()
            cat_no, sub_no = codes_for(cat["leaf"], name)
            if cat_no not in KEEP_CATEGORIES:
                dropped.append((name, cat_no, sub_no, cat["path"]))
                continue
            rows.append((name, p["price"], cat_no, sub_no))
            added += 1
        write_csv(rows)
        print(f"[{i}/{len(categories)}] {cat['path']}: {len(items)} ürün, {added} yeni")
        time.sleep(SLEEP)
    return failed


def main():
    start = time.time()
    print("=" * 60)
    print(f"  Hakmar Express Gıda Scraper  |  {TODAY}")
    print("=" * 60)

    try:
        selected, all_leaves = get_leaf_categories()
    except FetchError as e:
        print(f"Kategori listesi alınamadı: {e}")
        sys.exit(1)
    print(f"\n{len(all_leaves)} alt kategori bulundu, {len(selected)} tanesi gıda/içecek olarak seçildi.")
    print()

    rows, seen_ids, dropped = [], set(), []
    failed = scrape(selected, rows, seen_ids, dropped)
    if failed:
        print(f"\n{len(failed)} kategori alınamadı, {FAILED_RETRY_PAUSE} sn sonra bir kez daha denenecek...")
        time.sleep(FAILED_RETRY_PAUSE)
        failed = scrape(failed, rows, seen_ids, dropped)

    count = write_csv(rows) if rows else 0

    if dropped:
        print(f"\n01 dışı koda düştüğü için atılan {len(dropped)} ürün:")
        for name, cat_no, sub_no, path in dropped:
            print(f"  {cat_no} {sub_no}  {name}  ({path})")

    previous = previous_row_count()
    if previous and count < previous[1] * MIN_ROW_RATIO:
        print(f"\n! UYARI: bugün {count} satır var, {previous[0]} dosyasında {previous[1]} vardı. "
              "Tarama eksik olabilir.")

    print("\n" + "=" * 60)
    print(f"  Toplam ürün : {count}")
    print(f"  Dosya       : {OUT_CSV if count else '(yazılmadı)'}")
    print(f"  Süre        : {time.time() - start:.0f} sn")
    print("=" * 60)

    if failed:
        print(f"\nHATA: {len(failed)} kategori eksik: " + ", ".join(c["path"] for c in failed))
        print("Scraper'ı baştan tekrar çalıştırın.")
        sys.exit(1)
    if not count:
        print("\nHATA: hiç ürün yazılamadı.")
        sys.exit(1)


if __name__ == "__main__":
    main()
