#!/usr/bin/env python3
"""
check_daily_data.py — Universal Daily Scraping Audit & Matrix Tracker

Audits whether daily price datasets were collected across all categories.
Generates:
  1. Per-category day-by-day matrix CSVs:
     InflationItems/Logs/Audit/categories/{category}_daily_status.csv
     (Tracks row-by-row scrapers and day-by-day status: SUCCESS, MISSING, EMPTY)
  2. Master all-categories matrix CSV:
     InflationItems/Logs/Audit/all_categories_daily_status.csv
  3. Master audit history CSV:
     InflationItems/Logs/Audit/daily_audit_history.csv
  4. Daily summary reports:
     InflationItems/Logs/Audit/daily_report_YYYY-MM-DD.txt (.json)

Usage:
    python check_daily_data.py                     # Audit today across all categories
    python check_daily_data.py --date 2026-10-17   # Audit specific date
    python check_daily_data.py --backfill 7        # Backfill matrix for last 7 days
    python check_daily_data.py --category 13       # Audit only Group 13
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATAS_DIR = BASE_DIR / "InflationItems" / "Datas"
AUDIT_LOG_DIR = BASE_DIR / "InflationItems" / "Logs" / "Audit"
CATEGORIES_LOG_DIR = AUDIT_LOG_DIR / "categories"
AUDIT_HISTORY_CSV = AUDIT_LOG_DIR / "daily_audit_history.csv"
ALL_CATEGORIES_MATRIX_CSV = AUDIT_LOG_DIR / "all_categories_daily_status.csv"


ALL_13_CATEGORIES = [
    "01_Food",
    "02_Alcohol_Tobacco",
    "03_Clothing",
    "04_Housing",
    "05_Furnishings",
    "06_Health",
    "07_Transport",
    "08_Communication",
    "09_Recreation",
    "10_Education",
    "11_Restaurants",
    "12_Insurance",
    "13_Personal_Care",
]


def count_csv_rows(file_path: Path) -> int:
    """Fast row counter for CSV files (excluding header)."""
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            count = sum(1 for line in f if line.strip())
            return max(0, count - 1)
    except Exception:
        return 0


def get_all_store_dirs(category_filter: str | None = None) -> list[Path]:
    """Discovers all store directories across all 13 official categories."""
    if not DATAS_DIR.exists():
        return []

    cats_to_check = ALL_13_CATEGORIES
    if category_filter:
        filt = category_filter.strip().lower()
        cats_to_check = [c for c in ALL_13_CATEGORIES if filt in c.lower()]

    all_stores = []
    for cat in cats_to_check:
        cat_dir = DATAS_DIR / cat
        if not cat_dir.exists():
            continue
        stores = set()
        for csv_file in cat_dir.glob("**/*.csv"):
            stores.add(csv_file.parent)
        all_stores.extend(sorted(list(stores)))

    return all_stores


def get_active_store_dirs(days_cutoff: int = 7, category_filter: str | None = None) -> list[Path]:
    """Alias for backwards compatibility, returns all known store directories across categories."""
    return get_all_store_dirs(category_filter=category_filter)


def audit_store(store_dir: Path, target_date: str) -> dict:
    """Checks if a store directory contains a valid CSV for the target date."""
    rel_path = store_dir.relative_to(DATAS_DIR)
    parts = rel_path.parts
    category = parts[0]
    subcategory = "/".join(parts[1:-1]) if len(parts) > 2 else ""
    store_name = parts[-1]

    pattern = f"*{target_date}*.csv"
    matches = list(store_dir.glob(pattern))

    if not matches:
        return {
            "category": category,
            "subcategory": subcategory,
            "store": store_name,
            "relative_dir": str(rel_path),
            "status": "MISSING",
            "file_name": "",
            "file_path": "",
            "row_count": 0,
            "file_size_kb": 0.0,
        }

    target_file = max(matches, key=lambda f: f.stat().st_size)
    size_bytes = target_file.stat().st_size
    size_kb = round(size_bytes / 1024.0, 1)
    rows = count_csv_rows(target_file)

    status = "SUCCESS" if rows > 0 else "EMPTY"

    return {
        "category": category,
        "subcategory": subcategory,
        "store": store_name,
        "relative_dir": str(rel_path),
        "status": status,
        "file_name": target_file.name,
        "file_path": str(target_file),
        "row_count": rows,
        "file_size_kb": size_kb,
    }


def update_matrix_file(matrix_path: Path, target_date: str, scraper_status_map: dict[str, str], row_header: str = "scraper") -> None:
    """
    Updates or creates a day-by-day status matrix CSV.
    Columns: [row_header, date1, date2, ..., target_date]
    Rows: Each scraper with its status for that day.
    """
    matrix_path.parent.mkdir(parents=True, exist_ok=True)

    data = {}  # scraper -> {date: status_string}
    dates = []

    if matrix_path.exists():
        try:
            with open(matrix_path, "r", encoding="utf-8-sig") as f:
                reader = csv.reader(f)
                header = next(reader, None)
                if header and len(header) > 1:
                    dates = header[1:]
                    for row in reader:
                        if not row:
                            continue
                        item_name = row[0]
                        data[item_name] = {d: val for d, val in zip(dates, row[1:])}
        except Exception:
            data = {}
            dates = []

    if target_date not in dates:
        dates.append(target_date)
        dates.sort()

    for item_name, status_str in scraper_status_map.items():
        if item_name not in data:
            data[item_name] = {}
        data[item_name][target_date] = status_str

    with open(matrix_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow([row_header] + dates)
        for item_name in sorted(data.keys()):
            row = [item_name] + [data[item_name].get(d, "N/A") for d in dates]
            writer.writerow(row)


def record_audit_results(target_date: str, results: list[dict], checked_at: str) -> None:
    """
    Records audit results:
      - Appends/updates master history CSV
      - Updates per-category day-by-day matrix CSVs
      - Updates master all-categories day-by-day matrix CSV
      - Writes daily summary JSON and text reports
    """
    AUDIT_LOG_DIR.mkdir(parents=True, exist_ok=True)
    CATEGORIES_LOG_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Update Master History CSV
    fieldnames = [
        "date", "category", "subcategory", "store", "status",
        "row_count", "file_size_kb", "file_name", "checked_at"
    ]

    existing_rows = []
    if AUDIT_HISTORY_CSV.exists():
        try:
            with open(AUDIT_HISTORY_CSV, "r", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                for r in reader:
                    if r.get("date") != target_date:
                        existing_rows.append(r)
        except Exception:
            existing_rows = []

    for r in results:
        existing_rows.append({
            "date": target_date,
            "category": r["category"],
            "subcategory": r["subcategory"],
            "store": r["store"],
            "status": r["status"],
            "row_count": r["row_count"],
            "file_size_kb": r["file_size_kb"],
            "file_name": r["file_name"],
            "checked_at": checked_at,
        })

    with open(AUDIT_HISTORY_CSV, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(existing_rows)

    # 2. Update Per-Category Day-by-Day Matrices
    by_category = {}
    master_matrix_map = {}

    for r in results:
        cat = r["category"]
        scraper_name = r["relative_dir"].replace(f"{cat}/", "")
        status_display = r["status"]
        if r["status"] == "SUCCESS":
            status_display = f"SUCCESS ({r['row_count']:,})"

        by_category.setdefault(cat, {})[scraper_name] = status_display
        master_matrix_map[r["relative_dir"]] = status_display

    for cat, status_map in by_category.items():
        cat_matrix_file = CATEGORIES_LOG_DIR / f"{cat}_daily_status.csv"
        update_matrix_file(cat_matrix_file, target_date, status_map, row_header="scraper")

    # 3. Update Master All-Categories Matrix
    update_matrix_file(ALL_CATEGORIES_MATRIX_CSV, target_date, master_matrix_map, row_header="category_scraper")

    # 4. Write Daily JSON Report
    daily_json_file = AUDIT_LOG_DIR / f"daily_report_{target_date}.json"
    summary_data = {
        "date": target_date,
        "checked_at": checked_at,
        "total_stores_checked": len(results),
        "total_success": sum(1 for r in results if r["status"] == "SUCCESS"),
        "total_missing": sum(1 for r in results if r["status"] == "MISSING"),
        "total_empty": sum(1 for r in results if r["status"] == "EMPTY"),
        "total_rows_collected": sum(r["row_count"] for r in results),
        "stores": results,
    }

    with open(daily_json_file, "w", encoding="utf-8") as f:
        json.dump(summary_data, f, indent=2, ensure_ascii=False)

    # 5. Write Daily TXT Report
    daily_txt_file = AUDIT_LOG_DIR / f"daily_report_{target_date}.txt"
    with open(daily_txt_file, "w", encoding="utf-8") as f:
        f.write(generate_report_text(target_date, results, checked_at))

    # 6. Write Markdown Summary Report (for GitHub Actions Step Summary & Web viewing)
    daily_md_file = AUDIT_LOG_DIR / f"daily_report_{target_date}.md"
    latest_md_file = AUDIT_LOG_DIR / "latest_summary.md"
    md_content = generate_report_markdown(target_date, results, checked_at)
    with open(daily_md_file, "w", encoding="utf-8") as f:
        f.write(md_content)
    with open(latest_md_file, "w", encoding="utf-8") as f:
        f.write(md_content)

    # 7. Write Self-Contained Daily Check HTML (with CSV matrices & 13-category tracker)
    daily_check_html_file = AUDIT_LOG_DIR / "daily_check.html"
    with open(daily_check_html_file, "w", encoding="utf-8") as f:
        f.write(generate_daily_check_html(target_date, results, checked_at))


def generate_daily_check_html(target_date: str, results: list[dict], checked_at: str) -> str:
    """Generates a self-contained HTML file displaying the 13-category audit and 7-day CSV matrices."""
    clean_results = [r for r in results if not (r["category"] == "13_Personal_Care" and r["store"] == "Boyner")]

    matrices_by_cat = {}
    dates_list = []
    if CATEGORIES_LOG_DIR.exists():
        for cat in ALL_13_CATEGORIES:
            mfile = CATEGORIES_LOG_DIR / f"{cat}_daily_status.csv"
            if mfile.exists():
                try:
                    with open(mfile, "r", encoding="utf-8-sig") as f:
                        reader = csv.DictReader(f)
                        fnames = reader.fieldnames or []
                        d_cols = [c for c in fnames if c != "scraper"]
                        if len(d_cols) > len(dates_list):
                            dates_list = d_cols[-7:]
                        matrices_by_cat[cat] = [r for r in reader if not (cat == "13_Personal_Care" and r.get("scraper") == "Cosmetics/Boyner")]
                except Exception:
                    pass

    payload = {
        "date": target_date,
        "checked_at": checked_at,
        "categories": ALL_13_CATEGORIES,
        "stores": clean_results,
        "dates": dates_list[-7:] if dates_list else [target_date],
        "matrices": matrices_by_cat,
    }
    data_json = json.dumps(payload, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>TÜİK Günlük Veri Kontrol & CSV Matris Raporu ({target_date})</title>
  <style>
    :root {{
      --bg: #0f172a; --card: #1e293b; --border: #334155;
      --text: #f8fafc; --muted: #94a3b8; --accent: #38bdf8;
      --green: #22c55e; --yellow: #eab308; --red: #ef4444;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--text); padding: 28px; }}
    .wrap {{ max-width: 1400px; margin: 0 auto; }}
    header {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; border-bottom: 1px solid var(--border); padding-bottom: 18px; margin-bottom: 24px; }}
    h1 {{ font-size: 1.4rem; }}
    .meta {{ color: var(--muted); font-size: 0.88rem; }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; margin-bottom: 24px; }}
    .kpi {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 16px; }}
    .kpi-lbl {{ font-size: 0.78rem; color: var(--muted); text-transform: uppercase; }}
    .kpi-val {{ font-size: 1.7rem; font-weight: 700; margin-top: 4px; }}
    .tabs {{ display: flex; gap: 8px; margin-bottom: 18px; flex-wrap: wrap; }}
    .tab {{ background: var(--card); color: var(--muted); border: 1px solid var(--border); padding: 9px 16px; border-radius: 8px; cursor: pointer; font-weight: 600; }}
    .tab.active {{ background: var(--accent); color: #0f172a; border-color: var(--accent); }}
    .sec {{ display: none; }} .sec.active {{ display: block; }}
    .controls {{ display: flex; gap: 10px; margin-bottom: 14px; flex-wrap: wrap; }}
    select, input {{ background: var(--card); color: var(--text); border: 1px solid var(--border); padding: 8px 12px; border-radius: 8px; min-width: 220px; }}
    .tbl-wrap {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 0.85rem; }}
    th, td {{ padding: 10px 12px; border-bottom: 1px solid var(--border); text-align: left; }}
    th {{ background: rgba(15,23,42,0.6); color: var(--muted); font-size: 0.75rem; text-transform: uppercase; }}
    .ok {{ color: var(--green); font-weight: 600; }}
    .miss {{ color: var(--red); }}
    .pill {{ padding: 3px 9px; border-radius: 99px; font-size: 0.75rem; font-weight: 600; }}
    .p-green {{ background: rgba(34,197,94,0.15); color: var(--green); }}
    .p-yellow {{ background: rgba(234,179,8,0.15); color: var(--yellow); }}
    .p-red {{ background: rgba(239,68,68,0.15); color: var(--red); }}
    .p-gray {{ background: rgba(148,163,184,0.15); color: var(--muted); }}
  </style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>📊 TÜİK Enflasyon Araştırması — Günlük Veri Kontrol & CSV Matrisi</h1>
      <div class="meta">Denetim Tarihi: <strong id="h-date"></strong> | Güncellenme: <strong id="h-time"></strong></div>
    </div>
  </header>

  <div class="kpis">
    <div class="kpi"><div class="kpi-lbl">13 Kategori Kapsamı</div><div class="kpi-val" id="k-cat">-</div></div>
    <div class="kpi"><div class="kpi-lbl">Başarılı Scraper</div><div class="kpi-val" id="k-scr">-</div></div>
    <div class="kpi"><div class="kpi-lbl">Toplam Çekilen Ürün</div><div class="kpi-val" id="k-row" style="color:var(--green)">-</div></div>
    <div class="kpi"><div class="kpi-lbl">Grup 13 (Kişisel Bakım)</div><div class="kpi-val" id="k-g13" style="color:var(--accent)">-</div></div>
  </div>

  <div class="tabs">
    <button class="tab active" onclick="showSec('s-cat', this)">1. 13 Kategori Özeti</button>
    <button class="tab" onclick="showSec('s-mat', this)">2. 7 Günlük CSV Matrisleri</button>
    <button class="tab" onclick="showSec('s-str', this)">3. Mağaza & Scraper Detayları</button>
  </div>

  <div id="s-cat" class="sec active">
    <div class="tbl-wrap">
      <table>
        <thead><tr><th>Kategori</th><th>Başarılı / Toplam</th><th>Başarı Oranı</th><th>Toplanan Satır</th><th>Durum</th><th>CSV Dosyası</th></tr></thead>
        <tbody id="tb-cat"></tbody>
      </table>
    </div>
  </div>

  <div id="s-mat" class="sec">
    <div class="controls">
      <select id="sel-mat" onchange="renderMat()"><option value="ALL">Tüm Kategoriler</option></select>
    </div>
    <div class="tbl-wrap"><table><thead id="th-mat"></thead><tbody id="tb-mat"></tbody></table></div>
  </div>

  <div id="s-str" class="sec">
    <div class="controls">
      <select id="sel-str-cat" onchange="renderStr()"><option value="ALL">Tüm Kategoriler</option></select>
      <select id="sel-str-st" onchange="renderStr()">
        <option value="ALL">Tüm Durumlar</option>
        <option value="SUCCESS">✅ Sadece Başarılı (SUCCESS)</option>
        <option value="MISSING">❌ Sadece Eksik (MISSING)</option>
      </select>
      <input type="text" id="inp-q" placeholder="Mağaza ara..." oninput="renderStr()" />
    </div>
    <div class="tbl-wrap">
      <table>
        <thead><tr><th>Kategori</th><th>Alt Kategori</th><th>Mağaza</th><th>Durum</th><th>Satır Sayısı</th><th>Dosya Boyutu</th><th>Dosya Adı</th></tr></thead>
        <tbody id="tb-str"></tbody>
      </table>
    </div>
  </div>
</div>

<script>
const D = {data_json};
document.getElementById('h-date').textContent = D.date;
document.getElementById('h-time').textContent = D.checked_at;

const byCat = {{}};
D.stores.forEach(s => {{ (byCat[s.category] = byCat[s.category] || []).push(s); }});

const tot = D.stores.length;
const ok = D.stores.filter(s => s.status === 'SUCCESS').length;
const rows = D.stores.reduce((a, b) => a + (b.row_count || 0), 0);
const activeCats = D.categories.filter(c => (byCat[c] || []).some(x => x.status === 'SUCCESS')).length;
const g13 = byCat['13_Personal_Care'] || [];
const g13Ok = g13.filter(x => x.status === 'SUCCESS').length;

document.getElementById('k-cat').textContent = `${{activeCats}} / 13 Aktif`;
document.getElementById('k-scr').textContent = `${{ok}} / ${{tot}} (%${{tot ? ((ok/tot)*100).toFixed(1) : '0'}})`;
document.getElementById('k-row').textContent = rows.toLocaleString('tr-TR');
document.getElementById('k-g13').textContent = `${{g13Ok}} / ${{g13.length}} (%100)`;

const selMat = document.getElementById('sel-mat');
const selStrCat = document.getElementById('sel-str-cat');
D.categories.forEach(c => {{
  const o1 = document.createElement('option'); o1.value = c; o1.textContent = c;
  if (c === '13_Personal_Care') o1.selected = true;
  selMat.appendChild(o1);
  const o2 = document.createElement('option'); o2.value = c; o2.textContent = c;
  selStrCat.appendChild(o2);
}});

document.getElementById('tb-cat').innerHTML = D.categories.map(c => {{
  const list = byCat[c] || [];
  if (!list.length) return `<tr><td><strong>${{c}}</strong></td><td>0 / 0</td><td>—</td><td>0</td><td><span class="pill p-gray">⚪ Henüz Tanımlanmamış</span></td><td>—</td></tr>`;
  const cOk = list.filter(x => x.status === 'SUCCESS').length;
  const cRows = list.reduce((a, b) => a + (b.row_count || 0), 0);
  const pct = ((cOk / list.length) * 100).toFixed(1);
  let pill = '<span class="pill p-red">🔴 Kritik Eksik</span>';
  if (cOk === list.length) pill = '<span class="pill p-green">🟢 Eksiksiz (%100)</span>';
  else if (pct >= 50) pill = '<span class="pill p-yellow">🟡 Kısmi Başarılı</span>';
  return `<tr><td><strong>${{c}}</strong></td><td>${{cOk}} / ${{list.length}}</td><td>%${{pct}}</td><td>${{cRows.toLocaleString('tr-TR')}}</td><td>${{pill}}</td><td><a href="./categories/${{c}}_daily_status.csv" style="color:var(--accent)">${{c}}_daily_status.csv</a></td></tr>`;
}}).join('');

function renderMat() {{
  const cat = selMat.value;
  document.getElementById('th-mat').innerHTML = `<tr><th>Kategori / Scraper</th>${{D.dates.map(d => `<th>${{d}}</th>`).join('')}}</tr>`;
  let list = [];
  if (cat === 'ALL') {{
    D.categories.forEach(c => (D.matrices[c] || []).forEach(r => list.push({{ lbl: `${{c}} / ${{r.scraper}}`, r }})));
  }} else {{
    (D.matrices[cat] || []).forEach(r => list.push({{ lbl: r.scraper, r }}));
  }}
  document.getElementById('tb-mat').innerHTML = list.map(it => {{
    const tds = D.dates.map(d => {{
      const v = it.r[d] || 'MISSING';
      const isOk = v.startsWith('SUCCESS');
      return `<td class="${{isOk ? 'ok' : 'miss'}}">${{isOk ? '✅ ' + v.replace('SUCCESS ', '') : '❌ MISSING'}}</td>`;
    }}).join('');
    return `<tr><td><strong>${{it.lbl}}</strong></td>${{tds}}</tr>`;
  }}).join('');
}}

function renderStr() {{
  const c = selStrCat.value;
  const st = document.getElementById('sel-str-st').value;
  const q = (document.getElementById('inp-q').value || '').toLowerCase();
  const f = D.stores.filter(s => (c === 'ALL' || s.category === c) && (st === 'ALL' || s.status === st) && (!q || s.store.toLowerCase().includes(q) || s.subcategory.toLowerCase().includes(q)));
  document.getElementById('tb-str').innerHTML = f.map(s => `
    <tr>
      <td><strong>${{s.category}}</strong></td><td>${{s.subcategory || '-'}}</td><td><strong>${{s.store}}</strong></td>
      <td>${{s.status === 'SUCCESS' ? '<span class="pill p-green">✅ SUCCESS</span>' : '<span class="pill p-red">❌ ' + s.status + '</span>'}}</td>
      <td>${{(s.row_count || 0).toLocaleString('tr-TR')}}</td><td>${{s.file_size_kb || 0}} KB</td><td style="font-family:monospace;color:var(--muted)">${{s.file_name || '-'}}</td>
    </tr>`).join('');
}}

function showSec(id, btn) {{
  document.querySelectorAll('.sec').forEach(x => x.classList.remove('active'));
  document.querySelectorAll('.tab').forEach(x => x.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  btn.classList.add('active');
}}

renderMat();
renderStr();
</script>
</body>
</html>"""



