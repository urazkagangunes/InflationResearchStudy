# -*- coding: utf-8 -*-
"""
Şok Market - Gıda ve alkolsüz içecek fiyat scraper'ı (API ile, tarayıcısız)

Kurulum:     pip install requests pandas   (requirements.txt ile zaten kurulu)
Çalıştırma:  PyCharm'da sağ tık -> Run  ya da  python sok_market_scraper.py
Konum:       Bu dosya repoda InflationItems/Codes/01_Food/sok_market_scraper/ klasöründe durmalı.

Çıktı:
  InflationItems/Datas/01_Food/sok_market/sok_YYYY-MM-DD.csv
  -> price_name, price, category_number, subcategory_number

Oturum bilgisi (.env) GEREKMEZ: scraper her çalışmada Şok'un ana sayfasını açıp
sitenin her ziyaretçiye verdiği misafir oturumunu kendisi alır.
"""
import re
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Codes/01_Food
import coicop_food  # noqa: E402

BASE = "https://www.sokmarket.com.tr"
SEARCH_URL = f"{BASE}/api/v2/search"
STORE_ID = "13412"          # Sitenin varsayılan mağazası
APP_VERSION = "7f5219d9"    # Sitenin 24.10.2026'daki sürümü (gerekirse güncellenir)
PAGE_SIZE = 20
SLEEP = 0.5
MAX_PAGES = 200

# Tarih Türkiye saatine göre (sunucu UTC kullansa bile doğru gün yazılır)
TODAY = datetime.now(ZoneInfo("Europe/Istanbul")).date().isoformat()

# Script repoda InflationItems/Codes/01_Food/sok_market_scraper/ içinde durur;
# CSV, InflationItems/Datas/01_Food/sok_market/ içine sok_YYYY-MM-DD.csv olarak yazılır.
ITEMS_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = ITEMS_ROOT / "Datas" / "01_Food" / "sok_market"
DATA_DIR.mkdir(parents=True, exist_ok=True)
OUT_CSV = DATA_DIR / f"sok_{TODAY}.csv"

# True yapılırsa kontrol için ek dosya da yazılır (sitedeki kategori yolu, liste fiyatı vb.).
# Bu dosyayı repoya yüklemen gerekmez.
SAVE_EXTRA_FILES = False
DETAIL_CSV = DATA_DIR / f"sok_detayli_{TODAY}.csv"

# Şok'un gıda ve içecek ana kategorileri (sitedeki adres: <kod>-c-<id>)
CATEGORIES = [
    (1770, "Yemeklik Malzemeler"),
    (160, "Et & Tavuk & Şarküteri"),
    (20, "Meyve & Sebze"),
    (460, "Süt & Süt Ürünleri"),
    (890, "Kahvaltılık"),
    (20376, "Atıştırmalık"),
    (20505, "İçecek"),
    (1250, "Ekmek ve Pastane"),
    (1550, "Dondurulmuş Ürünler"),
    (31102, "Dondurma"),
    (20634, "Anne, Bebek ve Çocuk"),
]
# Bu ana kategorilerden sadece kategori yolunda bu kelimeler geçen ürünler alınır
ONLY_IF = {20634: ["mama"]}   # Anne-bebek: sadece bebek maması (bez, ıslak mendil vb. hariç)
# Kategori yolunda bu kelimeler geçen ürünler hiç alınmaz
EXCLUDE = ["alkol", "bira", "sarap", "raki", "viski", "votka", "likor", "sigara", "tutun",
           "kedi", "kopek", "evcil"]

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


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


def cookie(session, name):
    return next((c.value for c in session.cookies if c.name == name), None)


