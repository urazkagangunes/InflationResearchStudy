import csv
import re
import sys
import time
from datetime import datetime
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# The data folder mirrors this code folder (InflationItems/Codes/... ->
# InflationItems/Datas/...), so the path holds in any category layout.
_PARTS = Path(__file__).resolve().parent.parts
_ROOT = _PARTS.index("InflationItems")
OUT_DIR = Path(*_PARTS[:_ROOT + 1], "Datas", *_PARTS[_ROOT + 2:])

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "coicop").is_dir())))
import coicop  # noqa: E402

# Sorted by barcode: in the default date order medicines of the same date change
# places between pages, and 400-550 of them were missed every day.
URL = (
    "https://selcukecza.com.tr/sayfa/ilac-fiyat-ve-barkod-arama/"
    "ilac-ve-barkod-arama?order=barkod&otype=asc&sayfa={sayfa}"
)
KAYNAK = "Selçuk Ecza"
MAGAZA = "Selcukecza"

MAX_SAYFA = 2000           # güvenlik sınırı
ART_ARDA_HATA_LIMITI = 5  # üst üste bu kadar sayfa çekilemezse dur
SAYFA_ARASI_BEKLEME = 1   # sn
SAYFA_BOYUTU = 30         # sitede sayfa başına ilaç sayısı (son sayfa daha az olur)
MIN_KAYIT = 4000          # 5705 medicines in October 2026; far fewer means the site changed


# ---------------------------------------------------------------- yardımcılar
def fiyat_temizle(metin):
    """'1.234,56 TL' -> 1234.56 ; çözülemezse None döner."""
    if not metin:
        return None
    s = re.sub(r"[^\d.,]", "", metin)
    if not s:
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    elif "." in s and re.search(r"\.\d{3}$", s):
        s = s.replace(".", "")  # 1.234 -> binlik ayracı
    try:
        return float(s)
    except ValueError:
        return None


def sayfa_cek(session, sayfa):
    """HTML döner; 3 denemeye rağmen olmazsa None."""
    for deneme in range(3):
        bekleme = 2 ** (deneme + 1)
        try:
            r = session.get(URL.format(sayfa=sayfa), timeout=15)
            if r.status_code == 200:
                return r.text
            if r.status_code == 429:
                bekleme = 30
            print(f"  Sayfa {sayfa}: HTTP {r.status_code} (deneme {deneme + 1}/3)")
        except requests.RequestException as e:
            print(f"  Sayfa {sayfa}: {e} (deneme {deneme + 1}/3)")
        time.sleep(bekleme)
    return None


def gurultu_mu(barkod, ad, firma):
    """Sitedeki test / üretilmeyen ürün kayıtlarını yakalar."""
    # Gerçek barkodlar sadece rakamdan oluşur ('123123123x', '1234566541c' elenir)
    if not barkod.isdigit():
        return True
    # Firması 'ZZZ URETILMEYEN' olan (artık üretilmeyen) tüm ürünler.
    # Adın 'ZZ' ile başlaması şart değil: bazılarının adı normal görünüyor.
    if "URETILMEYEN" in firma.upper():
        return True
    return False


def sayfa_ayristir(html, bugun):
    """(kayitlar, ham_satir_sayisi) döner. Tablo yoksa None.

    ham_satir_sayisi, gürültü filtresinden ÖNCEKİ satır sayısıdır; son sayfa
    tespiti buna göre yapılır (yoksa test kaydı içeren sayfa yanlışlıkla son
    sayfa sanılırdı).
    """
    soup = BeautifulSoup(html, "html.parser")
    tablo = soup.find("table")
    if not tablo:
        return None

    kayitlar = []
    ham_sayi = 0
    for satir in tablo.find_all("tr")[1:]:  # başlık satırını atla
        sutunlar = satir.find_all("td")
        if len(sutunlar) < 4:
            continue
        barkod = sutunlar[0].get_text(strip=True)
        if not barkod:
            continue
        ham_sayi += 1
        ad = sutunlar[1].get_text(strip=True)
        firma = sutunlar[3].get_text(strip=True)
        if gurultu_mu(barkod, ad, firma):
            continue
        fiyat_ham = sutunlar[2].get_text(strip=True)
        kayitlar.append(
            (
                bugun,
                KAYNAK,
                barkod,  # string kalıyor, baştaki sıfırlar korunur
                ad,
                firma,
                fiyat_ham,
                fiyat_temizle(fiyat_ham),
            )
        )
    return kayitlar, ham_sayi


