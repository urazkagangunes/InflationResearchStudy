from __future__ import annotations
import argparse, csv, html, random, re, time, unicodedata
from datetime import datetime
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote
from urllib.robotparser import RobotFileParser
from email.utils import parsedate_to_datetime
from datetime import timezone
from zoneinfo import ZoneInfo
import requests

BASE = 'https://www.zuhalmuzik.com'
def find_repo_root(script_path: Path):
    for parent in script_path.resolve().parents:
        if (parent / "InflationItems").is_dir():
            return parent
    return None


REPO_ROOT = find_repo_root(Path(__file__))
OUT_DIR = (
    REPO_ROOT / "InflationItems" / "Datas" / "09_Recreation" / "Zuhal_Muzik"
    if REPO_ROOT is not None
    else Path.home() / "Downloads" / "Zuhal_Muzik_Category_Test"
)
DELAY_SECONDS = 2.0
REQUEST_TIMEOUT = 25
RETRY_BASE_SECONDS = 5
CRAWLER_USER_AGENT = 'InflationResearchStudy/1.0 (academic product-price research)'
LEAF_CATEGORIES = [
    'Dijital Duvar Piyanoları',
    'Dijital Taşınabilir Piyanolar',
    'Dijital Kuyruklu Piyanolar',
    'Piyano Taburesi',
    'Duvar Piyanoları',
    'Kuyruklu Piyanolar',
    'Silent Duvar Piyanoları',
    'Metronom',
    'Piyano Standları',
    'Piyano Pedalları',
    'Elektro Gitarlar',
    'Elektro Gitar Setleri',
    'Solak Elektro Gitarlar',
    'Akustik Gitarlar',
    'Elektro Akustik Gitarlar',
    'Solak Akustik Gitarlar',
    'Akustik Gitar Setleri',
    '12 Telli Akustik Gitarlar',
    'Akustik Bas Gitarlar',
    'Resonatör Gitarlar',
    'Elektro Klasik Gitarlar',
    '4/4 Klasik Gitarlar',
    '3/4 Klasik Gitarlar',
    '2/4 Klasik Gitarlar',
    'Solak Klasik Gitarlar',
    'Klasik Gitar Setleri',
    'Bas Gitarlar',
    'Solak Bas Gitarlar',
    'Bas Gitar Setleri',
    'Özel / Sınırlı Üretim Gitarlar',
    'Soprano Ukulele',
    'Concert Ukulele',
    'Tenor Ukulele',
    'Çocuk Gitarları',
    'Kısa Sap Bağlama',
    'Uzun Sap Bağlama',
    'Wireless Sistemler',
    'Gitar Standları',
    'Metronom ve Tuner',
    'Kapolar',
    'Gitar Askıları',
    'Temizlik ve Bakım Ürünleri',
    'Slide Yüzüğü',
    'Penalar',
    'Nota Sehpası',
    'Elektro Gitar Telleri',
    'Klasik Gitar Telleri',
    'Bas Gitar Telleri',
    'Akustik Gitar Telleri',
    'Diğer Enstrüman Telleri',
    'Gitar Aksam ve Yedek Parça',
    'Elektro Gitar Manyetikleri',
    'Bass Gitar Manyetikleri',
    'Akustik Enstrüman Manyetikleri',
    'Preamfiler',
    'Elektro Gitar Kılıfları',
    'Klasik Gitar Kılıfları',
    'Akustik Gitar Kılıfları',
    'Bas Gitar Kılıfları',
    'Bağlama Kılıfları',
    'Case',
    'Diğer Telli Enstrümanlar',
    'Akustik Davul Setleri',
    'Çocuklar İçin Davul Setleri',
    'Trampetler',
    'Floor Tomlar',
    'Tomlar',
    'Egzersiz Pedleri',
    'Susturucular ve Ringler',
    'Davul Anahtarları',
    'Akort Cihazları ve Metronomlar',
    'Ses Kesici Kulaklıklar',
    'Diğer Davul Aksesuarları',
    'Elektronik Davul Setleri',
    'Elektronik Davul Modülleri',
    'Elektronik Perküsyon',
    'Elektronik Davul Aksesuarları',
    'Elektronik Kick Pedleri',
    'Elektronik Trampet ve Tom Pedleri',
    'Elektronik Zil Pedleri',
    'Elektronik Hi-Hat Pedleri ve Pedalları',
    'Elektronik Davul Aksamları',
    'Elektronik Davul Triggerları',
    'Elektronik Davul Monitörleri ve Kulaklıkları',
    'Yeni Başlayanlar İçin 7 Elektronik Davul Modeli',
    'Congalar',
    'Bongo',
    'Djembe',
    'Cajonlar',
    'El Davulları',
    'Hangdrum ve Handpan',
    'Clave (Ritm Çubuğu)',
    'Plastik ve Ağaç Bloklar',
    'Tambourine',
    'Shaker',
    'Cabasa',
    'Caxixi',
    'Chimes',
    'Cowbell',
    'Guiro',
    'Maracas',
    'Agogo',
    'Vibra Slap',
    'Timballer',
    'Triangle (Çelik Üçgen)',
    'Zil Setleri',
    'Splash ve Bell',
    'Crash',
    'Ride',
    'China',
    'Hi-Hat',
    'Efekt Ziller',
    'Zil Aksesuarları',
    'Bagetler',
    'Fırçalar',
    'Rutelar',
    'Baget Aksesuarları',
    'Malletler ve Tokmaklar',
    'Deri Setleri',
    'Kick Derileri',
    'Trampet Derileri',
    'Tom ve Floor Tom Derileri',
    'File (Mesh) Deriler',
    'Bongo Derileri',
    'Conga Derileri',
    'Djembe Derileri',
    'Darbuka Derileri',
    'Diğer Deriler',
    'Aksam Setleri',
    'Kick Pedalları ve Aksesuarları',
    'Zil Sehpaları ve Bağlantı Kolları',
    'Hi-Hat Sehpaları ve Aksesuarları',
    'Trampet Sehpaları',
    'Tom Sehpaları ve Bağlantıları',
    'Davul Rackleri ve Aksesuarları',
    'Perküsyon Sehpaları ve Askıları',
    'Davul Tabureleri',
    'Kelepçeler ve Bağlantı Aparatları (Clamp)',
    'Perküsyon Setleri',
    'Ksilofon',
    'Metalofon',
    'Diğer Çocuk Perküsyonları',
    'Tibet Kaseleri',
    'Gonglar',
    'Doğa Sesleri ve Flütler',
    'Çanlar ve Diyapozon',
    'Davullar',
    'Telli Enstrümanlar',
    'Bando Trampetleri',
    'Bando Bas Davulları',
    'Diğer Bando Davulları',
    'Bando Askıları',
    'Bando Zilleri',
    'Bando Aksesuarları',
    'Davul Mikrofonları',
    'Akustik Davul Çanta ve Case',
    'Elektronik Davul Çanta ve Case',
    'Zil Taşıma Çantaları',
    'Baget Çantaları',
    'Aksam Taşıma Çantaları',
    'Perküsyon Çantaları',
    'Askı Sistemleri',
    'Trampet Telleri ve Gergi Mekanizmaları',
    'Bas Davul ve Floor Tom Bacakları',
    'Akort Vidaları ve Luglar',
    'Kasnaklar',
    'Davul Aksam Parçaları',
    'Perküsyon Aksam Parçaları',
    'Kick Pedal Parçaları',
    'Org & Eğitim Klavyeleri',
    'Arranger Klavye',
    'Synthesizer',
    'Performans & Workstation',
    'Ses Modülleri',
    'MIDI Klavyeler',
    'Klavye Amfileri',
    'Akordiyonlar',
    'Klavye Standları',
    'Klavye Taşıma Çantaları',
    'Klavye Pedalları',
    'Klavye Adaptörleri',
    'Ses Kartları',
    'Monitörler',
    'DJ Kontrol Cihazları',
    'Prodüksiyon Kontrol Cihazları',
    'DJ Kulaklıkları',
    'DJ Aksesuarları',
    'Kayıt Setleri',
    'Prodüksiyon Bilgisayarları',
    'Yayın Ses Kartı ve Mikser',
    'Yayın Mikrofonları',
    'Kayıt Cihazları',
    'Stand ve Aksesuar',
    'Kürsü Mikrofonları',
    'Condenser Mikrofonlar',
    'Dinamik Mikrofonlar',
    'Telsiz Mikrofonlar',
    'Mikrofon Aksesuarları',
    'USB Mikrofonlar',
    'Headset Mikrofonlar',
    'Yaka Mikrofonları',
    'Diğer Mikrofonlar',
    'Karaoke Mikrofonları',
    'Referans Kulaklıklar',
    'Headset Kulaklıklar',
    'Stüdyo Standları',
    'Referans Monitör İzolatörleri',
    'Mikrofon Kabloları',
    'HDMI Kablolar',
    'Kablo Test Cihazları',
    'Speakon Kablolar',
    'MIDI Kablolar',
    'Diğer Kablolar',
    'Konektör',
    'RCA Kablolar',
    'Optik Kablolar',
    'Arabirimler',
    'Pre-Amfiler / Efektler',
    'Yazılımlar',
    'Amfi',
    'Hoparlör',
    'CD Çalar',
    'Pikap',
    'DAC',
    'Streamer/Network Player',
    'Ev Ses Sistemleri & Soundbar',
    'Kablo ve Konektörler',
    'Plaklar',
    'Pikap Aksesuarları',
    'CD',
    'Pikap Kartuş / İğne',
    'Hi-Fi Setler',
    'Analog Mikserler',
    'Dijital Mikserler',
    'Rack Üniteleri ve Mikser Standları',
    'PA Hoparlörler',
    'PA Güç Amfileri',
    'Kurulum Hoparlörleri',
    'Kurulum Güç Amfileri',
    'Patch Bay',
    'DI-Box',
    'Crossover',
    'EQ Üniteleri',
    'Feedback Üniteleri',
    'Hoparlör Kontrol Sistemleri',
    'Dinamik İşlemciler',
    'Sinyal Efekt Prosesörleri',
    'Mikrofon Preamfileri',
    'Channel Strip',
    'Kulaklık Preamfileri',
    'Phantom Power Supply',
    'AD DA Çeviriciler',
    'MIDI Arayüzleri',
    'Modül Şasileri',
    'Telsiz In Ear Sistemler',
    '500 Serisi',
    'I/O Arayüzleri',
    'Stream Podcast Ses Kartları',
    'Mobil Yayın Cihazları',
    'Video ve Yayın Aksesuarları',
    'Projeksiyon Cihazları',
    'Görüntü ve Yayın Mikserleri',
    'Mikrofon İzolasyon Panelleri',
    'Yalıtım Panelleri',
    'Referans Monitör Standları',
    'Laptop ve DJ Standları',
    'Tablet ve Telefon Standları',
    'Mikrofon Standları',
    'Hi-Fi Sehpa ve Standları',
    'Duvar Askı Aparatları',
    'Kulaklık Standları',
    'PA Hoparlör Standları',
    'Ekipman Case ve Kılıfları',
    'Otomasyon Sistemleri',
    'Karaoke Sistemleri',
    'Elektro Gitar Pedalları',
    'Bas Gitar Pedalları',
    'Akustik Enstrüman Pedalları',
    'Akustik Gitar Prosesör',
    'Bas Gitar Prosesörleri',
    'Elektro Gitar Prosesörleri',
    'Loop Pedalları',
    'Vokal Efektleri',
    'Gitar Synthesizer',
    'Efekt ve Pedal Aksesuarları',
    '1.5 Metre Enstrüman Kabloları',
    '3 Metre Enstrüman Kabloları',
    '4.5 Metre Enstrüman Kabloları',
    '5.5 Metre ve Üzeri Enstrüman Kabloları',
    'Pedal Ara Kabloları',
    'Elektro Gitar Kafa Amfileri',
    'Elektro Gitar Kombo Amfiler',
    'Mikro Amfiler',
    'Elektro Gitar Amfi Kabinleri',
    'Bas Gitar Kombo Amfileri',
    'Bas Gitar Amfi Kabinleri',
    'Bas Gitar Kafa Amfileri',
    'Akustik Enstrüman Amfileri',
    'Amfi Lambaları',
    'Footswitch',
    'Amfi Yedek Parçaları',
    'Elektro Keman',
    '4/4 Kemanlar (13 Yaş ve Üzeri)',
    '3/4 Kemanlar (10-12 Yaş)',
    '1/2 Kemanlar (8-10 Yaş)',
    '1/4 Kemanlar (6-8 Yaş)',
    'Viyola',
    'Çello',
    'Kontrabass',
    'Keman Telleri',
    'Çello Telleri',
    'Diğer Yaylı Telleri',
    'Arşeler',
    'Reçineler',
    'Keman Yastıkları',
    'Yaylı Case ve Çanta',
    'Diğer Yaylı Aksesuarları',
    'Elektronik Nefesli',
    'Blok Flüt',
    'Melodika ve Mızıka',
    'Yan Flüt',
    'Obua',
    'Fagot',
    'Klarnet',
    'Saksafon',
    'Korno',
    'Tuba',
    'Trompet',
    'Kornet',
    'Flugelhorn',
    'Trombon',
    'Bariton',
    'Euphonium',
    'Saksafon Kamışları',
    'Klarnet Kamışları',
    'Temizlik ve Yağlar',
    'Askı ve Tutucular',
    'Ağızlık ve Başlık',
    'Nefesli Standları',
    'Diğer Nefesli Aksesuarları',
    'Termos ve Matara',
    'Kamp Malzemeleri',
    'T-Shirt',
    'Sweatshirt',
    'Ayakkabı',
    'Çanta',
    'Cüzdan',
    'Bere',
    'Şapka',
    'Gözlük',
    'Havlu',
    'Yastık',
    'Takı',
    'Bluetooth Hoparlör',
    'Kulaklık',
    'Arabesk',
    'Blues, Folk, Country, Reggae',
    'Dans & Elektronik',
    'Dünya Müziği',
    'Halk Müziği',
    'Hip Hop & Rap',
    'Jazz',
    'Klasik Müzik',
    'Metal',
    'Pop',
    'RnB & Soul & Funk',
    'Rock',
    'Sanat Müziği',
    'Soundtrack',
    'Kupa',
    'Aydınlatma',
    'Dekoratif Obje',
    'Mum ve Mumluk',
    'Müzik Kitapları',
    'Resim ve Heykel Kitapları',
    'Hobi Kitapları',
    'Çocuk Kitapları',
    'Bilim Kitapları',
    'Çizgi Roman',
    'Ekonomi Kitapları',
    'Edebiyat Kitapları',
    'Fotoğrafçılık Kitapları',
    'Mimarlık Kitapları',
    'Psikoloji Kitapları',
    'Sinema Kitapları',
    'Tarih Kitapları',
    'Şarj Aletleri ve Powerbank',
    'Telefon ve Tablet Aksesuarları',
    'Saat',
    'Kalem',
    'Defter',
    'Ofis Malzemeleri',
    'Figür',
    'Kaykay ve Scooter',
    'Puzzle',
    'Eğitici Oyunlar',
    'Oyuncak',
    'Kutu Oyunları',
    'Anahtarlık',
    'Müzik Kutusu',
    'Hediyelik Aksesuar',
    'Şemsiye',
    'Tasma',
    'Kıyafet ve Aksesuar',
    'Sınavlar',
    'Uygulama',
]