# ---------- TÜİK alt kategori eşleştirmesi ----------
# Anahtar: Şok'taki en alt kategori adı (kategori yolunun son parçası).
# Kurallar sırayla denenir, ilk eşleşen kod yazılır.
# "a+b" = ürün adında hem a hem b geçmeli. "*" = kategori içindeki varsayılan kod.
# Hiçbir kurala uymayan ya da TÜİK listesinde karşılığı olmayan ürünler 0 alır.
SUBCAT_RULES = {
    # Anne-bebek
    "Bebek Mama": [("bebek sutu", "0119212"), ("devam sutu", "0119212"), ("*", "0")],
    # Atıştırmalıklar
    "Bisküvi": [("kum seti", "0"), ("patlak", "0"), ("donut", "0111392"), ("*", "0111393")],
    "Cips": [("*", "0117998")],
    "Draje": [("lolipop", "0118995"), ("lollipop", "0118995"), ("*", "0118512")],
    "Gofret": [("kagit helva", "0"), ("hindistan cevizi toplari", "0"),
               ("ferrero", "0118512"), ("*", "0111396")],
    "Kek": [("*", "0111392")],
    "Kraker ve Tuzlu Bisküvi": [("tahil cipsi", "0117998"), ("rice up", "0"), ("*", "0111394")],
    "Kuruyemiş": [("soslu misir", "0"), ("misir kavurga", "0"), ("karisik", "0"),
                  ("kaju", "0"), ("antep fisti", "0116854"), ("siirt fisti", "0116854"),
                  ("fisti", "0116886"), ("ceviz", "0116862"), ("badem", "0116811"),
                  ("findik", "0116843"), ("kabak cekirdeg", "0116891"),
                  ("leblebi", "0116897"), ("ay cekirdeg", "0116898"),
                  ("cekirdek", "0116898"), ("*", "0")],
    "Light Ürünler ve Protein Bar": [("*", "0")],
    "Sakız": [("oyuncakli", "0"), ("*", "0118994")],
    "Çikolata": [("granola", "0"), ("pirinc bari", "0"), ("grissini", "0"),
                 ("sekerli", "0118995"), ("petito", "0111392"), ("gofret", "0111396"),
                 ("bisk", "0111393"), ("*", "0118512")],
    "İkramlık Ürünler": [("*", "0118995")],
    "Şekerleme": [("pismaniye", "0"), ("pestil", "0"), ("kus lokum", "0118991"),
                  ("*", "0118995")],
    # Dondurma
    "Buz": [("*", "0")],
    "Kap Dondurma": [("kulah", "0"), ("*", "0118601")],
    "Tek Dondurma": [("kulah", "0"), ("*", "0118601")],
    "Çoklu Paket": [("kulah", "0"), ("*", "0118601")],
    # Dondurulmuş ürünler
    "Dondurulmuş Deniz Ürünleri": [("somon", "0113121"), ("*", "0")],
    "Dondurulmuş Et Ürünleri": [("pilic", "0112590"), ("kofte", "0112593"), ("*", "0")],
    "Dondurulmuş Hamur İşleri": [("milfoy", "0"), ("sogan halka", "0"),
                                 ("baklava", "0111398"), ("tiramisu", "0111392"),
                                 ("manti", "0119195"), ("borek", "0119195"),
                                 ("icli kofte", "0119195"), ("pide", "0119195"),
                                 ("lahmacun", "0119195"), ("lazanya", "0119195"),
                                 ("*", "0")],
    "Dondurulmuş Pasta ve Tatlı": [("kunefe", "0"), ("pasta", "0111392"), ("*", "0")],
    "Dondurulmuş Pizzalar": [("tost", "0119195"), ("*", "0119145")],
    "Dondurulmuş Sebze Meyve": [("*", "0")],
    # Ekmek ve pastane
    "Ekmek": [("*", "0111311")],
    "Galeta ve Grissini": [("*", "0")],
    "Hamur ve Pasta Malzemeleri": [("kabartma", "0119902"), ("maya", "0119902"),
                                   ("vanilin", "0"), ("toz kakao", "0"),
                                   ("puding", "0119904"), ("muhallebi", "0119904"),
                                   ("tavukgogsu", "0119904"), ("supangle", "0119904"),
                                   ("profiterol", "0119904"), ("asure", "0119904"),
                                   ("santi", "0119904"), ("pasta kremasi", "0119904"),
                                   ("damla cikolata", "0118512"), ("kuvertur", "0118512"),
                                   ("pasta alti", "0111392"), ("pastaban", "0111392"),
                                   ("pancake", "0111392"), ("*", "0")],
    "Katmer, Lavaş ve Bazlama": [("katmer", "0"), ("lavas", "0111311"),
                                 ("tortilla", "0111311"), ("protortilla", "0111311"),
                                 ("piadina", "0111311"), ("*", "0")],
    "Kurabiye, Kuruvasan, Simit": [("beze", "0111392"), ("gevreg", "0111399"),
                                   ("gevrek", "0111399"), ("*", "0111393")],
    "Paketli Ekmekler": [("*", "0111311")],
    "Unlu Mamüller": [("yufka", "0"), ("gozleme", "0"), ("kadayif", "0"),
                      ("kurabiye", "0111393"), ("beypazari kurusu", "0111393"),
                      ("simit", "0111399"), ("sandvic", "0111311"),
                      ("hamburger", "0111311"), ("kanepe", "0111311"), ("*", "0")],
    # Et, tavuk, şarküteri
    "Beyaz Et": [("ciger", "0112401"), ("schnitzel", "0112590"), ("nugget", "0112590"),
                 ("tenders", "0112590"), ("kofte", "0112590"), ("doner", "0112590"),
                 ("*", "0112246")],
    "Paketli Beyaz Et": [("*", "0112590")],
    "Füme Ürünler": [("sucuk", "0112311"), ("*", "0")],
    "Jambon Ürünleri": [("*", "0")],
    "Kavurma": [("*", "0112593")],
    "Kırmızı Et": [("fume", "0"), ("doner", "0112593"), ("*", "0112214")],
    "Pastırma": [("*", "0")],
    "Salam": [("pilic", "0112392"), ("hindi", "0112392"), ("*", "0112312")],
    "Sosis": [("*", "0112511")],
    "Sucuk": [("*", "0112311")],
    "Yumurta": [("bildircin", "0"), ("*", "0114811")],
    # Kahvaltılık
    "Bal": [("*", "0118313")],
    "Kahvaltılık Gevrek": [("*", "0111401")],
    "Kahvaltılık Soslar": [("*", "0")],
    "Kahve": [("krema", "0"), ("cream", "0"), ("coffee mate", "0"), ("nesquik", "0"),
              ("turk kahve", "0122011"), ("filtre", "0122011"), ("kapsul", "0122011"),
              ("*", "0122012")],
    "Krem Çikolata ve Ezme": [("fistik ezme", "0"), ("fistigi ezme", "0"),
                              ("krem fistik", "0"), ("surmix", "0"),
                              ("kakao", "0118593"), ("nutella", "0118593"),
                              ("cokokrem", "0118593"), ("krem", "0118593"),
                              ("findik ezme", "0118401"), ("*", "0")],
    "Reçel": [("*", "0118391")],
    "Tahin, Pekmez ve Helva": [("tahin ve pekmez", "0"), ("peynir helva", "0"),
                               ("helva", "0118916"), ("pekmez", "0118397"),
                               ("keciboynuzu", "0"), ("tahin", "0118408"), ("*", "0")],
    "Zeytin": [("zeytin ezme", "0"), ("*", "0117476")],
    "Çay": [("*", "0123021")],
    # Meyve ve sebze
    "Hurmalar": [("*", "0116791")],
    "Kurutulmuş Meyve ve Sebze": [("uzum", "0116711"), ("kayisi", "0116793"), ("*", "0")],
    "Meyve": [("muz", "0116121"), ("elma", "0116311"), ("armut", "0116321"),
              ("ayva", "0116321"), ("nar", "0116591"), ("kivi", "0116521"),
              ("uzum", "0116511"), ("seftali", "0116351"), ("cilek", "0116451"),
              ("kavun", "0116531"), ("karpuz", "0116541"), ("*", "0")],
    "Narenciye": [("limon", "0116221"), ("mandalina", "0116241"),
                  ("portakal", "0116231"), ("*", "0")],
    "Patates, Soğan, Sarımsak": [("patates", "0117511"), ("sarimsak", "0117421"),
                                 ("sogan", "0117431"), ("*", "0")],
    "Sebze": [("domates", "0117241"), ("salatalik", "0117222"), ("havuc", "0117410"),
              ("carliston", "0117211"), ("biber", "0117215"), ("patlican", "0117234"),
              ("kabak", "0117253"), ("karnabahar", "0117131"), ("lahana", "0117123"),
              ("ispanak", "0117151"), ("marul", "0117141"), ("kivircik", "0117141"),
              ("pirasa", "0117445"), ("fasulye", "0117312"), ("mantar", "0117452"),
              ("turp", "0117416"), ("*", "0")],
    "Yeşillikler ve Otlar": [("maydanoz", "0119401"), ("dereotu", "0119401"), ("*", "0")],
    # Süt ve süt ürünleri
    "Ayran": [("*", "0114605")],
    "Beyaz Peynir": [("maya", "0"), ("rokfor", "0"), ("peynir cubuk", "0"),
                     ("peynir top", "0"), ("*", "0114501")],
    "Kaymak ve Krema": [("*", "0114331")],
    "Kaşar Peynir": [("eritme", "0"), ("*", "0114502")],
    "Kefir": [("*", "0")],
    "Krem Peynir": [("*", "0114504")],
    "Margarin": [("*", "0115301")],
    "Süt": [("devam sutu", "0"), ("milkshake", "0114703"), ("muz", "0114703"),
            ("cikolata", "0114703"), ("cilek", "0114703"), ("kakao", "0114703"),
            ("bisk", "0114703"), ("balli", "0114703"), ("icimino", "0114703"),
            ("aroma", "0114703"), ("yarim yagli", "0114201"), ("yagsiz", "0114201"),
            ("sut 1 yagli", "0114201"), ("*", "0114111")],
    "Tatlı ve Puding": [("puding", "0114701"), ("danette", "0114701"),
                        ("sutlac", "0114701"), ("kazandibi", "0114701"),
                        ("kadife", "0114701"), ("ekler", "0111392"),
                        ("profiterol", "0111392"), ("cheesecake", "0111392"),
                        ("revani", "0111392"), ("*", "0")],
    "Tereyağ": [("*", "0115211")],
    "Yoğurt": [("*", "0114601")],
    "Yöresel Peynir": [("maya", "0"), ("mozzarella", "0"), ("tulum", "0114503"),
                       ("*", "0114505")],
    "Çocuk Ürünleri": [("*", "0114601")],
    # Yemeklik malzemeler
    "Bakliyat": [("fasulye", "0117611"), ("barbunya", "0117611"),
                 ("mercimek", "0117643"), ("nohut", "0117632"), ("bulgur", "0111192"),
                 ("*", "0")],
    "Fırından Sıcak": [("*", "0")],
    "Hazır Yemek-Meze": [("ton", "0113315"), ("tavuk burger", "0112590"),
                         ("doner", "0112590"), ("haslanmis", "0117923"),
                         ("kozlenmis", "0117923"), ("sarma", "0119195"),
                         ("pilaki", "0119195"), ("sandvic", "0119195"),
                         ("cig kofte", "0119195"), ("manti", "0119195"),
                         ("patlican salata", "0119195"), ("*", "0")],
    "Ketçap-Mayonez-Hardal": [("ketcap+mayonez", "0"), ("ketcap", "0119396"),
                              ("mayonez", "0119397"), ("*", "0")],
    "Konserve": [("*", "0117923")],
    "Makarna ve Mantı": [("noodle", "0"), ("kuskus", "0"), ("mac cheese", "0"),
                         ("sehriye", "0111502"), ("dolgusuz manti", "0111501"),
                         ("manti", "0119195"), ("*", "0111501")],
    "Mutfak Şeker": [("kup", "0118122"), ("*", "0118121")],
    "Pirinç ve Bulgur": [("mercimek", "0117643"), ("bulgur", "0111192"), ("*", "0111121")],
    "Salça": [("biber salca", "0"), ("domates rende", "0117923"), ("pure", "0"),
              ("salca", "0117995"), ("*", "0")],
    "Soslar": [("sirke", "0119393"), ("*", "0")],
    "Sıvı Yağlar": [("aycicek", "0115112"), ("zeytin", "0115131"), ("riviera", "0115131"),
                    ("sizma", "0115131"), ("*", "0")],
    "Turşu": [("*", "0117992")],
    "Tuz, Baharat": [("limon tuzu", "0"), ("tuz", "0119311"), ("karbonat", "0119902"),
                     ("*", "0119402")],
    "Tuz, Baharat, Bulyon ve Harç": [("limon tuzu", "0"), ("tuz", "0119311"),
                                     ("karbonat", "0119902"), ("kus uzum", "0116711"),
                                     ("hindistan cevizi", "0"), ("bulyon", "0"),
                                     ("dolmalik fistik", "0"), ("*", "0119402")],
    "Un": [("glutensiz", "0"), ("*", "0111211")],
    "Çorba": [("*", "0119161")],
    # İçecek
    "Boza ve Malt İçecekler": [("*", "0")],
    "Enerji İçeceği": [("*", "0126002")],
    "Fonksiyonel İçecekler": [("smoothie", "0121001"), ("milkshake", "0114703"), ("*", "0")],
    "Gazoz": [("*", "0126002")],
    "Granül İçecek": [("*", "0")],
    "Kola": [("*", "0126003")],
    "Limonata, Şalgam ve Şerbet": [("salgam", "0"), ("meyvelim", "0121001"),
                                   ("*", "0126002")],
    "Maden Suyu": [("frutti", "0126002"), ("*", "0125002")],
    "Meyve Suyu": [("*", "0121001")],
    "Salep ve Sıcak Çikolata": [("*", "0")],
    "Soğuk Kahve": [("*", "0")],
    "Soğuk Toz İçecekler": [("*", "0")],
    "Soğuk Çay": [("*", "0123034")],
    "Su": [("*", "0125001")],
}
# Aynı kurallar iki farklı ana kategoride aynı adla geçen alt kategoriler için de geçerli
SUBCAT_RULES["Hazır Yemek ve Meze"] = SUBCAT_RULES["Hazır Yemek-Meze"]
_RULES = {norm(k): v for k, v in SUBCAT_RULES.items()}