# ------------------------------------------------------------------- ana akış
def veri_cek(session, kayitlar, sayfalar, bugun):
    """Fetches the given pages into kayitlar (barcode -> record).

    Returns the pages that could not be fetched. Without a page list it walks
    from page 1 until a short page, the way the site paginates.
    """
    atlanan = []
    art_arda_hata = 0
    tara = sayfalar or range(1, MAX_SAYFA + 1)

    for sayfa in tara:
        print(f"Sayfa {sayfa} taranıyor...")
        html = sayfa_cek(session, sayfa)

        if html is None:
            atlanan.append(sayfa)
            art_arda_hata += 1
            if art_arda_hata >= ART_ARDA_HATA_LIMITI:
                print(
                    f"Uyarı: üst üste {ART_ARDA_HATA_LIMITI} sayfa çekilemedi, "
                    "tarama durduruluyor (engellenmiş olabilirsin)."
                )
                break
            time.sleep(SAYFA_ARASI_BEKLEME)
            continue
        art_arda_hata = 0

        sonuc = sayfa_ayristir(html, bugun)

        if sonuc is None or sonuc[1] == 0:
            if sayfalar:
                atlanan.append(sayfa)
                continue
            # Tablo yok ya da boş: son sayfa olabilir ya da site yapısı değişmiştir
            print(f"Sayfa {sayfa} boş/tablosuz geldi. Son sayfa kabul edildi.")
            if sayfa == 1:
                print("Uyarı: ilk sayfa boş! Site yapısı değişmiş olabilir.")
            break

        sayfa_kayitlari, ham_sayi = sonuc
        if len(sayfa_kayitlari) < ham_sayi:
            print(f"  {ham_sayi - len(sayfa_kayitlari)} gürültü kaydı elendi (sayfa {sayfa}).")
        # Past the last page the site serves the first one again.
        if not sayfalar and sayfa_kayitlari and all(k[2] in kayitlar for k in sayfa_kayitlari):
            print(f"Sayfa {sayfa} yeni ilaç getirmedi, tarama bitti.")
            break
        for kayit in sayfa_kayitlari:
            kayitlar[kayit[2]] = kayit  # same barcode twice: the page order shifted

        # Sayfa boyutundan az (ham) satır içeren sayfa son sayfadır
        if not sayfalar and ham_sayi < SAYFA_BOYUTU:
            print(f"Sayfa {sayfa} son sayfa ({ham_sayi} satır).")
            break
        time.sleep(SAYFA_ARASI_BEKLEME)
    else:
        if not sayfalar:
            print(f"Uyarı: MAX_SAYFA ({MAX_SAYFA}) sınırına ulaşıldı.")

    return atlanan


def csv_yaz(kayitlar, bugun):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    dosya = OUT_DIR / f"selcuk_ecza_{bugun}.csv"
    with open(dosya, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(coicop.FIELDS)
        for barkod in sorted(kayitlar):
            ad, fiyat = kayitlar[barkod][3], kayitlar[barkod][6]
            if fiyat is not None:
                w.writerow(coicop.row(ad, fiyat, "ilac", MAGAZA))
    return dosya


def main():
    print("Veri çekme işlemi başlatıldı...")
    bugun = datetime.now().strftime("%Y-%m-%d")
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            )
        }
    )

    kayitlar = {}
    atlanan = veri_cek(session, kayitlar, None, bugun)
    if atlanan:
        print(f"Çekilemeyen {len(atlanan)} sayfa yeniden deneniyor: {atlanan}")
        time.sleep(30)
        atlanan = veri_cek(session, kayitlar, atlanan, bugun)

    # A missing page would silently drop 30 medicines from the index, so no file
    # is written; the scheduled retry runs it again.
    if atlanan:
        print(f"HATA: çekilemeyen sayfalar ({len(atlanan)}): {atlanan}. CSV yazılmadı.")
        return 1
    if len(kayitlar) < MIN_KAYIT:
        print(f"HATA: yalnız {len(kayitlar)} ilaç okundu (beklenen en az {MIN_KAYIT}). CSV yazılmadı.")
        return 1

    dosya = csv_yaz(kayitlar, bugun)
    print(f"CSV'ye {len(kayitlar)} ilaç yazıldı: {dosya}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
