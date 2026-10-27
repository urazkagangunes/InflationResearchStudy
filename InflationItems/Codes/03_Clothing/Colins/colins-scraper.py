"""
Colin's Ürün Scraper
---------------------
HTML yapısı (F12 ile doğrulandı):
  Kart wrapper : div.productCartMain
  Ürün data    : div.productbox → data-ga attribute (JSON: name + price)
  Link + isim  : a.product-name → href ve title attribute

Sayfalama `?pagenumber=N` ile sunucu tarafında (SSR) render edildiği için
tarayıcı (Selenium) zaman aşımlarına ve 4. sayfadan sonra duran #moreBtn
hatasına takılmadan `curl_cffi` + `BeautifulSoup` ile tüm sayfalar çekilir.

Çalıştır: python colins-scraper.py
"""

import time
import csv
import os
import json
import re
from datetime import datetime
from bs4 import BeautifulSoup

try:
    from curl_cffi import requests as http
    _IMPERSONATE = {"impersonate": "chrome120"}
except ImportError:
    import requests as http
    _IMPERSONATE = {}

BASE = "https://www.colins.com.tr"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "tr-TR,tr;q=0.9,en;q=0.8",
}

# ──────────────────────────────────────────────────────────────
# Kategoriler — (ad, path)
# URL'ler F12 Elements'ten doğrulandı
# ──────────────────────────────────────────────────────────────
KATEGORILER = [
    # Kadın
    ("Kadın Giyim",         "/c/kadin-giyim-57"),
    ("Kadın Jean",          "/c/kadin-jean-modelleri-121"),
    ("Kadın Pantolon",      "/c/kadin-pantolon-209"),
    ("Kadın Elbise",        "/c/kadin-elbise-212"),
    ("Kadın Etek",          "/c/kadin-elbise-etek-667"),
    ("Kadın Gömlek",        "/c/kadin-gomlek-968"),
    ("Kadın Sweatshirt",    "/c/kadin-sweatshirt-189"),
    ("Kadın Kazak",         "/c/kadin-kazak-1211"),
    ("Kadın Hırka",         "/c/kadin-hirka-181"),
    ("Kadın Ceket",         "/c/kadin-ceket-211"),
    ("Kadın Yelek",         "/c/kadin-yelek-232"),
    ("Kadın Mont",          "/c/kadin-mont-185"),
    ("Kadın Yağmurluk",     "/c/kadin-yagmurluk-1115"),
    # Erkek
    ("Erkek Giyim",         "/c/erkek-giyim-modelleri-2"),
    ("Erkek Jean",          "/c/erkek-jean-56"),
    ("Erkek Pantolon",      "/c/erkek-pantolon-201"),
    ("Erkek Gömlek",        "/c/erkek-gomlek-1202"),
    ("Erkek Tişört",        "/c/erkek-tisort-6"),
    ("Erkek Polo Tişört",   "/c/erkek-polo-yaka-tisort-225"),
    ("Erkek Sweatshirt",    "/c/erkek-sweatshirt-177"),
    ("Erkek Kazak",         "/c/erkek-kazak-1212"),
    ("Erkek Hırka",         "/c/erkek-hirka-169"),
    ("Erkek Ceket",         "/c/erkek-ceket-245"),
    ("Erkek Yelek",         "/c/erkek-yelek-260"),
    ("Erkek Mont",          "/c/erkek-mont-243"),
    ("Erkek Yağmurluk",     "/c/erkek-yagmurluk-1113"),
    # İndirim
    ("İndirim",             "/c/indirimdekiler-1284"),
]

tum_urunler: list[dict] = []
tum_linkler: set[str]   = set()  # global duplicate önleme


# ──────────────────────────────────────────────────────────────
# Yardımcılar
# ──────────────────────────────────────────────────────────────
def fiyat_parse(fiyat_str: str) -> float:
    """'1.199,90 TL' → 1199.9  |  '599' → 599.0  |  '' → 0.0"""
    if not fiyat_str:
        return 0.0
    temiz = re.sub(r"[^\d,\.]", "", str(fiyat_str))
    if "," in temiz and "." in temiz:
        # Türkçe format: 1.299,90 → binlik=nokta, ondalık=virgül
        temiz = temiz.replace(".", "").replace(",", ".")
    elif "," in temiz:
        temiz = temiz.replace(",", ".")
    try:
        return float(temiz)
    except ValueError:
        return 0.0


def sayfa_getir(url: str, retries: int = 3) -> BeautifulSoup | None:
    """URL'yi yeniden denemeli olarak çeker ve BeautifulSoup nesnesi döner."""
    for attempt in range(1, retries + 1):
        try:
            resp = http.get(url, headers=HEADERS, timeout=30, **_IMPERSONATE)
            if resp.status_code == 200:
                return BeautifulSoup(resp.text, "html.parser")
            print(f"  ⚠️ HTTP {resp.status_code} ({url}) [Deneme {attempt}/{retries}]")
        except Exception as e:
            print(f"  ⚠️ Bağlantı hatası ({url}) [Deneme {attempt}/{retries}]: {e}")
        time.sleep(2 * attempt)
    return None