def _kw_in(kw, padded_name):
    return all(f" {part}" in padded_name for part in kw.split("+"))


def assign_subcategory(leaf_category, product_name):
    """Ürünün TÜİK 7 haneli kodunu döndürür; karşılık yoksa '0'."""
    rules = _RULES.get(norm(leaf_category))
    if not rules:
        return "0"
    padded = f" {norm(product_name)}"
    for kw, code in rules:
        if kw == "*" or _kw_in(kw, padded):
            return code
    return "0"


# ---------- oturum ----------
def make_session():
    """Ana sayfayı açıp sitenin verdiği misafir oturumunu alır."""
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept-Language": "tr-TR,tr;q=0.9"})
    r = s.get(f"{BASE}/", timeout=30)
    r.raise_for_status()
    sid, device = cookie(s, "X-Ecommerce-Sid"), cookie(s, "X-Ecommerce-Deviceid")
    if not sid or not device:
        raise RuntimeError("Şok ana sayfası oturum bilgisi vermedi (Sid/Deviceid çerezi yok).")
    s.headers.update({
        "Accept": "*/*",
        "Content-Type": "application/json",
        "Referer": f"{BASE}/",
        "X-App-Version": APP_VERSION,
        "X-Ecommerce-Deviceid": device,
        "X-Ecommerce-Sid": sid,
        "X-Platform": "WEB",
        "X-Service-Type": "MARKET",
        "X-Store-Id": STORE_ID,
    })
    return s


