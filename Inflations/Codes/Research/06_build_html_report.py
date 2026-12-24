"""
06_build_html_report.py — Generates an editorial, educational Turkish HTML study guide
(Distill.pub / Our World in Data inspired) for understanding and presenting IRS results.

Output:
  Inflations/Datas/Research/irs_interactive_report.html
"""

from __future__ import annotations

import json
from pathlib import Path
import pandas as pd

_THIS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _THIS_DIR.parent.parent.parent
_DATA_DIR = _PROJECT_ROOT / "Inflations" / "Datas" / "Research"


def _load_csv_records(name: str, limit: int | None = None) -> list[dict]:
    p = _DATA_DIR / name
    if not p.exists():
        return []
    df = pd.read_csv(p)
    if limit is not None:
        df = df.head(limit)
    return json.loads(df.to_json(orient="records", force_ascii=False))


def main() -> None:
    payload = {
        "shrink_events": _load_csv_records("shrinkflation_events.csv"),
        "shrink_multi": _load_csv_records("shrinkflation_confirmed_multi.csv"),
        "skimp_drift": _load_csv_records("skimpflation_assortment_drift.csv"),
        "cheap_q": _load_csv_records("cheapflation_quartiles_monthly.csv"),
        "cheap_disc": _load_csv_records("cheapflation_discounters_detail.csv"),
        "stockout": _load_csv_records("stockout_monthly.csv"),
        "dispersion": _load_csv_records("price_dispersion_monthly.csv"),
        "weekend_cpi": _load_csv_records("weekend_vs_weekday_cpi.csv"),
        "dow_repricing": _load_csv_records("day_of_week_repricing.csv"),
        "diet_baskets": _load_csv_records("special_diet_hunger_thresholds.csv"),
        "health_inf": _load_csv_records("disability_health_inflation.csv"),
        "reweighted_cpi": _load_csv_records("disability_patient_reweighted_cpi.csv"),
    }
    data_json = json.dumps(payload, ensure_ascii=False)

    html = f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>IRS Araştırma Rehberi — Mikro-Fiyat Verisinden Ne Öğrendik?</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"></script>