CATEGORY_SLUG_OVERRIDES = {
    "Clave (Ritm Çubuğu)": "clave",
    "Triangle (Çelik Üçgen)": "triangle",
    "Özel / Sınırlı Üretim Gitarlar": "ozel-sinirli-uretim",
    "I/O Arayüzleri": "io-arayuzleri",
    "Pikap Kartuş / İğne": "hi-fi-pikap-kartus-igne",
    "Arabesk": "plak-arabesk",
    "Blues, Folk, Country, Reggae": "plak-blues-folk-country-reggae",
    "Dans & Elektronik": "plak-dans-elektronik",
    "Dünya Müziği": "plak-dunya-muzigi",
    "Halk Müziği": "plak-halk-muzigi",
    "Hip Hop & Rap": "plak-hip-hop-rap",
    "Jazz": "plak-jazz",
    "Klasik Müzik": "plak-klasik-muzik",
    "Metal": "plak-metal",
    "Pop": "plak-pop",
    "RnB & Soul & Funk": "plak-rnb-soul-funk",
    "Rock": "plak-rock",
    "Sanat Müziği": "plak-sanat-muzigi",
    "Soundtrack": "plak-soundtrack",
}

def norm(s: str) -> str:
    s = html.unescape(s or '').strip().casefold()
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+', '', s)