# ---------- ürünler ----------
def get_page(state, cat_id, page):
    params = {"cat": cat_id, "sort": "SCORE_DESC", "page": page, "size": PAGE_SIZE,
              "isOvenAvailable": "false", "pgt": "CATEGORY_LISTING"}
    for attempt in range(3):
        try:
            r = state["session"].get(SEARCH_URL, params=params, timeout=30)
            if r.status_code == 200:
                return r.json()
            print(f"    ! HTTP {r.status_code} (kategori {cat_id}, sayfa {page})")
            if r.status_code in (401, 403):
                # Oturum düşmüş olabilir: yenisini al ve tekrar dene
                print("    ! Oturum yenileniyor...")
                state["session"] = make_session()
        except Exception as e:
            print(f"    ! Hata ({attempt + 1}/3): {e}")
        time.sleep(2)
    return None


def fetch_category(state, cat_id):
    items, seen, empty_streak = [], set(), 0
    for page in range(MAX_PAGES):
        data = get_page(state, cat_id, page)
        if not data:
            break
        results = data.get("results") or []
        new = [it for it in results if it.get("id") not in seen]
        for it in new:
            seen.add(it.get("id"))
            items.append(it)
        if not results or len(results) < PAGE_SIZE:
            break                       # son sayfa
        empty_streak = 0 if new else empty_streak + 1
        if empty_streak >= 2:
            break                       # iki sayfa üst üste yeni ürün gelmedi
        time.sleep(SLEEP)
    return items