# ──────────────────────────────────────────────────────────────
# Ürün toplama — kesin seçicilerle
# ──────────────────────────────────────────────────────────────
def urunleri_topla(soup: BeautifulSoup, kategori_adi: str, kategori_linkleri: set[str]) -> tuple[list[dict], int]:
    kartlar = soup.select("div.productCartMain")
    sayfa_urunleri = []
    kategori_yeni = 0

    for kart in kartlar:
        try:
            isim      = ""
            fiyat_str = ""
            link      = ""

            # ── Birincil: data-ga JSON (isim + fiyat) ────────
            productbox = kart.select_one("div.productbox")
            if productbox:
                data_ga = productbox.get("data-ga") or ""
                if data_ga:
                    try:
                        ga        = json.loads(data_ga)
                        isim      = str(ga.get("name", "")).strip()
                        fiyat_str = str(ga.get("price", "")).strip()
                    except Exception:
                        pass

            # ── Link + yedek isim: a.product-name ────────────
            a_tag = kart.select_one("a.product-name")
            if a_tag:
                href = (a_tag.get("href") or "").strip()
                if href:
                    link = href if href.startswith("http") else BASE + href
                if not isim:
                    isim = (
                        a_tag.get("title")
                        or a_tag.get_text(" ", strip=True)
                        or ""
                    ).strip()

            # ── Yedek fiyat: productWrapper içindeki span'lar ─
            if not fiyat_str:
                for span_sel in [
                    "div.productWrapper span",
                    "div.product-text-container span",
                    "[class*='price']",
                ]:
                    for s in kart.select(span_sel):
                        txt = s.get_text(" ", strip=True)
                        if txt and any(c.isdigit() for c in txt):
                            fiyat_str = txt
                            break
                    if fiyat_str:
                        break

            if not link:
                continue

            if link not in kategori_linkleri:
                kategori_linkleri.add(link)
                kategori_yeni += 1

            # Global olarak daha önce eklenmiş ürünleri atla
            if link not in tum_linkler:
                tum_linkler.add(link)
                fiyat_float = fiyat_parse(fiyat_str)
                sayfa_urunleri.append({
                    "kategori":  kategori_adi,
                    "isim":      isim,
                    "fiyat":     fiyat_float,   # float
                    "fiyat_ham": fiyat_str,      # ham string
                    "link":      link,
                })

        except Exception:
            continue

    return sayfa_urunleri, kategori_yeni


def toplam_sayfa(soup: BeautifulSoup) -> int:
    try:
        el = soup.select_one("#totalpagesNumber")
        if el:
            return max(1, int(el.get_text(strip=True)))
    except Exception:
        pass
    return 1


# ──────────────────────────────────────────────────────────────
# Kategori işleyici
# ──────────────────────────────────────────────────────────────
def kategori_isle(adi: str, path: str):
    base_url = BASE + path
    print(f"\n📂 {adi}")

    ilk_soup = sayfa_getir(base_url)
    if not ilk_soup:
        print(f"  ❌ {adi} sayfası alınamadı.")
        return

    son = toplam_sayfa(ilk_soup)
    print(f"  📊 Toplam sayfa: {son}")

    kategori_linkleri: set[str] = set()
    ardisik_bos_sayfa = 0

    for sayfa in range(1, son + 1):
        if sayfa == 1:
            soup = ilk_soup
        else:
            sep = "&" if "?" in base_url else "?"
            soup = sayfa_getir(f"{base_url}{sep}pagenumber={sayfa}")
            if not soup:
                break

        yeni, kategori_yeni = urunleri_topla(soup, adi, kategori_linkleri)
        tum_urunler.extend(yeni)
        print(f"  📄 Sayfa {sayfa}/{son} → {len(yeni)} yeni (kategoride +{kategori_yeni}) | Toplam: {len(tum_urunler)}")

        if kategori_yeni == 0:
            ardisik_bos_sayfa += 1
            if ardisik_bos_sayfa >= 2:
                print("   Bu kategoride yeni ürün kalmadı, kategori tamamlandı.")
                break
        else:
            ardisik_bos_sayfa = 0

        time.sleep(0.3)


# ──────────────────────────────────────────────────────────────
# Ana akış
# ──────────────────────────────────────────────────────────────
def main():
    print("🌐 Colin's taranıyor...")

    for adi, path in KATEGORILER:
        try:
            kategori_isle(adi, path)
        except Exception as e:
            print(f"  ❌ {adi} hatası: {e}")
            continue

    if not tum_urunler:
        raise SystemExit("Colin's: hiç ürün toplanamadı.")

    # Save the CSV into the canonical COICOP data folder (independent of the
    # current working directory): InflationItems/Datas/03_Clothing/Colins/
    data_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))),
        "Datas", "03_Clothing", "Colins",
    )
    os.makedirs(data_dir, exist_ok=True)
    tarih = datetime.now().strftime("%Y-%m-%d")
    dosya = os.path.join(data_dir, f"colins_urunler_{tarih}.csv")

    with open(dosya, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["kategori", "isim", "fiyat", "fiyat_ham", "link"],
            extrasaction="ignore"
        )
        writer.writeheader()
        writer.writerows(tum_urunler)

    print(f"\n{'='*55}")
    print(f"🎉 TOPLAM ÜRÜN: {len(tum_urunler)}")
    print(f"💾 {dosya}")
    print(f"{'='*55}")


if __name__ == "__main__":
    main()
