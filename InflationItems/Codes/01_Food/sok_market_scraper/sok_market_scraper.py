# -*- coding: utf-8 -*-
"""
Şok Market - Gıda ve alkolsüz içecek fiyat scraper'ı (API ile, tarayıcısız)

Kurulum:     pip install requests pandas   (requirements.txt ile zaten kurulu)
Çalıştırma:  PyCharm'da sağ tık -> Run  ya da  python sok_market_scraper.py
Konum:       Bu dosya repoda InflationItems/Codes/01_Food/sok_market_scraper/ klasöründe durmalı.

Çıktı (tek dosya, başka dosya yazılmaz):
  InflationItems/Datas/01_Food/sok_market/sok_YYYY-MM-DD.csv   (tarih İstanbul saatine göre)
  -> product_name, price, category_number, sub_category_number
  (Grup 01'in ortak formatı, bkz. Codes/01_Food/coicop_food/README.md)

Oturum bilgisi (.env) GEREKMEZ: scraper her çalışmada Şok'un ana sayfasını açıp
sitenin her ziyaretçiye verdiği misafir oturumunu kendisi alır.

Çalışma mantığı:
  1. Aşağıdaki gıda ana kategorileri sayfa sayfa (100'er ürün, tek tek) okunur.
     429/5xx gelirse Retry-After kadar beklenir; 401/403'te oturum yenilenir.
  2. Bir sayfa yine alınamazsa ya da sitenin bildirdiği (page.totalElements) kadar
     ürün gelmezse kategori yarım kaydedilmez, "başarısız" sayılır.
  3. Her başarılı kategoriden sonra günün CSV'si baştan yazılır.
  4. Başarısız kategoriler 60 sn sonra bir kez daha denenir. Hâlâ eksik varsa listelenir
     ve program çıkış kodu 1 ile biter.
  5. Dosyaya yalnızca TÜİK kodu 01 ya da 0 (sepette karşılığı yok) olan ürünler yazılır.
"""
import csv
import re
import sys
import time
from collections import Counter
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Codes/01_Food
import coicop_food  # noqa: E402
import coicop  # noqa: E402  (coicop_food bunu yolu ayarlayarak yükler; sepet listesi için)

BASE = "https://www.sokmarket.com.tr"
SEARCH_URL = f"{BASE}/api/v2/search"
STORE_ID = "13412"          # Sitenin varsayılan mağazası
APP_VERSION = "7f5219d9"    # Sitenin 24.10.2026'daki sürümü (gerekirse güncellenir)
STORE = "sok_market"
PREFIX = "sok"
TODAY = coicop_food.today()                               # İstanbul saatine göre
OUT_CSV = coicop_food.daily_path(STORE, PREFIX, TODAY)    # Datas/01_Food/sok_market/sok_<tarih>.csv

PAGE_SIZE = 100             # site 200'e kadar kabul ediyor; 100 ile en büyük kategori 6 sayfa
SLEEP = 0.5
MAX_PAGES = 200             # kategori başına güvenlik sınırı
MAX_RETRIES = 5
RETRY_BACKOFF = 5           # sn; her denemede iki katına çıkar (5, 10, 20, 40)
RETRY_BACKOFF_MAX = 60
FAILED_RETRY_PAUSE = 60     # başarısız kategorileri tekrar denemeden önce bekleme
MISSING_RATIO = 0.02        # ikinci okumadan sonra kategoride %2'ye kadar eksik kabul edilir (stok değişimi)
MISSING_MIN = 5             # küçük kategorilerde de en az 5 ürünlük eksik kabul edilir
MIN_ROW_RATIO = 0.8         # dünkü dosyanın %80'inden az satır olursa uyarı
KEEP_CATEGORIES = {"01", "0"}   # 01 = gıda ve alkolsüz içecek, 0 = sepette karşılığı yok

# Şok'un gıda ve içecek ana kategorileri (sitedeki adres: <kod>-c-<id>).
# Dışarıda kalanlar (2026-11 kontrolü): Kişisel Bakım, Temizlik, Kağıt, Evcil Dostlar,
# Elektronik, Giyim, Ev ve Yaşam; bunlarda gıda ürünü yok. "Yemek" (109602) sadece
# fırın servisli mağazalarda ürün gösteriyor, varsayılan mağazada boş.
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
# Bu ana kategorilerden sadece kategori yolunda bu kelimeler geçen ürünler alınır.
# Anne-bebek: sadece "Bebek Mama" ve "Bebek Bisküvisi" (bez, mendil, oyuncak vb. hariç)
ONLY_IF = {20634: ["bebek mama", "bebek biskuvisi"]}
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
class FetchError(Exception):
    """Bir istek tüm denemelere rağmen alınamadı ya da kategori eksik geldi."""


def _retry_wait(response, attempt):
    """Retry-After başlığı varsa ona uyar, yoksa 5, 10, 20, 40 sn bekler (en fazla 60)."""
    if response is not None:
        retry_after = response.headers.get("Retry-After", "").strip()
        if retry_after.isdigit():
            return min(float(retry_after), RETRY_BACKOFF_MAX)
    return min(RETRY_BACKOFF * 2 ** (attempt - 1), RETRY_BACKOFF_MAX)