def slugify(name: str) -> str:
    table = str.maketrans({
        "ı": "i", "İ": "i", "ş": "s", "Ş": "s", "ğ": "g", "Ğ": "g",
        "ü": "u", "Ü": "u", "ö": "o", "Ö": "o", "ç": "c", "Ç": "c",
    })
    value = unicodedata.normalize("NFKD", name.translate(table))
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    value = value.lower()
    return re.sub(r"[^a-z0-9]+", "-", value).strip("-")

class ProductParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.items=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        name=a.get('data-name'); price=a.get('data-price'); cat=a.get('data-category')
        if name and price:
            self.items.append((html.unescape(name).strip(), price.strip(), cat or ''))

def parse_price(raw):
    try:
        v=Decimal(str(raw).replace('₺','').replace('TL','').replace(' ','').replace(',','.'))
        if v <= 0: return None
        return f'{v:.2f}'
    except (InvalidOperation, ValueError): return None

def category_metadata(page_html: str):
    patterns = {
        "category_id": [
            r"categorybar_id\s*=\s*['\"](\d+)['\"]",
            r"categorybar_id\s*[:=]\s*(\d+)",
            r"category_id\s*[:=]\s*['\"]?(\d+)['\"]?",
        ],
        "page_size": [
            r"products_count\s*=\s*Number\(\s*['\"]?(\d+)['\"]?\s*\)",
            r"products_count\s*[:=]\s*['\"]?(\d+)['\"]?",
        ],
        "total": [
            r"products_total\s*=\s*Number\(\s*['\"]?(\d+)['\"]?\s*\)",
            r"products_total\s*[:=]\s*['\"]?(\d+)['\"]?",
        ],
    }
    found = {}
    for key, alternatives in patterns.items():
        found[key] = None
        for pattern in alternatives:
            match = re.search(pattern, page_html, re.IGNORECASE)
            if match:
                found[key] = int(match.group(1))
                break
    return found["category_id"], found["page_size"], found["total"]