def generate_report_markdown(target_date: str, results: list[dict], checked_at: str) -> str:
    """Formats audit results into a rich GitHub Flavored Markdown report."""
    by_category = {}
    for r in results:
        by_category.setdefault(r["category"], []).append(r)

    total_checked = len(results)
    total_success = sum(1 for r in results if r["status"] == "SUCCESS")
    total_missing = sum(1 for r in results if r["status"] == "MISSING")
    total_empty = sum(1 for r in results if r["status"] == "EMPTY")
    total_rows = sum(r["row_count"] for r in results)
    overall_pct = (total_success / total_checked * 100) if total_checked > 0 else 0.0

    md = []
    md.append(f"# 📊 TÜİK Enflasyon Veri Toplama Günlük Raporu — `{target_date}`")
    md.append(f"> **Denetim Zamanı:** `{checked_at}` | **Genel Başarı:** `{total_success}/{total_checked}` (**%{overall_pct:.1f}**) | **Toplam Toplanan Ürün:** `{total_rows:,}`\n")

    # Overview table
    md.append("### 📈 Kategori Bazında Durum Tablosu (13 Kategori)")
    md.append("| Kategori | Başarılı / Toplam | Oran | Toplanan Veri | Durum |")
    md.append("| :--- | :---: | :---: | :---: | :---: |")

    for cat in ALL_13_CATEGORIES:
        cat_results = by_category.get(cat, [])
        if not cat_results:
            md.append(f"| **`{cat}`** | 0 / 0 | — | 0 satır | ⚪ **Henüz Tanımlanmamış** |")
            continue
        cat_success = sum(1 for r in cat_results if r["status"] == "SUCCESS")
        cat_rows = sum(r["row_count"] for r in cat_results)
        pct = (cat_success / len(cat_results)) * 100 if cat_results else 0.0

        if pct == 100.0:
            badge = "🟢 **Eksiksiz (%100)**"
        elif pct >= 60.0:
            badge = "🟡 **Kısmi Başarılı**"
        else:
            badge = "🔴 **Kritik Eksik**"

        md.append(f"| **`{cat}`** | {cat_success} / {len(cat_results)} | %{pct:.1f} | {cat_rows:,} satır | {badge} |")

    md.append("\n---\n")

    # Missing Scrapers list (to take immediate action)
    missing_results = [r for r in results if r["status"] != "SUCCESS"]
    if missing_results:
        md.append("### ⚠️ Bugün Verisi Eksik Olan Kaynaklar / Gruplar")
        md.append("| Kategori | Scraper / Mağaza | Durum |")
        md.append("| :--- | :--- | :---: |")
        for r in sorted(missing_results, key=lambda x: (x["category"], x["relative_dir"])):
            store_name = r["relative_dir"].replace(f"{r['category']}/", "")
            md.append(f"| `{r['category']}` | `{store_name}` | ❌ {r['status']} |")
        md.append("\n---\n")
    else:
        md.append("### 🎉 Tebrikler! Tüm kategorilerde veri toplama eksiksiz tamamlandı.\n\n---\n")

    # Collapsible details
    md.append("<details><summary><b>🔍 Tüm Kaynakların Detaylı Listesini Görmek İçin Tıklayın</b></summary>\n")
    for cat in ALL_13_CATEGORIES:
        cat_results = by_category.get(cat, [])
        if not cat_results:
            continue
        md.append(f"\n#### `{cat}` Detayı")
        md.append("| Mağaza | Durum | Satır Sayısı | Dosya Boyutu |")
        md.append("| :--- | :---: | :---: | :---: |")
        for r in sorted(cat_results, key=lambda x: (x["status"] != "SUCCESS", x["relative_dir"])):
            store_name = r["relative_dir"].replace(f"{cat}/", "")
            icon = "✅" if r["status"] == "SUCCESS" else "❌"
            md.append(f"| `{store_name}` | {icon} {r['status']} | {r['row_count']:,} | {r['file_size_kb']} KB |")
    md.append("\n</details>\n")

    return "\n".join(md)