def get_page(state, cat_id, page):
    """Bir kategori sayfasını alır. 429/5xx ve ağ hatalarında bekleyip tekrar dener,
    401/403'te oturumu yeniler; yine olmazsa FetchError fırlatır."""
    params = {"cat": cat_id, "sort": "SCORE_DESC", "page": page, "size": PAGE_SIZE,
              "isOvenAvailable": "false", "pgt": "CATEGORY_LISTING"}
    last_error = ""
    for attempt in range(1, MAX_RETRIES + 1):
        r = None
        try:
            r = state["session"].get(SEARCH_URL, params=params, timeout=30)
            if r.status_code == 200:
                return r.json()
            last_error = f"HTTP {r.status_code}"
            if r.status_code in (401, 403):
                # Oturum düşmüş olabilir: yenisini al ve tekrar dene
                print("    ! Oturum yenileniyor...")
                state["session"] = make_session()
            elif r.status_code != 429 and r.status_code < 500:
                raise FetchError(f"{last_error} (kategori {cat_id}, sayfa {page})")
        except (requests.RequestException, ValueError, RuntimeError) as e:
            last_error = str(e)
        if attempt == MAX_RETRIES:
            break
        wait = _retry_wait(r, attempt)
        print(f"    ! {last_error} ({attempt}/{MAX_RETRIES}), {wait:.0f} sn sonra tekrar "
              f"(kategori {cat_id}, sayfa {page})")
        time.sleep(wait)
    raise FetchError(f"{MAX_RETRIES} denemede alınamadı ({last_error}): kategori {cat_id}, sayfa {page}")


def read_pages(state, cat_id, items, seen):
    """Kategorinin tüm sayfalarını bir kez okur, yeni ürünleri items'a ekler ve
    sitenin bildirdiği ürün sayısını (page.totalElements) döndürür."""
    total = None
    for page in range(MAX_PAGES):
        data = get_page(state, cat_id, page)
        info = data.get("page") or {}
        total = info.get("totalElements", total)
        results = data.get("results") or []
        for it in results:
            if it.get("id") not in seen:
                seen.add(it.get("id"))
                items.append(it)
        if not results or page + 1 >= (info.get("totalPages") or 0):
            break                       # son sayfa
        time.sleep(SLEEP)
    else:
        raise FetchError(f"kategori {cat_id}: {MAX_PAGES} sayfa sınırı aşıldı")
    if total is None:
        raise FetchError(f"kategori {cat_id}: sayfa bilgisi gelmedi, site yapısı değişmiş olabilir")
    return total


def fetch_category(state, cat_id):
    """Kategorinin tüm sayfalarını okur. Sitenin bildirdiği sayıdan az ürün gelirse
    kategoriyi bir kez daha okur: sıralama (SCORE_DESC) sayfalar okunurken kayabildiği
    için ilk turda kaçan ürünler ikinci turda gelir. Hâlâ eksik kalan, stok değişimi
    payından (en az MISSING_MIN, en çok toplamın MISSING_RATIO'su) fazlaysa ya da bir
    sayfa alınamazsa FetchError fırlatır."""
    items, seen = [], set()
    total = read_pages(state, cat_id, items, seen)
    if len(items) < total:
        time.sleep(SLEEP)
        total = read_pages(state, cat_id, items, seen)
    missing = total - len(items)
    if missing > max(MISSING_MIN, total * MISSING_RATIO):
        raise FetchError(f"kategori {cat_id}: sitede {total} ürün var, {len(items)} tanesi okunabildi")
    if missing > 0:
        print(f"    ~ kategori {cat_id}: sitede {total} ürün var, {len(items)} okundu "
              f"({missing} eksik, stok değişimi payı içinde)")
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


def scrape(state, categories, rows, seen_ids, excluded, dropped):
    """Kategorileri sırayla okur, başarılı olanların ürünlerini rows'a ekler ve
    dosyayı yeniden yazar. Başarısız kategorileri döndürür."""
    failed = []
    for i, (cat_id, cat_name) in enumerate(categories, 1):
        try:
            items = fetch_category(state, cat_id)
        except FetchError as e:
            print(f"[{i}/{len(categories)}] ! {cat_name}: {e}")
            failed.append((cat_id, cat_name))
            continue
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
            leaf = p["crumbs"][-1] if p["crumbs"] else cat_name
            cat_no, sub_no = codes_for(leaf, p["name"])
            if cat_no not in KEEP_CATEGORIES:
                dropped.append((p["name"], cat_no, sub_no, path))
                continue
            rows.append((p["name"], p["price"], cat_no, sub_no))
            added += 1
        write_csv(rows)
        print(f"[{i}/{len(categories)}] {cat_name}: {len(items)} ürün okundu, {added} eklendi")
        time.sleep(SLEEP)
    return failed


def main():
    start = time.time()
    print("=" * 60)
    print(f"  Şok Market Gıda Scraper  |  {TODAY}")
    print("=" * 60)

    try:
        state = {"session": make_session()}
    except (requests.RequestException, RuntimeError) as e:
        print(f"HATA: misafir oturumu alınamadı: {e}")
        sys.exit(1)
    print("Misafir oturumu alındı.\n")

    rows, seen_ids, excluded, dropped = [], set(), Counter(), []
    failed = scrape(state, CATEGORIES, rows, seen_ids, excluded, dropped)
    if failed:
        print(f"\n{len(failed)} kategori alınamadı, {FAILED_RETRY_PAUSE} sn sonra bir kez daha denenecek...")
        time.sleep(FAILED_RETRY_PAUSE)
        failed = scrape(state, failed, rows, seen_ids, excluded, dropped)

    count = write_csv(rows) if rows else 0

    if excluded:
        print("\nDışarıda bırakılan kategori yolları:")
        for path, n in excluded.most_common():
            print(f"  {n:4d}  {path}")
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
        print(f"\nHATA: {len(failed)} kategori eksik: " + ", ".join(name for _, name in failed))
        print("Scraper'ı baştan tekrar çalıştırın.")
        sys.exit(1)
    if not count:
        print("\nHATA: hiç ürün yazılamadı.")
        sys.exit(1)


if __name__ == "__main__":
    main()