def parse(it):
    prod = it.get("product") or {}
    prices = it.get("prices") or {}
    discounted = (prices.get("discounted") or {}).get("value")
    original = (prices.get("original") or {}).get("value")
    crumbs = [b.get("label", "").strip()
              for b in ((it.get("sku") or {}).get("breadCrumbs") or [])]
    crumbs = [c for c in crumbs if c and c != "Market"]
    return {
        "id": prod.get("id") or it.get("id"),
        "name": (prod.get("name") or "").strip(),
        "price": discounted if discounted else original,
        "original": original,
        "crumbs": crumbs,
        "brand": (prod.get("brand") or {}).get("name"),
        "in_stock": it.get("hasStock"),
        "path": prod.get("path", ""),
    }


def main():
    start = time.time()
    print("=" * 60)
    print(f"  Şok Market Gıda Scraper  |  {TODAY}")
    print("=" * 60)

    state = {"session": make_session()}
    print("Misafir oturumu alındı.\n")

    rows, seen_ids, excluded = [], set(), Counter()
    for i, (cat_id, cat_name) in enumerate(CATEGORIES, 1):
        items = fetch_category(state, cat_id)
        added = 0
        for raw in items:
            p = parse(raw)
            if not p["name"] or not p["price"] or p["id"] in seen_ids:
                continue
            path = " > ".join(p["crumbs"])
            if has_kw(path, EXCLUDE) or (cat_id in ONLY_IF and not has_kw(path, ONLY_IF[cat_id])):
                excluded[path] += 1
                continue
            seen_ids.add(p["id"])
            added += 1
            rows.append({
                "price_name": p["name"],
                "price": float(p["price"]),
                "category_number": 1,
                "subcategory_number": assign_subcategory(p["crumbs"][-1] if p["crumbs"] else "", p["name"]),
                "ana_kategori": p["crumbs"][0] if p["crumbs"] else cat_name,
                "alt_kategori": p["crumbs"][-1] if p["crumbs"] else cat_name,
                "kategori_yolu": path,
                "urun_id": p["id"],
                "marka": p["brand"],
                "liste_fiyati": p["original"],
                "stokta": p["in_stock"],
                "url": f"{BASE}/{p['path']}",
                "tarih": TODAY,
            })
        print(f"[{i}/{len(CATEGORIES)}] {cat_name}: {len(items)} ürün okundu, {added} eklendi")
        time.sleep(SLEEP)

    if excluded:
        print("\nDışarıda bırakılan kategori yolları:")
        for path, n in excluded.most_common():
            print(f"  {n:4d}  {path}")

    if not rows:
        print("\nHiç ürün bulunamadı.")
        sys.exit(1)

    df = pd.DataFrame(rows)
    # Ortak 4 sütunlu format (coicop_food): kendi 7 haneli kodumuz varsa o, yoksa ortak kurallar.
    def kodlar(r):
        sub = str(r["subcategory_number"])
        if len(sub) == 7:
            return sub[:2], sub
        return coicop_food.codes(r["price_name"], r["alt_kategori"], "sok_market")
    df[["category_number", "sub_category_number"]] = df.apply(kodlar, axis=1, result_type="expand")
    df["product_name"] = df["price_name"]
    df[coicop_food.FIELDS].to_csv(OUT_CSV, index=False, encoding="utf-8-sig")
    if SAVE_EXTRA_FILES:
        df.to_csv(DETAIL_CSV, index=False, encoding="utf-8-sig")

    print("\n" + "=" * 60)
    print(f"  Toplam ürün : {len(df)}")
    print(f"  Dosya       : {OUT_CSV}")
    if SAVE_EXTRA_FILES:
        print(f"  Detaylı     : {DETAIL_CSV}")
    print(f"  Süre        : {time.time() - start:.0f} sn")
    print("=" * 60)


if __name__ == "__main__":
    main()