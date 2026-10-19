import csv
import os
import re
import sqlite3
import time
from datetime import datetime

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = (
    "https://selcukecza.com.tr/sayfa/ilac-fiyat-ve-barkod-arama/"
    "ilac-ve-barkod-arama?sayfa={sayfa}"
)
KAYNAK = "Selçuk Ecza"
DB_DOSYASI = "saglik_fiyat_verileri.db"
EXCEL_DOSYASI = "saglik_fiyat_verileri.xlsx"

MAX_SAYFA = 2000           # güvenlik sınırı
ART_ARDA_HATA_LIMITI = 5  # üst üste bu kadar sayfa çekilemezse dur
SAYFA_ARASI_BEKLEME = 1   # sn
EXCEL_SATIR_LIMITI = 1_000_000
SAYFA_BOYUTU = 30         # sitede sayfa başına ilaç sayısı (son sayfa daha az olur)
MAX_TUR = 1               # tek tur yeterli (teşhis: ek taramalar yeni ilaç getirmedi)

# TÜFE formatında günlük CSV ayarları
CSV_KLASORU = "veriler"
CSV_KATEGORI = "06"
CSV_ALT_KATEGORI = "0611101"   # İlaçlar (COICOP)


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


# ------------------------------------------------------------------ veritabanı
def db_hazirla():
    con = sqlite3.connect(DB_DOSYASI)
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS fiyatlar (
            tarih     TEXT NOT NULL,
            kaynak    TEXT NOT NULL,
            barkod    TEXT NOT NULL,
            urun_adi  TEXT,
            firma     TEXT,
            fiyat_ham TEXT,
            fiyat     REAL,
            PRIMARY KEY (tarih, kaynak, barkod)
        )
        """
    )
    # Önceki çalıştırmalardan kalmış gürültü kayıtlarını sil
    silinen = con.execute(
        "DELETE FROM fiyatlar WHERE barkod GLOB '*[^0-9]*' "
        "OR UPPER(firma) LIKE '%URETILMEYEN%'"
    ).rowcount
    if silinen:
        print(f"Veritabanından {silinen} eski gürültü kaydı silindi.")
    con.commit()
    return con


def db_kaydet(con, kayitlar):
    # Aynı gün tekrar çalıştırılırsa kayıt güncellenir (kopya oluşmaz)
    con.executemany(
        "INSERT OR REPLACE INTO fiyatlar VALUES (?, ?, ?, ?, ?, ?, ?)", kayitlar
    )
    con.commit()


# ------------------------------------------------------------------- ana akış
def veri_cek(con):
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

    atlanan = []
    toplam = 0
    elenen = 0
    art_arda_hata = 0

    for sayfa in range(1, MAX_SAYFA + 1):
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
            # Tablo yok ya da boş: son sayfa olabilir ya da site yapısı değişmiştir
            print(f"Sayfa {sayfa} boş/tablosuz geldi. Son sayfa kabul edildi.")
            if sayfa == 1:
                print("Uyarı: ilk sayfa boş! Site yapısı değişmiş olabilir.")
            break

        kayitlar, ham_sayi = sonuc
        if len(kayitlar) < ham_sayi:
            print(f"  {ham_sayi - len(kayitlar)} gürültü kaydı elendi (sayfa {sayfa}).")
            elenen += ham_sayi - len(kayitlar)

        db_kaydet(con, kayitlar)
        toplam += len(kayitlar)

        # Sayfa boyutundan az (ham) satır içeren sayfa son sayfadır
        if ham_sayi < SAYFA_BOYUTU:
            print(f"Sayfa {sayfa} son sayfa ({ham_sayi} satır).")
            break
        time.sleep(SAYFA_ARASI_BEKLEME)
    else:
        print(f"Uyarı: MAX_SAYFA ({MAX_SAYFA}) sınırına ulaşıldı.")

    if elenen:
        print(f"Toplam {elenen} gürültü kaydı elendi.")
    return bugun, toplam, atlanan


def excel_aktar(con, bugun):
    df = pd.read_sql_query(
        "SELECT tarih AS Tarih, kaynak AS Kaynak, barkod AS Barkod, "
        "urun_adi AS Urun_Adi, firma AS Firma, fiyat AS Fiyat "
        "FROM fiyatlar ORDER BY tarih, barkod",
        con,
    )
    if len(df) > EXCEL_SATIR_LIMITI - 1:
        print("Uyarı: Excel satır sınırı aşılıyor, sadece bugünün verisi aktarılıyor.")
        df = df[df["Tarih"] == bugun]
    df.to_excel(EXCEL_DOSYASI, index=False, engine="openpyxl")
    return len(df)


def csv_aktar(con, bugun):
    """Veritabanındaki her gün için TÜFE formatında CSV yazar.

    Bugünün dosyası her çalıştırmada yenilenir. Eski günlerin dosyası yoksa
    bir kereliğine oluşturulur; varsa dokunulmaz. Veritabanına hiçbir şey yazılmaz.
    """
    os.makedirs(CSV_KLASORU, exist_ok=True)
    tarihler = [
        t[0]
        for t in con.execute(
            "SELECT DISTINCT tarih FROM fiyatlar ORDER BY tarih"
        ).fetchall()
    ]
    yazilan = []
    for tarih in tarihler:
        dosya = os.path.join(CSV_KLASORU, f"selcuk_ilac_{tarih}.csv")
        if tarih != bugun and os.path.exists(dosya):
            continue
        satirlar = con.execute(
            "SELECT urun_adi, fiyat FROM fiyatlar WHERE tarih = ? ORDER BY barkod",
            (tarih,),
        ).fetchall()
        with open(dosya, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["product_name", "price", "category_number", "sub_category_number"])
            for ad, fiyat in satirlar:
                w.writerow([ad, fiyat, CSV_KATEGORI, CSV_ALT_KATEGORI])
        yazilan.append((dosya, len(satirlar)))
    return yazilan


if __name__ == "__main__":
    print("Veri çekme işlemi başlatıldı...")
    con = db_hazirla()
    bugun, toplam, atlanan = datetime.now().strftime("%Y-%m-%d"), 0, []
    onceki_tekil = 0
    try:
        # Site sıralaması sayfalar arasında kayabiliyor (bazı ilaçlar iki kez
        # görünüp bazıları hiç görünmeyebiliyor). Bu yüzden yeni kayıt gelmeyene
        # kadar baştan tarıyoruz; veritabanı anahtarı tekrarları zaten eler.
        for tur in range(1, MAX_TUR + 1):
            print(f"\n=== Tur {tur}/{MAX_TUR} ===")
            bugun, tur_toplam, atlanan = veri_cek(con)
            toplam += tur_toplam
            tekil = con.execute(
                "SELECT COUNT(*) FROM fiyatlar WHERE tarih = ?", (bugun,)
            ).fetchone()[0]
            print(f"Tur {tur}: {tur_toplam} satır okundu, bugün için tekil kayıt: {tekil}")
            if tekil == onceki_tekil:
                print("Yeni kayıt gelmedi, turlar tamamlandı.")
                break
            onceki_tekil = tekil
    except KeyboardInterrupt:
        print("\nKullanıcı durdurdu. Şimdiye kadar çekilen veri veritabanında duruyor.")

    if toplam == 0:
        print("Bugün için hiç veri çekilemedi. Bağlantını veya site yapısını kontrol et.")
    else:
        satir = excel_aktar(con, bugun)
        print(f"\nBu çalıştırmada toplam {toplam} satır okundu, bugünün tekil kayıt sayısı: {onceki_tekil}.")
        print(f"Excel'e {satir} satır aktarıldı: {EXCEL_DOSYASI}")
        print(f"Veritabanı: {DB_DOSYASI}")
        for dosya, adet in csv_aktar(con, bugun):
            print(f"CSV'ye {adet} satır yazıldı: {dosya}")

    if atlanan:
        print(f"UYARI: Çekilemeyen sayfalar ({len(atlanan)}): {atlanan}")
        print("Bugünün verisi eksik olabilir; scripti tekrar çalıştırmayı dene.")
    con.close()