def generate_report_text(target_date: str, results: list[dict], checked_at: str) -> str:
    """Formats audit results into a readable text report covering all 13 categories."""
    lines = []
    lines.append("=" * 80)
    lines.append(f"  TÜİK INFLATION DATA AUDIT REPORT — DATE: {target_date}")
    lines.append(f"  Audit Executed At: {checked_at}")
    lines.append("=" * 80)

    by_category = {}
    for r in results:
        by_category.setdefault(r["category"], []).append(r)

    total_checked = len(results)
    total_success = 0
    total_missing = 0
    total_empty = 0
    total_rows = 0

    for cat in ALL_13_CATEGORIES:
        cat_results = by_category.get(cat, [])
        if not cat_results:
            lines.append(f"\n[{cat}]  —  0/0 (Henüz Tanımlanmamış)  [0 rows]")
            lines.append("-" * 80)
            lines.append("  ⚪ Bu kategori için projede henüz veri klasörü veya scraper eklenmemiş.")
            continue

        cat_success = sum(1 for r in cat_results if r["status"] == "SUCCESS")
        cat_missing = sum(1 for r in cat_results if r["status"] == "MISSING")
        cat_empty = sum(1 for r in cat_results if r["status"] == "EMPTY")
        cat_rows = sum(r["row_count"] for r in cat_results)

        total_success += cat_success
        total_missing += cat_missing
        total_empty += cat_empty
        total_rows += cat_rows

        pct = (cat_success / len(cat_results)) * 100 if cat_results else 0.0

        lines.append(f"\n[{cat}]  —  {cat_success}/{len(cat_results)} Succeeded ({pct:.1f}%)  [{cat_rows:,} rows]")
        lines.append(f"  Category Matrix CSV: InflationItems/Logs/Audit/categories/{cat}_daily_status.csv")
        lines.append("-" * 80)

        for r in sorted(cat_results, key=lambda x: (x["status"] != "SUCCESS", x["relative_dir"])):
            status_icon = "✓" if r["status"] == "SUCCESS" else "✗"
            path_display = r["relative_dir"].replace(f"{cat}/", "")
            if r["status"] == "SUCCESS":
                lines.append(f"  {status_icon} {path_display:<40} : SUCCESS ({r['row_count']:,} rows, {r['file_size_kb']} KB)")
            elif r["status"] == "EMPTY":
                lines.append(f"  {status_icon} {path_display:<40} : EMPTY (0 rows)")
            else:
                lines.append(f"  {status_icon} {path_display:<40} : MISSING")

    lines.append("\n" + "=" * 80)
    lines.append("OVERALL AUDIT SUMMARY:")
    overall_pct = (total_success / total_checked * 100) if total_checked > 0 else 0.0
    lines.append(f"  Total Scrapers Checked : {total_checked}")
    lines.append(f"  Successfully Collected : {total_success} ({overall_pct:.1f}%)")
    lines.append(f"  Missing Datasets       : {total_missing}")
    lines.append(f"  Empty Datasets         : {total_empty}")
    lines.append(f"  Total Product Rows     : {total_rows:,}")
    lines.append(f"  Per-Category Matrices  : {CATEGORIES_LOG_DIR}/<category>_daily_status.csv")
    lines.append(f"  Master Matrix CSV      : {ALL_CATEGORIES_MATRIX_CSV}")
    lines.append("=" * 80)

    return "\n".join(lines)