def extract_items_from_ajax(response: requests.Response):
    payload = response.json()
    fragment = payload.get("view", "") if isinstance(payload, dict) else ""
    parser = ProductParser()
    if isinstance(fragment, str) and fragment:
        parser.feed(fragment)
    count = payload.get("count") if isinstance(payload, dict) else None
    try:
        count = int(count)
    except (TypeError, ValueError):
        count = None
    return parser.items, count


def main():
    cli = argparse.ArgumentParser(
        description='Collects product names, prices and leaf categories from Zuhal Muzik.'
    )
    cli.add_argument(
        '--test-random', action='store_true',
        help='Selects three random categories and fetches only the first product page from each.'
    )
    args = cli.parse_args()

    today = datetime.now(ZoneInfo('Europe/Istanbul')).date().isoformat()
    if args.test_random:
        out_dir = Path.home() / 'Downloads' / 'Zuhal_Muzik_Random_Test'
        timestamp = datetime.now(ZoneInfo('Europe/Istanbul')).strftime('%H-%M-%S')
        out = out_dir / f'zuhal_muzik_test_{today}_{timestamp}.csv'
    else:
        out_dir = OUT_DIR
        out = out_dir / f'zuhal_muzik_{today}.csv'
    out_dir.mkdir(parents=True, exist_ok=True)
    categories, seen_cats = [], set()
    for cat in LEAF_CATEGORIES:
        key = norm(cat)
        if key and key not in seen_cats:
            seen_cats.add(key)
            categories.append(cat)

    all_category_count = len(categories)
    if args.test_random:
        categories = random.sample(categories, k=min(3, len(categories)))

    session = requests.Session()
    session.headers.update({
        'User-Agent': CRAWLER_USER_AGENT,
        'Accept': 'text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8',
        'Accept-Language': 'tr-TR,tr;q=0.9,en;q=0.7',
    })
    last_request_completed = 0.0

    def retry_after_seconds(response, fallback):
        value = response.headers.get('Retry-After', '').strip()
        if value.isdigit():
            return max(int(value), fallback)
        if value:
            try:
                when = parsedate_to_datetime(value)
                if when.tzinfo is None:
                    when = when.replace(tzinfo=timezone.utc)
                seconds = max(int((when - datetime.now(timezone.utc)).total_seconds()), 0)
                return max(seconds, fallback)
            except (TypeError, ValueError, OverflowError):
                pass
        return fallback

    def polite_get(url, **kwargs):
        nonlocal last_request_completed
        kwargs.setdefault('timeout', REQUEST_TIMEOUT)
        attempt = 1
        while True:
            pause = DELAY_SECONDS - (time.monotonic() - last_request_completed)
            if pause > 0:
                time.sleep(pause)
            try:
                response = session.get(url, **kwargs)
                last_request_completed = time.monotonic()
            except requests.RequestException as error:
                last_request_completed = time.monotonic()
                wait = RETRY_BASE_SECONDS + attempt - 1
                print(f'  Connection/timeout error (attempt {attempt}): {error}')
                print(f'  Waiting {wait} seconds before retrying; no attempt limit.')
                time.sleep(wait)
                attempt += 1
                continue

            status = response.status_code
            if status == 429:
                fallback = RETRY_BASE_SECONDS + attempt - 1
                wait = retry_after_seconds(response, fallback)
                print(f'  HTTP 429: the server is rate-limiting requests (attempt {attempt}).')
                print(f'  Waiting {wait} seconds before retrying the same request.')
                response.close()
                time.sleep(wait)
                attempt += 1
                continue
            if 500 <= status <= 599 or status == 408 or status == 425:
                fallback = RETRY_BASE_SECONDS + attempt - 1
                wait = retry_after_seconds(response, fallback)
                print(f'  Temporary HTTP {status} error (attempt {attempt}).')
                print(f'  Waiting {wait} seconds before retrying; no attempt limit.')
                response.close()
                time.sleep(wait)
                attempt += 1
                continue
            return response

    products = {}
    if not args.test_random and out.exists() and out.stat().st_size > 0:
        try:
            with out.open('r', newline='', encoding='utf-8-sig') as existing_file:
                reader = csv.DictReader(existing_file)
                for row in reader:
                    name = (row.get('product_name') or '').strip()
                    price = parse_price(row.get('price'))
                    category = (row.get('category') or '').strip()
                    key = norm(name)
                    if name and price and key and key not in products:
                        products[key] = {
                            'product_name': name,
                            'price': price,
                            'category': category,
                        }
        except (OSError, csv.Error, UnicodeError) as error:
            print(f'Could not read the existing CSV; the next save will replace it: {error}')
            products = {}

    categories_done = 0
    halted = False
    print(f'Unique leaf categories in the configured tree: {all_category_count}')
    print(f'Categories selected for this run: {len(categories)}')
    if args.test_random:
        print('TEST MODE: three random categories; only the first product page from each will be fetched.')
    else:
        print('FULL MODE: all product pages in eligible categories will be fetched.')
    print(f'CSV: {out}')
    print(f'At least {DELAY_SECONDS:.0f} seconds will separate request starts.')
    print('Connection/timeouts and temporary server errors retry indefinitely with waits of 5, 6, 7, ... seconds.')
    print('HTTP 429 honors Retry-After; HTTP 403 categories/pages are skipped and the crawl continues.')
    print(f'Unique products loaded from the existing CSV: {len(products)}')
    print('Requests are sequential; duplicate product names are skipped.\n')
    robots_url = f'{BASE}/robots.txt'
    robots = RobotFileParser()
    robots.set_url(robots_url)
    try:
        robots_response = polite_get(robots_url, headers={'Accept': 'text/plain,*/*;q=0.8'})
    except requests.RequestException as error:
        print(f'Could not verify robots.txt; crawl not started: {error}')
        return

    if robots_response.status_code == 200:
        robots.parse(robots_response.text.splitlines())
        print('robots.txt rules loaded.')
    elif robots_response.status_code == 404:
        robots.parse([])
        print('robots.txt was not found (404); no published robots rules were provided.')
    else:
        print(f'robots.txt returned HTTP {robots_response.status_code}; permissions could not be verified.')
        return

    def allowed_by_robots(url):
        return robots.can_fetch(CRAWLER_USER_AGENT, url)

    def save_products():
        temp_out = out.with_name(out.name + '.tmp')
        with temp_out.open('w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=['product_name', 'price', 'category'])
            writer.writeheader()
            writer.writerows(products.values())
            f.flush()
        temp_out.replace(out)

    def handle_items(items, category_name):
        added = 0
        for name, raw_price, _raw_category in items:
            name = html.unescape(name or '').strip()
            price = parse_price(raw_price)
            if not name or not price:
                continue
            key = norm(name)
            if not key or key in products:
                continue
            products[key] = {
                'product_name': name,
                'price': price,
                'category': category_name,
            }
            added += 1
        return added

    for index, category in enumerate(categories, 1):
        slug = CATEGORY_SLUG_OVERRIDES.get(category, slugify(category))
        category_url = f"{BASE}/{quote(slug, safe='-')}"
        print(f'[{index}/{len(categories)}] {category} -> {category_url}')
        if not allowed_by_robots(category_url):
            print('  robots.txt disallows this category URL; no request sent.')
            continue
        try:
            page = polite_get(category_url)
        except requests.RequestException as error:
            print(f'  Unexpected request error; skipping this category and continuing: {error}')
            continue

        if page.status_code == 403:
            print('  HTTP 403 (access denied); skipping this category and continuing.')
            continue
        if page.status_code == 429:
            print('  HTTP 429 returned unexpectedly; skipping this category and continuing.')
            continue
        if page.status_code != 200:
            print(f'  HTTP {page.status_code}; category skipped.')
            continue
        if 'just a moment...' in page.text.lower() or 'cf-chl-' in page.text.lower():
            print('  A verification/challenge page was returned; stopping requests.')
            halted = True
            break

        category_id, declared_page_size, total_products = category_metadata(page.text)
        if category_id is None or total_products is None:
            print('  Category ID or product count was not found; category skipped.')
            continue
        if total_products <= 0:
            print('  No products listed.')
            categories_done += 1
            continue
        endpoint = f'{BASE}/urun'
        ajax_headers = {
            'Referer': category_url,
            'X-Requested-With': 'XMLHttpRequest',
            'Accept': 'application/json, text/plain, */*',
        }
        try:
            first_url = requests.Request('GET', endpoint, params={'category': category_id, 'page': 1}).prepare().url
            if not allowed_by_robots(first_url):
                print('  robots.txt disallows the product endpoint; category skipped.')
                continue
            first = polite_get(endpoint, params={'category': category_id, 'page': 1},
                               headers=ajax_headers)
        except requests.RequestException as error:
            print(f'  Unexpected product request error; skipping this category and continuing: {error}')
            continue
        if first.status_code == 403:
            print('  Product endpoint returned HTTP 403; skipping this category and continuing.')
            continue
        if first.status_code == 429:
            print('  Product endpoint returned HTTP 429 unexpectedly; skipping this category and continuing.')
            continue
        if first.status_code != 200:
            print(f'  Product endpoint returned HTTP {first.status_code}; category skipped.')
            continue
        try:
            first_items, api_count = extract_items_from_ajax(first)
        except (ValueError, TypeError) as error:
            print(f'  Could not parse the product response ({error}); category skipped.')
            continue

        added_total = handle_items(first_items, category)
        save_products()
        page_size = declared_page_size or api_count or len(first_items)
        if not page_size:
            print('  Page size could not be determined; category skipped.')
            continue
        all_total_pages = (total_products + page_size - 1) // page_size
        total_pages = min(all_total_pages, 1) if args.test_random else all_total_pages
        page_failed = False

        for page_number in range(2, total_pages + 1):
            try:
                page_url = requests.Request('GET', endpoint, params={'category': category_id, 'page': page_number}).prepare().url
                if not allowed_by_robots(page_url):
                    print(f'  robots.txt disallows page {page_number}; remaining pages in this category are skipped.')
                    page_failed = True
                    break
                response = polite_get(endpoint, params={'category': category_id, 'page': page_number},
                                      headers=ajax_headers)
            except requests.RequestException as error:
                print(f'  Unexpected request error on page {page_number}; category incomplete, moving to the next category: {error}')
                page_failed = True
                break
            if response.status_code == 403:
                print(f'  Page {page_number} returned HTTP 403; remaining pages in this category are skipped.')
                page_failed = True
                break
            if response.status_code == 429:
                print(f'  Page {page_number} returned HTTP 429 unexpectedly; remaining pages in this category are skipped.')
                page_failed = True
                break
            if response.status_code != 200:
                print(f'  Page {page_number} returned HTTP {response.status_code}; remaining pages in this category are skipped.')
                page_failed = True
                break
            try:
                items, _ = extract_items_from_ajax(response)
            except (ValueError, TypeError) as error:
                print(f'  Could not parse page {page_number} ({error}); remaining pages are skipped.')
                page_failed = True
                break
            added_total += handle_items(items, category)
            save_products()
            if not items:
                break

        categories_done += 1
        pages_label = f'{total_pages}/{all_total_pages}' if args.test_random else str(total_pages)
        print(f'  Product count: {total_products}, pages fetched/total: {pages_label}, new unique products: {added_total}' +
              (' (category incomplete)' if page_failed else ''))
        if halted:
            break
    save_products()

    print('\nTest run complete.' if args.test_random and not halted else ('\nCrawl complete.' if not halted else '\nA verification/robots restriction was encountered; products collected so far were saved.'))
    print(f'Categories completed: {categories_done}')
    print(f'Unique products collected: {len(products)}')
    print(f'CSV: {out}')

if __name__=='__main__': main()