<style>
  :root {{
    --paper: #fcfbf8;
    --card: #ffffff;
    --ink: #1b2028;
    --ink-soft: #4a5568;
    --muted: #718096;
    --rule: #e5e2d9;
    --accent: #1d4ed8;
    --accent-bg: #eff6ff;
    --crimson: #b91c1c;
    --crimson-bg: #fef2f2;
    --teal: #0f766e;
    --teal-bg: #f0fdfa;
    --amber: #b45309;
    --amber-bg: #fffbeb;
  }}
  * {{ box-sizing: border-box; }}
  html {{ scroll-behavior: smooth; }}
  body {{
    margin: 0;
    background: var(--paper);
    color: var(--ink);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    font-size: 16px;
    line-height: 1.72;
  }}

  /* Layout: Quiet Left TOC + Clean Reading Column */
  .page {{
    max-width: 1140px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 230px minmax(0, 1fr);
    gap: 48px;
    padding: 40px 28px 96px;
  }}
  @media (max-width: 920px) {{
    .page {{ grid-template-columns: 1fr; gap: 24px; padding: 24px 18px 64px; }}
    aside.toc {{ position: static !important; border-right: none !important; border-bottom: 1px solid var(--rule); padding-bottom: 16px; }}
  }}

  aside.toc {{
    position: sticky;
    top: 28px;
    align-self: start;
    border-right: 1px solid var(--rule);
    padding-right: 20px;
    font-size: 0.86rem;
  }}
  .toc-title {{
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--muted);
    margin: 0 0 12px;
  }}
  .toc a {{
    display: block;
    color: var(--ink-soft);
    text-decoration: none;
    padding: 5px 0;
    border-left: 2px solid transparent;
    padding-left: 10px;
    margin-left: -10px;
    transition: color 0.15s, border-color 0.15s;
  }}
  .toc a:hover, .toc a.active {{
    color: var(--accent);
    border-left-color: var(--accent);
    font-weight: 600;
  }}
  .toc-meta {{
    margin-top: 22px;
    padding-top: 14px;
    border-top: 1px solid var(--rule);
    font-size: 0.78rem;
    color: var(--muted);
    line-height: 1.5;
  }}

  article {{ min-width: 0; max-width: 820px; }}

  /* Editorial Header */
  .doc-kicker {{
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: var(--accent);
    margin-bottom: 8px;
  }}
  h1, h2, h3 {{
    font-family: Georgia, "Times New Roman", Cambria, serif;
    color: var(--ink);
    letter-spacing: -0.01em;
  }}
  h1 {{
    font-size: 2.15rem;
    line-height: 1.22;
    margin: 0 0 14px;
    font-weight: 700;
  }}
  .lead {{
    font-size: 1.08rem;
    color: var(--ink-soft);
    margin: 0 0 24px;
  }}
  .meta-strip {{
    display: flex; flex-wrap: wrap; gap: 18px;
    padding: 14px 0;
    border-top: 1px solid var(--rule);
    border-bottom: 1px solid var(--rule);
    font-size: 0.84rem;
    color: var(--muted);
    margin-bottom: 36px;
  }}
  .meta-strip strong {{ color: var(--ink); }}

  /* Chapters */
  section.chapter {{
    padding-top: 16px;
    margin-bottom: 56px;
    border-top: 2px solid var(--ink);
  }}
  .chapter-num {{
    font-size: 0.76rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: var(--muted);
    margin-bottom: 4px;
  }}
  h2 {{
    font-size: 1.6rem;
    line-height: 1.3;
    margin: 0 0 14px;
  }}
  h3 {{
    font-size: 1.12rem;
    margin: 26px 0 8px;
    color: #243044;
  }}
  p {{ margin: 0 0 14px; }}

  /* Educational Callout Boxes */
  .concept-box {{
    background: var(--card);
    border: 1px solid var(--rule);
    border-left: 4px solid var(--accent);
    border-radius: 6px;
    padding: 16px 20px;
    margin: 16px 0 20px;
  }}
  .concept-box .box-label {{
    font-size: 0.74rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.06em; color: var(--accent); margin-bottom: 6px;
  }}

  .formula-box {{
    background: #f5f4ef;
    border: 1px solid var(--rule);
    border-radius: 6px;
    padding: 14px 18px;
    margin: 14px 0 18px;
    font-family: ui-monospace, SFMono-Regular, Consolas, monospace;
    font-size: 0.88rem;
    color: #1f2937;
  }}
  .formula-box .ex {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    margin-top: 8px;
    padding-top: 8px;
    border-top: 1px dashed #d5d0c3;
    font-size: 0.88rem;
    color: var(--ink-soft);
  }}

  /* Key Numbers Inline Strip (understated, editorial) */
  .stat-row {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
    gap: 12px;
    margin: 18px 0 22px;
  }}
  .stat {{
    background: var(--card);
    border: 1px solid var(--rule);
    border-radius: 6px;
    padding: 12px 14px;
  }}
  .stat .s-val {{
    font-family: Georgia, serif;
    font-size: 1.45rem;
    font-weight: 700;
    color: var(--ink);
  }}
  .stat .s-val.red {{ color: var(--crimson); }}
  .stat .s-val.teal {{ color: var(--teal); }}
  .stat .s-val.blue {{ color: var(--accent); }}
  .stat .s-lbl {{ font-size: 0.8rem; color: var(--muted); margin-top: 2px; line-height: 1.35; }}

  /* Figures / Charts */
  figure {{
    margin: 22px 0;
    background: var(--card);
    border: 1px solid var(--rule);
    border-radius: 8px;
    padding: 18px 18px 14px;
  }}
  .chart-wrap {{ height: 310px; position: relative; }}
  figcaption {{
    margin-top: 10px;
    font-size: 0.82rem;
    color: var(--muted);
    line-height: 1.5;
  }}
  figcaption strong {{ color: var(--ink-soft); }}

  /* Interactive Sandbox (Shrinkflation Calculator) */
  .sandbox {{
    background: var(--amber-bg);
    border: 1px solid #f3d9a4;
    border-radius: 8px;
    padding: 16px 20px;
    margin: 20px 0;
  }}
  .sandbox-title {{
    font-size: 0.82rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.05em; color: var(--amber); margin-bottom: 10px;
  }}
  .preset-btns {{ display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 12px; }}
  .preset-btns button {{
    background: #fff; border: 1px solid #e2c588; border-radius: 5px;
    padding: 4px 10px; font-size: 0.8rem; cursor: pointer; color: var(--ink);
  }}
  .preset-btns button:hover {{ background: #fef3c7; }}
  .sandbox-grid {{
    display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 10px; margin-bottom: 12px;
  }}
  .sandbox label {{ display: block; font-size: 0.78rem; color: var(--ink-soft); margin-bottom: 3px; }}
  .sandbox input[type="number"] {{
    width: 100%; padding: 6px 8px; border: 1px solid #d6c59e; border-radius: 5px;
    background: #fff; font-size: 0.9rem;
  }}
  .sandbox-out {{
    background: #fff; border: 1px solid #ead8ae; border-radius: 6px;
    padding: 10px 14px; font-size: 0.9rem;
  }}

  /* Advisor Q&A Accordion */
  details.qa {{
    background: var(--card);
    border: 1px solid var(--rule);
    border-radius: 6px;
    padding: 12px 16px;
    margin: 14px 0;
  }}
  details.qa summary {{
    cursor: pointer;
    font-weight: 600;
    color: var(--ink);
    font-size: 0.92rem;
  }}
  details.qa p {{
    margin: 10px 0 2px;
    font-size: 0.9rem;
    color: var(--ink-soft);
  }}

  /* 1-Liner Advisor Pitch (Clean Editorial Pull-Quote) */
  .pitch {{
    background: var(--teal-bg);
    border: 1px solid #b2e5df;
    border-left: 4px solid var(--teal);
    border-radius: 6px;
    padding: 14px 18px;
    margin: 22px 0 8px;
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 14px;
  }}
  .pitch .p-tag {{
    font-size: 0.73rem; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.06em; color: var(--teal); margin-bottom: 4px;
  }}
  .pitch .p-text {{
    font-family: Georgia, serif;
    font-size: 1.01rem;
    color: var(--ink);
    line-height: 1.55;
  }}
  .copy-btn {{
    background: #fff; border: 1px solid #99d6cf; color: var(--teal);
    border-radius: 5px; padding: 5px 10px; font-size: 0.78rem;
    cursor: pointer; white-space: nowrap; font-weight: 600;
  }}
  .copy-btn:hover {{ background: var(--teal); color: #fff; }}

  /* Tables */
  .controls {{ display: flex; flex-wrap: wrap; gap: 8px; margin: 12px 0; }}
  .controls input, .controls select {{
    padding: 6px 10px; border: 1px solid var(--rule); border-radius: 5px;
    background: #fff; font-size: 0.85rem; color: var(--ink);
  }}
  .table-wrap {{
    max-height: 340px; overflow-y: auto;
    border: 1px solid var(--rule); border-radius: 6px; background: #fff;
  }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.83rem; }}
  th, td {{ padding: 8px 10px; border-bottom: 1px solid #eeece4; text-align: left; }}
  th {{ background: #f5f4ef; font-weight: 700; color: var(--ink-soft); position: sticky; top: 0; }}
  tr:hover td {{ background: #faf9f5; }}

  .cite {{
    font-size: 0.82rem; color: var(--muted);
    background: #f5f4ef; padding: 2px 7px; border-radius: 4px;
    display: inline-block; margin: 2px 4px 6px 0;
  }}

  .cheat-list {{ list-style: none; padding: 0; margin: 16px 0; }}
  .cheat-list li {{
    background: var(--card); border: 1px solid var(--rule); border-left: 4px solid var(--teal);
    border-radius: 6px; padding: 12px 16px; margin-bottom: 10px;
  }}
  .cheat-list .cl-title {{ font-size: 0.76rem; font-weight: 700; text-transform: uppercase; color: var(--teal); letter-spacing: 0.05em; }}
  .cheat-list .cl-text {{ font-family: Georgia, serif; font-size: 0.96rem; margin-top: 3px; }}

  @media print {{
    aside.toc, .copy-btn, .controls, .sandbox {{ display: none !important; }}
    .page {{ display: block; padding: 0; }}
    section.chapter {{ page-break-inside: avoid; }}
  }}
</style>
</head>
<body>

<div class="page">

  <!-- LEFT TABLE OF CONTENTS -->
  <aside class="toc">
    <div class="toc-title">İçindekiler</div>
    <a href="#intro">0. Neden Bu Çalışma?</a>
    <a href="#shrink">1. Shrinkflation &amp; Skimpflation</a>
    <a href="#cheap">2. Cheapflation</a>
    <a href="#weekend">3. Haftasonu TÜFE &amp; Gün Etkisi</a>
    <a href="#vulnerable">4. Engelli &amp; Hasta Sepetleri</a>
    <a href="#stockdisp">5. Stockout &amp; Fiyat Makası</a>
    <a href="#agenda">6. 14 Yeni Makale Fikri</a>
    <a href="#cheatsheet">7. Hocaya Sunum Özeti (Tümü)</a>
    <div class="toc-meta">
      <b>Veri Seti:</b> IRS (Şub–Ara 2026)<br>
      <b>Kapsam:</b> ~110 mağaza, 13 COICOP<br>
      <b>Referans:</b> BPP (MIT), Pricing Lab (Harvard), Inflación Verdadera
    </div>
  </aside>

  <!-- MAIN EDUCATIONAL READING COLUMN -->
  <article>
    <div id="intro">
      <div class="doc-kicker">IRS Araştırma Ders Notu &amp; Sunum Rehberi</div>
      <h1>Manşet TÜFE'nin Ötesinde: Günlük Online Fiyat Verisinden Ne Öğrendik?</h1>
      <p class="lead">
        Bu rehber, elimizdeki günlük web-kazıma fiyat verisiyle (Şubat–Aralık 2026) uyguladığımız 6 mikro-ekonomik analizi adım adım kavraman ve danışman hocana net bir akademik çerçeveyle anlatabilmen için hazırlandı.
      </p>
      <div class="meta-strip">
        <div><strong>Veri Aralığı:</strong> Şubat – 24 Aralık 2026</div>
        <div><strong>Gıda Verisi:</strong> 27 market (872.330 aylık ürün-market gözlemi)</div>
        <div><strong>Genel TÜFE:</strong> 13 kategori, ~690 bin eşleşen SKU/ay</div>
      </div>

      <div class="concept-box">
        <div class="box-label">Büyük Resim: Neden BPP, Inflación Verdadera ve Pricing Lab?</div>
        Resmi TÜFE bize ayda tek bir sayı verir. <b>Alberto Cavallo ve Roberto Rigobon</b> (MIT <i>Billion Prices Project</i>, Arjantin <i>Inflación Verdadera</i> ve Harvard <i>Pricing Lab</i>) şunu gösterdi: her gün internetten toplanan ham etiket verisiyle sadece genel enflasyonu değil, <b>gizli gramaj düşüşlerini</b>, <b>ucuz ürünlerin pahalıdan hızlı zamlanmasını</b>, <b>haftanın günü fiyat stratejilerini</b>, <b>stok tükenmelerini</b> ve <b>kırılgan grupların (hasta/engelli) gerçek yaşam maliyetini</b> de ölçebiliriz. Biz de tam olarak bu 6 soruyu Türkiye verisinde test ettik.
      </div>
    </div>

    <!-- =================================================================== -->
    <!-- CHAPTER 1: SHRINKFLATION & SKIMPFLATION -->
    <!-- =================================================================== -->
    <section id="shrink" class="chapter">
      <div class="chapter-num">Bölüm 1</div>
      <h2>Shrinkflation (Gramaj Düşüşü) ve Skimpflation (Kalite Düşüşü)</h2>
      <div>
        <span class="cite">Cavallo &amp; Rigobon (2016, JEP)</span>
        <span class="cite">27 Gıda Marketi • 196 Geçiş • 159 Enflasyonist Vaka</span>
      </div>

      <h3>1. Kavram Nedir? (İki Terimi Karıştırmayalım!)</h3>
      <p>
        İktisat literatüründe iki kavram kesin olarak ayrılır ve makalede doğru kullanmak çok önemlidir:
      </p>
      <ul>
        <li><b>Shrinkflation (Küçülme Enflasyonu):</b> Ürünün <i>gramajının/miktarının</i> düşürülüp fiyatının aynı kalması (veya artması). Örn: 225g kaşarın 200g'a düşmesi.</li>
        <li><b>Skimpflation (Kalite Kısma Enflasyonu):</b> Ürünün <i>içerik veya hizmet kalitesinin</i> düşürülmesi. Örn: Kaşar peynirinin "tost/eritme peynirine", dana sucuğun "piliç/hindi" sucuğa dönüşmesi.</li>
      </ul>

      <h3>2. Nasıl Hesapladık?</h3>
      <p>
        Her ürün adından gramaj/hacim/adet bilgisini (<code>200 g</code>, <code>1,5 L</code>, <code>6x200 ml</code>) çıkarıp aynı markette büyük gramajlı ürünün raflardan kalktığı ve kısa süre sonra (en fazla 21 gün çakışmayla, ki sürekli birlikte satılan 500g–1kg boylarıyla karışmasın!) daha küçük gramajlı (%2–%50 arası küçülmüş) halinin geldiği geçişleri yakaladık. Ayrıca senin önerdiğin <b>1–2 karakter isim farkı (Levenshtein ≤ 2)</b> kuralının ne kadarını yakaladığını test ettik.
      </p>
      <div class="formula-box">
        Gizli Enflasyon (puan) = Birim Fiyat Artışı (%) − Etiket Fiyat Artışı (%)<br>
        Birim Fiyat Artışı (%) = [ (P_yeni / W_yeni) / (P_eski / W_eski) − 1 ] × 100
        <div class="ex">
          <b>Gerçek Örneğimiz (Gurmar):</b> <i>Sütaş Kaşar Peyniri 225 Gr</i> (₺149,95 → kg'ı ₺666,44) kalktı, yerine <i>200 Gr</i> (₺149,90 → kg'ı ₺749,50) geldi. Etiket <b>%0 değişti</b>, ama birim fiyat <b>+%12,5 arttı</b>! Standart TÜFE bunu %0 görür.
        </div>
      </div>

      <!-- INTERACTIVE EDUCATIONAL WIDGET -->
      <div class="sandbox">
        <div class="sandbox-title">Kendin Dene: Shrinkflation Gizli Enflasyon Hesaplayıcı (Bizim Veriden Gerçek Örnekler)</div>
        <div class="preset-btns">
          <button onclick="setPreset(225, 149.95, 200, 149.90)">Sütaş Kaşar (225g→200g)</button>
          <button onclick="setPreset(310, 99.95, 200, 99.95)">Burcu Kapari (310g→200g)</button>
          <button onclick="setPreset(500, 339.00, 450, 419.00)">Namet Sucuk (500g→450g)</button>
          <button onclick="setPreset(200, 169.90, 180, 219.95)">Bahçıvan Dil Peyniri (200g→180g)</button>
          <button onclick="setPreset(55, 55.00, 50, 55.00)">Beşler Salam (55g→50g)</button>
        </div>
        <div class="sandbox-grid">
          <div><label>Eski Gramaj (g)</label><input type="number" id="inW0" value="225" oninput="calcShrink()"></div>
          <div><label>Eski Fiyat (TL)</label><input type="number" id="inP0" value="149.95" step="0.05" oninput="calcShrink()"></div>
          <div><label>Yeni Gramaj (g)</label><input type="number" id="inW1" value="200" oninput="calcShrink()"></div>
          <div><label>Yeni Fiyat (TL)</label><input type="number" id="inP1" value="149.90" step="0.05" oninput="calcShrink()"></div>
        </div>
        <div class="sandbox-out" id="shrinkOut"></div>
      </div>

      <h3>3. Verimiz Ne Diyor?</h3>
      <div class="stat-row">
        <div class="stat"><div class="s-val">159 / 196</div><div class="s-lbl">Enflasyonist shrinkflation vakası (118 saf + 41 çifte sıkıştırma)</div></div>
        <div class="stat"><div class="s-val red">+20.0 puan</div><div class="s-lbl">Sadece etkilenen 159 ürünün kendi içinde medyan gizli zam (gramaj -%16.7, etiket %0)</div></div>
        <div class="stat"><div class="s-val teal">+0.03 – 0.15p</div><div class="s-lbl">Tüm gıda sepetine toplam ağırlıksız katkı (SKU payı %0.12–0.39; BLS ile uyumlu)</div></div>
        <div class="stat"><div class="s-val blue">70.9%</div><div class="s-lbl">1–2 karakter farkıyla (Levenshtein ≤ 2) yakalanan oran</div></div>
      </div>

      <div class="controls">
        <input type="text" id="shrinkSearch" placeholder="Ürün veya market ara (örn. Sütaş, Bahçıvan, Gurmar)..." style="min-width:260px;">
        <select id="shrinkTypeFilter">
          <option value="all">Tüm Geçişler (196)</option>
          <option value="pure_shrinkflation">Saf Shrinkflation (118)</option>
          <option value="double_squeeze_shrink_and_hike">Çifte Sıkıştırma: Gramaj↓ + Zam↑ (41)</option>
          <option value="proportional_downsizing">Orantılı Küçülme (37)</option>
        </select>
      </div>
      <div class="table-wrap">
        <table id="shrinkTable">
          <thead>
            <tr><th>Market</th><th>Eski Ürün</th><th>Yeni Ürün</th><th>Gramaj</th><th>Etiket</th><th>Birim</th><th>Gizli</th></tr>
          </thead>
          <tbody></tbody>
        </table>
      </div>

      <h3>4. Skimpflation (Kalite Kayması) Bulgusu</h3>
      <p>
        Ürün başlıklarında içerik tablosu yazmadığı için skimpflation'ı iki yolla yakaladık: (1) Birebir isim değişimi — <i>İçim Dilimli Kaşar Peyniri 500 Gr</i> (₺249,90) kalkıp yerine <i>İçim Dilimli Tost Peyniri 500 Gr</i> (₺259,95, <b>+%4,0 zam</b>) geldi. (2) Aylık raf kompozisyonu kayması: Şubat'tan Aralık'a raflardaki <b>piliç/hindi şarküteri payı +%11,3 puan</b>, <b>yarım/az yağlı süt ürünü payı +%7,4 puan</b> arttı.
      </p>
      <figure>
        <div class="chart-wrap"><canvas id="skimpChart"></canvas></div>
        <figcaption><strong>Şekil 1.</strong> 11 büyük markette düşük kalite ikame ürünlerin kategori içi katalog payı (Şubat–Aralık 2026). Piliç/hindi şarküteri payı %44'ten %55'e çıkarak dana ürünlerin önüne geçti.</figcaption>
      </figure>

      <details class="qa">
        <summary>Hoca Ne Sorabilir? — "Aynı ürünün 500g ve 1kg boyları zaten hep birlikte satılmıyor mu, bunları shrinkflation sanmış olabilir misiniz?"</summary>
        <p><b>Cevap:</b> Hayır, bunu engellemek için 3 katı filtre koyduk: (1) Büyük boyun marketin son 7 gününden önce tamamen raflardan kaybolmuş olması gerekiyor, (2) küçük boyun ilk 7 günden sonra yeni gelmiş olması gerekiyor, (3) iki boyun aynı anda rafta bulunma (çakışma) süresi en fazla 21 gün olabilir. Böylece sürekli yan yana satılan 500g–1kg gibi çoklu boylar tamamen elendi.</p>
      </details>

      <div class="pitch">
        <div>
          <div class="p-tag">Hocaya 1 Cümlelik Özet — Shrinkflation</div>
          <div class="p-text">“159 enflasyonist shrinkflation vakasında ürün bazında medyan +20 puan gizli birim fiyat artışı yakaladık; tüm katalogdaki ağırlıksız payı küçük (%0.12–0.39) olduğu için genel gıda enflasyonuna doğrudan katkısı ~+0.03–0.15 puanla sınırlı kalsa da (BLS bulgularıyla uyumlu), temel markalarda yoğunlaştığı için tüketici algısını sert etkiliyor.”</div>
        </div>
        <button class="copy-btn" onclick="copyPitch(this)">Kopyala</button>
      </div>
      <div class="pitch">
        <div>
          <div class="p-tag">Hocaya 1 Cümlelik Özet — Skimpflation</div>
          <div class="p-text">“Kalite düşüşünü (skimpflation) katalog kompozisyonu kaymasıyla ölçtük: 10 ayda şarküteride piliç/hindi payı +11.3 puan, süt ürünlerinde yarım/az yağlı payı +7.4 puan artarken kaşar peynirinin zamlı biçimde tost peynirine dönüştüğü birebir vakalar yakalandı.”</div>
        </div>
        <button class="copy-btn" onclick="copyPitch(this)">Kopyala</button>
      </div>
    </section>

    <!-- =================================================================== -->
    <!-- CHAPTER 2: CHEAPFLATION -->
    <!-- =================================================================== -->
    <section id="cheap" class="chapter">
      <div class="chapter-num">Bölüm 2</div>
      <h2>Cheapflation: En Ucuz Ürünler En Pahalıdan 2 Kat Hızlı Zamlandı</h2>
      <div>
        <span class="cite">Cavallo &amp; Kryvtsov (2024, Journal of Monetary Economics) — Harvard Pricing Lab</span>
      </div>

      <h3>1. Kavram Nedir?</h3>
      <p>
        <b>Cheapflation</b> kavramını Harvard Pricing Lab başkanı Alberto Cavallo ve Oleksiy Kryvtsov (2024) ortaya attı. Mantığı çok çarpıcı: Enflasyon yükseldiğinde tüketiciler tasarruf etmek için pahalı markalardan ucuz/ekonomik markalara kaçar ("trading down"). Bu ani talep artışı yüzünden üreticiler ve marketler <b>en ucuz ürünlere en yüksek oranda zam yapar</b>. Sonuçta enflasyon dar gelirliyi, lüks tüketenden çok daha sert vurur (regresif enflasyon).
      </p>

      <h3>2. Nasıl Hesapladık?</h3>
      <p>
        27 gıda marketindeki <b>872.330 aylık ürün-market gözlemini</b> kullandık. Her ay, her marketin her 7 haneli COICOP alt kategorisinde (örn. sadece yoğurtlar kendi içinde, sadece zeytinyağları kendi içinde) ürünleri önceki ayın fiyatına göre sıralayıp 4 gruba böldük: <b>Q1 (En Ucuz %25)</b> ... <b>Q4 (En Pahalı %25)</b>. Sonra her grubun Jevons geometrik enflasyonunu hesapladık.
      </p>

      <div class="stat-row">
        <div class="stat"><div class="s-val red">+17.94%</div><div class="s-lbl">Q1 (En Ucuz %25) kümülatif gıda enflasyonu</div></div>
        <div class="stat"><div class="s-val teal">+9.51%</div><div class="s-lbl">Q4 (En Pahalı %25) kümülatif gıda enflasyonu</div></div>
        <div class="stat"><div class="s-val red">+8.43 puan</div><div class="s-lbl">Cheapflation makası (Q1 − Q4) — 10 ayın 9'unda pozitif</div></div>
        <div class="stat"><div class="s-val blue">3.1× fark</div><div class="s-lbl">İndirim marketlerinde Q1 (+%10.7) vs Q4 (+%3.5)</div></div>
      </div>

      <figure>
        <div class="chart-wrap"><canvas id="cheapQChart"></canvas></div>
        <figcaption><strong>Şekil 2.</strong> Aynı 7 haneli COICOP gıda kategorisi içinde en ucuz %25 (Q1) vs en pahalı %25 (Q4) ürünlerin kümülatif Jevons endeksi (Şubat 2026 = 100). Her ay ayda 31k–63k eşleşen SKU üzerinden hesaplanmıştır.</figcaption>
      </figure>

      <figure>
        <div class="chart-wrap"><canvas id="cheapDiscChart"></canvas></div>
        <figcaption><strong>Şekil 3.</strong> Sadece indirim marketleri (A101, ŞOK, Hakmar, Tarım Kredi) içindeki aylık Q1 vs Q4 enflasyonu. Gözlenen 7 ayın 7'sinde de en ucuz ürünler daha hızlı zamlandı (özellikle Ekim'de +%2.92 vs +%0.55).</figcaption>
      </figure>

      <details class="qa">
        <summary>Hoca Ne Sorabilir? — "Veri setinde BİM yok, o zaman indirim marketi cheapflation sonucunuz eksik değil mi?"</summary>
        <p><b>Cevap:</b> BİM'in eksikliğini sınırlılık olarak açıkça belirtiyoruz; ancak veri setimizde 4 büyük indirim/kooperatif zinciri (A101, ŞOK, Hakmar, Tarım Kredi) zaten var. Üstelik Cavallo &amp; Kryvtsov'un (2024) asıl cheapflation tanımı <i>marketler arası değil, aynı market ve aynı ürün kategorisi içi (within-store, within-category)</i> fiyat çeyreklikleriyle ölçülür; biz her iki yöntemi birlikte doğruladık.</p>
      </details>

      <div class="pitch">
        <div>
          <div class="p-tag">Hocaya 1 Cümlelik Özet — Cheapflation</div>
          <div class="p-text">“Cavallo ve Kryvtsov (2024) yöntemiyle 872 bin gıda gözleminde aynı alt kategorideki en ucuz %25 ürünün (+%17.9) en pahalı %25'ten (+%9.5) neredeyse 2 kat hızlı zamlandığını (+8.4 puan), A101/ŞOK gibi indirim marketlerinde bu makasın 3 kata çıktığını gösterdik.”</div>
        </div>
        <button class="copy-btn" onclick="copyPitch(this)">Kopyala</button>
      </div>
    </section>

    <!-- =================================================================== -->
    <!-- CHAPTER 3: WEEKEND VS WEEKDAY -->
    <!-- =================================================================== -->
    <section id="weekend" class="chapter">
      <div class="chapter-num">Bölüm 3</div>
      <h2>Haftasonu Enflasyonu ve Haftanın Günü Fiyatlama Döngüsü</h2>
      <div>
        <span class="cite">Cavallo (2018, REStat) — Scraped Data and Sticky Prices</span>
        <span class="cite">Birebir turkey_inflation.py TÜİK Motoru • 46–47 Hafta</span>
      </div>

      <h3>1. Kavram Nedir?</h3>
      <p>
        Çalışan kesim alışverişini çoğunlukla haftasonu yapar. Eğer marketler haftasonuna özel kampanya veya fiyat ayarlaması yapıyorsa, <b>sadece haftasonu günleriyle hesaplanan TÜFE</b> ile tüm ayın ortalaması farklılaşır mı? Ayrıca BPP literatüründe önemli bir soru şudur: Perakendeciler fiyatları haftanın her günü eşit olasılıkla mı değiştirir, yoksa belirli günlerde mi?
      </p>

      <h3>2. Verimiz Ne Diyor?</h3>
      <p>
        Mevcut <code>turkey_inflation.py</code> hesaplayıcısını hiç değiştirmeden, <b>örneklem kaymasını (composition bias) sıfırlamak için her ay hem haftasonu hem haftaiçi verisi bulunan birebir aynı ürün-mağaza ve kira havuzunu</b> (ortak örneklem) kullanarak <i>Sadece Haftasonu (Cmt–Paz)</i>, <i>Tüm Günler</i> ve <i>Sadece Haftaiçi (Pzt–Cum)</i> TÜFE'sini hesapladık. Ayrıca ardışık günlerde (~230k–318k ürün/gün) fiyat değişim sıklığını ve yönünü ölçtük:
      </p>
      <div class="stat-row">
        <div class="stat"><div class="s-val teal">108.57</div><div class="s-lbl">Sadece Haftasonu TÜFE (en düşük — haftasonu indirim etkisi!)</div></div>
        <div class="stat"><div class="s-val blue">109.91</div><div class="s-lbl">Tüm Günler TÜFE (tam ortada)</div></div>
        <div class="stat"><div class="s-val red">111.84</div><div class="s-lbl">Sadece Haftaiçi TÜFE (Haftasonundan +3.26 puan yüksek)</div></div>
        <div class="stat"><div class="s-val">Salı %3.12 / Paz %0.95</div><div class="s-lbl">Cum -%1.33 indirim → Pzt +%7.20 yukarı sıfırlama</div></div>
      </div>

      <figure>
        <div class="chart-wrap"><canvas id="dowChart"></canvas></div>
        <figcaption><strong>Şekil 4.</strong> Haftanın gününe göre fiyat değiştiren ürün oranı (mavi sütunlar, sol eksen) ve fiyat değiştiren ürünlerin medyan değişim yönü (kırmızı çizgi, sağ eksen). Perşembe–Cuma medyan değişim negatife düşüyor, Pazartesi +%7.20 ile sert toparlanıyor.</figcaption>
      </figure>

      <figure>
        <div class="chart-wrap"><canvas id="weekendCpiChart"></canvas></div>
        <figcaption><strong>Şekil 5.</strong> Ortak örneklem (balanced common-sample) TÜİK-ağırlıklı hesaplayıcıyla Sadece Haftasonu (108.57), Tüm Günler (109.91) ve Sadece Haftaiçi (111.84) kümülatif TÜFE endeksleri (Şubat 2026 = 100). Temmuz–Aralık boyunca her ay haftasonu enflasyonu haftaiçinden düşük seyretti.</figcaption>
      </figure>

      <div class="pitch">
        <div>
          <div class="p-tag">Hocaya 1 Cümlelik Özet — Haftasonu TÜFE &amp; Gün Etkisi</div>
          <div class="p-text">“Ortak örneklemde TÜİK hesaplayıcısını haftasonu/haftaiçi ayırdığımızda Sadece Haftasonu TÜFE'si (+%8.57) Haftaiçi'nden (+%11.84) 3.26 puan daha düşük çıktı (Tüm Günler tam ortada +%9.91); bunun mekanizması da günlük veride net: Perşembe–Cuma indirim (-%1.33), Pazar fiyat katılığı (%0.95 değişim) ve Pazartesi yukarı yönlü sıfırlama (+%7.20).”</div>
        </div>
        <button class="copy-btn" onclick="copyPitch(this)">Kopyala</button>
      </div>
    </section>

    <!-- =================================================================== -->
    <!-- CHAPTER 4: DISABILITY & CHRONIC ILLNESS -->
    <!-- =================================================================== -->
    <section id="vulnerable" class="chapter">
      <div class="chapter-num">Bölüm 4</div>
      <h2>Engelli ve Kronik Hasta Bireylere Özel Açlık Sınırı ve Enflasyon</h2>
      <div>
        <span class="cite">Inflación Verdadera (Cavallo 2013)</span>
        <span class="cite">Estévez et al. (Eur J Clin Nutr) • Lee et al. (Nutrients)</span>
        <span class="cite">Zaidi &amp; Burchardt (2005) • Morciano et al. (2015)</span>
      </div>

      <h3>1. Kavram Nedir?</h3>
      <p>
        Standart açlık sınırı (Türk-İş veya bizim depodaki 16 ürünlük sepet) sağlıklı bir bireyin normal ekmek, normal yoğurt, normal meyve yiyebildiğini varsayar. Oysa <b>Çölyak hastaları</b> glutensiz ürün, <b>Diyabet hastaları</b> düşük glisemik indeksli/şekersiz gıda, <b>engelli bireyler</b> ise tekerlekli sandalye, ortopedik/medikal cihaz, fizik tedavi ve yüksek sağlık harcamasına mecburdur. Literatürde buna <b>"Extra Cost of Disability"</b> ve <b>"Celiac Tax"</b> denir.
      </p>

      <h3>2. Üç Katmanlı Bulgularımız</h3>
      <div class="stat-row">
        <div class="stat"><div class="s-val red">₺37.953 (+%4.88)</div><div class="s-lbl">Çölyak açlık sınırı (Standart ₺36.188'e göre +2.20p fazla enf.)</div></div>
        <div class="stat"><div class="s-val">+2.35 puan</div><div class="s-lbl">Diyabet/Düşük-GI sepetinin standarttan fazla kümülatif enflasyonu</div></div>
        <div class="stat"><div class="s-val red">+%7.51 (%98.7 zam)</div><div class="s-lbl">Poylin tekerlekli sandalye sadece 2 ayda (Ekim→Aralık)</div></div>
        <div class="stat"><div class="s-val blue">+1.32 puan</div><div class="s-lbl">Engelli hane ağırlıklı TÜFE (109.25 vs TÜİK 107.93)</div></div>
      </div>

      <figure>
        <div class="chart-wrap"><canvas id="dietChart"></canvas></div>
        <figcaption><strong>Şekil 6.</strong> 4 kişilik hanenin aylık gıda açlık sınırı (TL): Standart vs Çölyak (Glutensiz), Diyabet (Düşük-GI) ve Laktozsuz sepetler. Glutensiz ekmek/un kg fiyatı market ekmeğinin 1.70×, fırın ekmeğinin ~4.5× katı.</figcaption>
      </figure>

      <figure>
        <div class="chart-wrap"><canvas id="healthBarChart"></canvas></div>
        <figcaption><strong>Şekil 7.</strong> <code>06_Health</code> kategorisinde Ekim–Aralık 2026 (2 aylık) Jevons enflasyonu. Devletin Euro kuruyla sabitlediği ilaçlar (<i>Selçuk Ecza</i>, 5.538 SKU) -%0.05 ile donuk kalırken, düzenlenmemiş engelli/medikal cihazlar +%4.2 ile +%9.0 arası sıçradı.</figcaption>
      </figure>

      <details class="qa">
        <summary>Hoca Ne Sorabilir? — "İlaç fiyatları neden -%0.05 çıktı, veride hata mı var?"</summary>
        <p><b>Cevap:</b> Tam tersine, bu verimizin doğruluğunu kanıtlayan harika bir bulgu! Türkiye'de beşeri ilaç fiyatları İlaç Fiyat Kararnamesi ile yıllık sabit Euro kuruna bağlıdır, bu yüzden Ekim–Aralık arasında %98.6'sı hiç değişmedi (<i>regulated price stickiness</i>). Buna karşılık aynı <code>06_Health</code> kategorisindeki düzenlenmemiş tekerlekli sandalye (+%7.51), hasta karyolası (+%4.17) ve lensler (+%8.98) hızla zamlandı — yani sağlık enflasyonu engelli/kronik hastayı ilacın dışındaki kalemlerden vuruyor.</p>
      </details>

      <div class="pitch">
        <div>
          <div class="p-tag">Hocaya 1 Cümlelik Özet — Engelli &amp; Kronik Hasta</div>
          <div class="p-text">“Özel diyet açlık sınırlarında Çölyak (+2.20p) ve Diyabet (+2.35p) sepetleri standarttan daha hızlı arttı; sağlık verisinde ise düzenlenmiş ilaçlar donukken (-%0.05) engelli tekerlekli sandalyeleri sadece 2 ayda +%7.51 (%98.7 zamlı) artarak engelli hanesine +1.32 puan ek enflasyon yükledi.”</div>
        </div>
        <button class="copy-btn" onclick="copyPitch(this)">Kopyala</button>
      </div>
    </section>

    <!-- =================================================================== -->
    <!-- CHAPTER 5: STOCKOUTS & PRICE DISPERSION -->
    <!-- =================================================================== -->
    <section id="stockdisp" class="chapter">
      <div class="chapter-num">Bölüm 5</div>
      <h2>Geçici Stok Tükenmesi (Stockout) ve Marketler Arası Fiyat Makası</h2>
      <div>
        <span class="cite">Cavallo &amp; Kryvtsov (2023, JIE) — Stockouts</span>
        <span class="cite">Nakamura et al. (2018, QJE) &amp; Sheremirov (2020, JME)</span>
      </div>

      <h3>1. Kavram Nedir?</h3>
      <p>
        <b>Stockout (Stok Tükenmesi):</b> Online markette dün var olan, bugün kaybolan ama 1 hafta sonra geri gelen ürün kalıcı olarak kaldırılmamıştır; <b>stoğu tükenmiştir</b>. Cavallo &amp; Kryvtsov (2023) bu oranın tedarik darboğazı ve enflasyon için öncü gösterge olduğunu kanıtladı.<br>
        <b>Fiyat Makası (Cross-Store Dispersion):</b> Tamamen aynı marka ve gramajdaki bir ürün 3 veya daha fazla markette aynı ay içinde ne kadar farklı fiyatlara satılıyor? Makas ne kadar açıksa tüketicinin fiyat arama (search) maliyeti o kadar yüksektir.
      </p>

      <figure>
        <div class="chart-wrap"><canvas id="stockoutChart"></canvas></div>
        <figcaption><strong>Şekil 8.</strong> Sağlıklı kazıma günlerinde geçici stok tükenmesi oranı (%). Şubat'ta %3.05'ten Ağustos–Eylül'de %12.4'e çıkıp Aralık'ta %4.51'e geriledi.</figcaption>
      </figure>

      <figure>
        <div class="chart-wrap"><canvas id="dispChart"></canvas></div>
        <figcaption><strong>Şekil 9.</strong> En az 3 farklı markette birebir aynı adla satılan ~2.500 üründe ortalama Max/Min fiyat oranı (sol eksen) ve varyasyon katsayısı CV % (sağ eksen). Aynı ürün bir markette diğerinden ortalama %31–46 daha pahalı satılıyor.</figcaption>
      </figure>

      <div class="pitch">
        <div>
          <div class="p-tag">Hocaya 1 Cümlelik Özet — Stockout &amp; Fiyat Makası</div>
          <div class="p-text">“Cavallo ve Kryvtsov (2023) yöntemiyle geçici stok tükenmelerinin yaz aylarında %12.4'e tırmandığını ölçtük; ayrıca en az 3 markette satılan ~2.500 birebir aynı üründe marketler arası ortalama fiyat makasının %31–46 (1.31–1.46×) bandında kaldığını gösterdik.”</div>
        </div>
        <button class="copy-btn" onclick="copyPitch(this)">Kopyala</button>
      </div>
    </section>

    <!-- =================================================================== -->
    <!-- CHAPTER 6: 14 FUTURE IDEAS -->
    <!-- =================================================================== -->
    <section id="agenda" class="chapter">
      <div class="chapter-num">Bölüm 6</div>
      <h2>Sırada Ne Var? Tahminleme Hariç 14 Yeni Makale Fikri</h2>
      <p>
        Gemini Helium literatür taramasıyla BPP, Harvard Pricing Lab, ECB PRISMA ve AER/QJE/JPE/JME dergilerinden çıkardığımız, <b>tahminleme (forecasting) dışındaki</b> 14 yayınlanabilir araştırma fikri:
      </p>
      <div class="controls">
        <select id="ideaFilter">
          <option value="all">Tümü (14 Fikir)</option>
          <option value="zero">Sıfır Ek Veri Gerektirenler (9 Fikir — Hemen Yapılabilir)</option>
          <option value="ext">Ücretsiz Kamu Verisi (TCMB/Resmî Gazete) Eklemeli (5 Fikir)</option>
        </select>
      </div>
      <div class="table-wrap" style="max-height:460px;">
        <table id="ideaTable">
          <thead><tr><th>#</th><th>Araştırma Fikri</th><th>Ek Veri?</th><th>Temel Literatür</th></tr></thead>
          <tbody></tbody>
        </table>
      </div>

      <div class="pitch">
        <div>
          <div class="p-tag">Hocaya 1 Cümlelik Özet — Sıradaki Makale Önerisi</div>
          <div class="p-text">“Tahminleme dışında sıfır ek veriyle hemen çıkabilecek en güçlü 3 yeni makale adayımız: yüksek enflasyonda 'gizli zam' olarak çalışan V-şekilli indirimler (EJR 2011), 99-sonlu psikolojik fiyatların basamak göçü (Strulov-Shlain 2024) ve ECB PRISMA ile karşılaştırmalı Kurtosis/Frekans parasal etki istatistiği (Alvarez et al. 2025).”</div>
        </div>
        <button class="copy-btn" onclick="copyPitch(this)">Kopyala</button>
      </div>
    </section>

    <!-- =================================================================== -->
    <!-- CHAPTER 7: CHEAT SHEET -->
    <!-- =================================================================== -->
    <section id="cheatsheet" class="chapter">
      <div class="chapter-num">Bölüm 7</div>
      <h2>Hocaya Toplantıda Okuyabileceğin Tek Sayfa Özet (Tüm 1-Linerlar)</h2>
      <p>Toplantıya girmeden önce sadece bu 7 cümleye göz atman yeterli:</p>
      <ul class="cheat-list" id="cheatList"></ul>
    </section>

  </article>
</div>

<script>
const DATA = {data_json};

function copyPitch(btn) {{
  const text = btn.parentElement.querySelector('.p-text').textContent;
  navigator.clipboard.writeText(text).then(() => {{
    const orig = btn.textContent;
    btn.textContent = 'Kopyalandı';
    setTimeout(() => btn.textContent = orig, 1400);
  }});
}}

// Populate Cheat Sheet at bottom from all .pitch boxes
const cheatList = document.getElementById('cheatList');
document.querySelectorAll('.pitch').forEach(p => {{
  const li = document.createElement('li');
  li.innerHTML = `<div class="cl-title">${{p.querySelector('.p-tag').textContent}}</div><div class="cl-text">${{p.querySelector('.p-text').textContent}}</div>`;
  cheatList.appendChild(li);
}});

// Shrinkflation interactive calculator
function setPreset(w0, p0, w1, p1) {{
  document.getElementById('inW0').value = w0;
  document.getElementById('inP0').value = p0;
  document.getElementById('inW1').value = w1;
  document.getElementById('inP1').value = p1;
  calcShrink();
}}
function calcShrink() {{
  const w0 = parseFloat(document.getElementById('inW0').value) || 1;
  const p0 = parseFloat(document.getElementById('inP0').value) || 1;
  const w1 = parseFloat(document.getElementById('inW1').value) || 1;
  const p1 = parseFloat(document.getElementById('inP1').value) || 1;
  const u0 = (p0 / w0) * 1000;
  const u1 = (p1 / w1) * 1000;
  const sz = ((w1 / w0) - 1) * 100;
  const nom = ((p1 / p0) - 1) * 100;
  const unit = ((u1 / u0) - 1) * 100;
  const hid = unit - nom;
  document.getElementById('shrinkOut').innerHTML =
    `<b>Kg Fiyatı:</b> ₺${{u0.toFixed(2)}} → ₺${{u1.toFixed(2)}} &nbsp;|&nbsp; ` +
    `<b>Gramaj:</b> <span style="color:#b91c1c">${{sz.toFixed(1)}}%</span> &nbsp;|&nbsp; ` +
    `<b>Etiket:</b> ${{nom >= 0 ? '+' : ''}}${{nom.toFixed(1)}}% &nbsp;|&nbsp; ` +
    `<b>Gerçek Birim Zam:</b> <span style="color:#b91c1c"><b>${{unit >= 0 ? '+' : ''}}${{unit.toFixed(1)}}%</b></span> &nbsp;|&nbsp; ` +
    `<b>TÜFE'nin Kaçırdığı Gizli Enflasyon:</b> <span style="color:#1d4ed8"><b>${{hid >= 0 ? '+' : ''}}${{hid.toFixed(1)}} puan</b></span>`;
}}
calcShrink();

// Shrinkflation table
function renderShrinkTable() {{
  const q = document.getElementById('shrinkSearch').value.toLowerCase();
  const t = document.getElementById('shrinkTypeFilter').value;
  const tbody = document.querySelector('#shrinkTable tbody');
  tbody.innerHTML = '';
  DATA.shrink_events.filter(r => {{
    if (t !== 'all' && r.event_type !== t) return false;
    if (q && !(String(r.old_name).toLowerCase().includes(q) || String(r.new_name).toLowerCase().includes(q) || String(r.store).toLowerCase().includes(q))) return false;
    return true;
  }}).slice(0, 100).forEach(r => {{
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td><b>${{r.store}}</b></td>
      <td>${{r.old_name}}</td>
      <td>${{r.new_name}}</td>
      <td style="color:#b91c1c">${{r.size_change_pct}}%</td>
      <td>${{r.nominal_price_change_pct > 0 ? '+' : ''}}${{r.nominal_price_change_pct}}%</td>
      <td><b>${{r.unit_price_change_pct > 0 ? '+' : ''}}${{r.unit_price_change_pct}}%</b></td>
      <td style="color:#1d4ed8"><b>+${{r.hidden_inflation_pp}}p</b></td>`;
    tbody.appendChild(tr);
  }});
}}
document.getElementById('shrinkSearch').addEventListener('input', renderShrinkTable);
document.getElementById('shrinkTypeFilter').addEventListener('change', renderShrinkTable);
renderShrinkTable();

// Clean editorial Chart.js theme
Chart.defaults.color = '#4a5568';
Chart.defaults.borderColor = '#eceae2';
Chart.defaults.font.family = '-apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif';

// Fig 1: Skimpflation
const skValid = DATA.skimp_drift.filter(r => r.month !== '2026-06' && r.month !== '2026-07');
new Chart(document.getElementById('skimpChart'), {{
  type: 'line',
  data: {{
    labels: skValid.map(r => r.month),
    datasets: [
      {{ label: 'Piliç/Hindi Şarküteri (%)', data: skValid.map(r => r.pilic_hindi_share_of_deli_pct), borderColor: '#b91c1c', tension: 0.2, borderWidth: 2.5 }},
      {{ label: 'Yarım/Az Yağlı Süt Ür. (%)', data: skValid.map(r => r.lowfat_share_of_dairy_pct), borderColor: '#b45309', tension: 0.2, borderWidth: 2.5 }},
      {{ label: 'Tost/Eritme Peyniri (%)', data: skValid.map(r => r.tost_eritme_share_of_cheese_pct), borderColor: '#1d4ed8', tension: 0.2, borderWidth: 2.5 }},
      {{ label: 'Riviera Zeytinyağı (%)', data: skValid.map(r => r.riviera_share_of_oliveoil_pct), borderColor: '#0f766e', borderDash: [4,4], tension: 0.2, borderWidth: 2 }}
    ]
  }},
  options: {{ responsive: true, maintainAspectRatio: false }}
}});

// Fig 2: Cheapflation Quartiles
new Chart(document.getElementById('cheapQChart'), {{
  type: 'line',
  data: {{
    labels: DATA.cheap_q.map(r => r.month),
    datasets: [
      {{ label: 'Q1 — En Ucuz %25 (Şub=100)', data: DATA.cheap_q.map(r => r.Q1_Cheapest_index), borderColor: '#b91c1c', backgroundColor: 'rgba(185,28,28,0.07)', fill: true, tension: 0.2, borderWidth: 3 }},
      {{ label: 'Q2 — Orta-Alt', data: DATA.cheap_q.map(r => r.Q2_LowMid_index), borderColor: '#b45309', borderDash: [4,4], tension: 0.2, borderWidth: 1.8 }},
      {{ label: 'Q4 — En Pahalı %25 (Şub=100)', data: DATA.cheap_q.map(r => r.Q4_MostExpensive_index), borderColor: '#0f766e', tension: 0.2, borderWidth: 3 }}
    ]
  }},
  options: {{ responsive: true, maintainAspectRatio: false }}
}});

// Fig 3: Discounters Q1 vs Q4
new Chart(document.getElementById('cheapDiscChart'), {{
  type: 'bar',
  data: {{
    labels: DATA.cheap_disc.map(r => r.month),
    datasets: [
      {{ label: 'İndirim Marketleri Q1 (En Ucuz %25 MoM %)', data: DATA.cheap_disc.map(r => r.Q1_Cheapest_jevons_pct), backgroundColor: '#b91c1c' }},
      {{ label: 'İndirim Marketleri Q4 (En Pahalı %25 MoM %)', data: DATA.cheap_disc.map(r => r.Q4_MostExpensive_jevons_pct), backgroundColor: '#0f766e' }}
    ]
  }},
  options: {{ responsive: true, maintainAspectRatio: false }}
}});

// Fig 4: Day of week
const dayTr = {{ Monday:'Pzt', Tuesday:'Sal', Wednesday:'Çar', Thursday:'Per', Friday:'Cum', Saturday:'Cmt', Sunday:'Paz' }};
new Chart(document.getElementById('dowChart'), {{
  type: 'bar',
  data: {{
    labels: DATA.dow_repricing.map(r => dayTr[r.weekday_name] || r.weekday_name),
    datasets: [
      {{ label: 'Fiyat Değişim Sıklığı (%)', data: DATA.dow_repricing.map(r => r.mean_pct_changed), backgroundColor: 'rgba(29,78,216,0.72)', yAxisID: 'y' }},
      {{ label: 'Medyan Sıfır-Harici Değişim (%)', data: DATA.dow_repricing.map(r => r.mean_median_nonzero), type: 'line', borderColor: '#b91c1c', borderWidth: 3, tension: 0.2, yAxisID: 'y1' }}
    ]
  }},
  options: {{
    responsive: true, maintainAspectRatio: false,
    scales: {{
      y: {{ position: 'left', title: {{ display: true, text: 'Değişen SKU (%)' }} }},
      y1: {{ position: 'right', grid: {{ drawOnChartArea: false }}, title: {{ display: true, text: 'Medyan Yön (%)' }} }}
    }}
  }}
}});

// Fig 5: Weekend vs Weekday CPI
new Chart(document.getElementById('weekendCpiChart'), {{
  type: 'line',
  data: {{
    labels: DATA.weekend_cpi.map(r => r.month),
    datasets: [
      {{ label: 'Tüm Günler TÜFE', data: DATA.weekend_cpi.map(r => r.index_all), borderColor: '#1d4ed8', tension: 0.2, borderWidth: 2.5 }},
      {{ label: 'Sadece Haftasonu (Cmt–Paz)', data: DATA.weekend_cpi.map(r => r.index_weekend), borderColor: '#b91c1c', tension: 0.2, borderWidth: 2.5 }},
      {{ label: 'Sadece Haftaiçi (Pzt–Cum)', data: DATA.weekend_cpi.map(r => r.index_weekday), borderColor: '#0f766e', borderDash: [5,4], tension: 0.2, borderWidth: 2 }}
    ]
  }},
  options: {{ responsive: true, maintainAspectRatio: false }}
}});

// Fig 6: Special Diet Baskets
const dietValid = DATA.diet_baskets.filter(r => r.Standard_Baseline_try != null && r.month !== '2026-06');
new Chart(document.getElementById('dietChart'), {{
  type: 'line',
  data: {{
    labels: dietValid.map(r => r.month),
    datasets: [
      {{ label: 'Standart Sepet (TL)', data: dietValid.map(r => r.Standard_Baseline_try), borderColor: '#1d4ed8', tension: 0.2, borderWidth: 2.5 }},
      {{ label: 'Çölyak / Glutensiz (TL)', data: dietValid.map(r => r.Celiac_GlutenFree_try), borderColor: '#b91c1c', tension: 0.2, borderWidth: 2.5 }},
      {{ label: 'Diyabet / Düşük-GI (TL)', data: dietValid.map(r => r.Diabetes_LowGI_try), borderColor: '#b45309', tension: 0.2, borderWidth: 2.2 }},
      {{ label: 'Laktozsuz (TL)', data: dietValid.map(r => r.LactoseFree_Patient_try), borderColor: '#0f766e', borderDash: [4,4], tension: 0.2, borderWidth: 2 }}
    ]
  }},
  options: {{ responsive: true, maintainAspectRatio: false }}
}});

// Fig 7: Health bar
new Chart(document.getElementById('healthBarChart'), {{
  type: 'bar',
  data: {{
    labels: DATA.health_inf.map(r => r.store),
    datasets: [
      {{ label: '2 Aylık Jevons Enflasyonu (Ekim→Aralık %)', data: DATA.health_inf.map(r => r.jevons_cum_pct),
         backgroundColor: DATA.health_inf.map(r => r.jevons_cum_pct > 3 ? '#b91c1c' : (r.jevons_cum_pct <= 0 ? '#0f766e' : '#b45309')) }}
    ]
  }},
  options: {{ responsive: true, maintainAspectRatio: false, indexAxis: 'y' }}
}});

// Fig 8: Stockouts
new Chart(document.getElementById('stockoutChart'), {{
  type: 'line',
  data: {{
    labels: DATA.stockout.map(r => r.month),
    datasets: [
      {{ label: 'Ortalama Geçici Stockout (%)', data: DATA.stockout.map(r => r.mean_stockout_rate_pct), borderColor: '#b91c1c', backgroundColor: 'rgba(185,28,28,0.08)', fill: true, tension: 0.2, borderWidth: 2.5 }},
      {{ label: 'Medyan Stockout (%)', data: DATA.stockout.map(r => r.median_stockout_rate_pct), borderColor: '#b45309', borderDash: [4,4], tension: 0.2 }}
    ]
  }},
  options: {{ responsive: true, maintainAspectRatio: false }}
}});

// Fig 9: Dispersion
new Chart(document.getElementById('dispChart'), {{
  type: 'line',
  data: {{
    labels: DATA.dispersion.map(r => r.month),
    datasets: [
      {{ label: 'Ortalama Max/Min Oranı (×)', data: DATA.dispersion.map(r => r.mean_max_min_ratio), borderColor: '#0f766e', tension: 0.2, borderWidth: 2.5, yAxisID: 'y' }},
      {{ label: 'Ortalama CV (%)', data: DATA.dispersion.map(r => r.mean_cv_pct), borderColor: '#1d4ed8', borderDash: [4,4], tension: 0.2, borderWidth: 2, yAxisID: 'y1' }}
    ]
  }},
  options: {{
    responsive: true, maintainAspectRatio: false,
    scales: {{
      y: {{ position: 'left', title: {{ display: true, text: 'Max/Min (×)' }} }},
      y1: {{ position: 'right', grid: {{ drawOnChartArea: false }}, title: {{ display: true, text: 'CV (%)' }} }}
    }}
  }}
}});

// 14 Ideas Table
const IDEAS = [
  [1, 'Parasal Şok Yeterli İstatistiği (Kurtosis / Frekans)', false, 'Alvarez et al. (2016 AER; 2025 REStud); Gautier et al. (2024 ECB PRISMA)'],
  [2, 'Fiyat Değişim Dağılımı, Hazard Eğrileri & Senkronizasyon', false, 'Cavallo (2018 REStat); Özmen & Sevinç (2016); Fisher & Konieczny (2000)'],
  [3, '"Gizli Zam" (Stealth Reset) Olarak V-Şekilli İndirimler', false, 'Eichenbaum et al. (2011 AER); Kryvtsov & Vincent (2021 REStud)'],
  [4, 'Psikolojik Fiyat Sonları & Sol Basamak Göçü (.99 → 99 TL)', false, 'Strulov-Shlain (2024 REStud); Levy et al. (2020 JME); Knotek (2008/2011)'],
  [5, 'Asimetrik Fiyat Ayarlaması ("Rockets & Feathers")', true, 'Peltzman (2000 JPE); Tappata (2009 RAND); Aparicio et al. (2024 QME)'],
  [6, 'Algoritmik Fiyatlama, Fiyat Liderliği & Edgeworth Döngüleri', false, 'Brown & MacKay (2023 AEJ:Micro); Assad et al. (2024 JPE); Noel (2007)'],
  [7, 'Çok Ürünlü Menü Maliyeti & Loss-Leader (KVI) Mimarisi', false, 'Midrigan (2011 Econometrica); Alvarez & Lippi (2014); Bonomo et al. (2023 EJ)'],
  [8, 'Ulusal Tek Fiyat vs 46 İlde Kira Yakınsaması', false, 'DellaVigna & Gentzkow (2019 QJE); Cavallo (2017 AER)'],
  [9, 'Günlük Kur Geçişkenliği (Reset-Price ERPT: USD vs EUR)', true, 'Gopinath et al. (2010 AER); Auer et al. (2021 AER)'],
  [10, 'Hedefli Fiyat Kontrolleri: İlaç Euro Kuru & Tarım Kredi', true, 'Aparicio & Cavallo (2021 REStat); Cavallo (2013 JME)'],
  [11, 'KDV / ÖTV ve Asgari Ücret Asimetrik Geçişkenliği', true, 'Benzarti et al. (2020 JPE); Renkin et al. (2022 REStat)'],
  [12, 'Enflasyonun Refah Maliyeti (Dinamik Fiyat Dispersiyonu)', false, 'Nakamura et al. (2018 QJE); Sheremirov (2020 JME)'],
  [13, 'Cinsiyet Bazlı Fiyatlama ("Pink Tax") & 46 İl Alım Gücü', true, 'Moshary et al. (2023 Marketing Sci); Diamond & Moretti (2021 NBER)'],
  [14, 'Ürün Yenileme Yanlılığı & Endeks Formülü Sapması', false, 'Nakamura & Steinsson (2012 AER); Bils (2009 QJE); Argente et al. (2024 JPE)']
];
function renderIdeas() {{
  const f = document.getElementById('ideaFilter').value;
  const tb = document.querySelector('#ideaTable tbody');
  tb.innerHTML = '';
  IDEAS.filter(x => f === 'all' || (f === 'zero' && !x[2]) || (f === 'ext' && x[2])).forEach(x => {{
    const tr = document.createElement('tr');
    tr.innerHTML = `<td><b>${{x[0]}}</b></td><td>${{x[1]}}</td><td>${{x[2] ? 'TCMB / Resmî Gazete' : '<b>Sıfır Ek Veri</b>'}}</td><td style="color:#4a5568">${{x[3]}}</td>`;
    tb.appendChild(tr);
  }});
}}
document.getElementById('ideaFilter').addEventListener('change', renderIdeas);
renderIdeas();
</script>
</body>
</html>
"""

    out_path = _DATA_DIR / "irs_interactive_report.html"
    out_path.write_text(html, encoding="utf-8")
    print(f"Created educational HTML report: {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