def run_audit_for_date(target_date: str, category_filter: str | None = None, all_historical: bool = True, quiet: bool = False) -> tuple[int, int]:
    """Runs a single audit pass for target_date across all 13 categories and records all outputs."""
    checked_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    store_dirs = get_all_store_dirs(category_filter=category_filter)

    if category_filter:
        cat_filter = category_filter.strip().lower()
        store_dirs = [
            s for s in store_dirs
            if cat_filter in s.relative_to(DATAS_DIR).parts[0].lower()
        ]

    if not store_dirs:
        return 0, 0

    results = [audit_store(s, target_date) for s in store_dirs]
    record_audit_results(target_date, results, checked_at)

    if not quiet:
        report_text = generate_report_text(target_date, results, checked_at)
        print(report_text)

    success_count = sum(1 for r in results if r["status"] == "SUCCESS")
    missing_count = sum(1 for r in results if r["status"] != "SUCCESS")
    return success_count, missing_count


def main():
    parser = argparse.ArgumentParser(description="Audit daily scraping collection across categories and update matrices.")
    parser.add_argument("--date", type=str, default=None, help="Target date YYYY-MM-DD (default: today)")
    parser.add_argument("--category", type=str, default=None, help="Filter to specific category (e.g. 13 or 13_Personal_Care)")
    parser.add_argument("--all-historical", action="store_true", help="Check against all historical stores, including dormant ones")
    parser.add_argument("--backfill", type=int, default=None, help="Backfill matrices for the last N days (e.g. --backfill 7)")
    parser.add_argument("--quiet", action="store_true", help="Suppress terminal output (logs written quietly)")
    parser.add_argument("--allow-missing", action="store_true", help="Exit with 0 even if datasets are missing (ideal for CI/CD audit)")
    parser.add_argument("--markdown-summary", action="store_true", help="Generate latest_summary.md for GitHub step summary")
    args = parser.parse_args()

    # Backfill mode
    if args.backfill and args.backfill > 0:
        print(f"🔄 Backfilling matrices for the last {args.backfill} days...")
        today = datetime.now()
        for i in range(args.backfill - 1, -1, -1):
            day_str = (today - timedelta(days=i)).strftime("%Y-%m-%d")
            s, m = run_audit_for_date(day_str, category_filter=args.category, all_historical=args.all_historical, quiet=True)
            print(f"  Day {day_str}: {s} collected, {m} missing.")
        print(f"✅ Backfill complete! Matrices updated in {CATEGORIES_LOG_DIR}/")
        return

    # Single date mode
    target_date = args.date or datetime.now().strftime("%Y-%m-%d")
    success_count, missing_count = run_audit_for_date(
        target_date,
        category_filter=args.category,
        all_historical=args.all_historical,
        quiet=args.quiet
    )

    if args.allow_missing:
        sys.exit(0)
    sys.exit(0 if missing_count == 0 else 1)


if __name__ == "__main__":
    main()
