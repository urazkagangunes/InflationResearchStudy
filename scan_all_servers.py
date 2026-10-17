#!/usr/bin/env python3
"""
scan_all_servers.py — Class Server Pool Health & Scraping Scanner

Scans all 35 servers (25 Keyubu, 10 Kayizer) in the course pool using
the centralized student credentials (onurkaandemirtas / rec7port!).

Checks:
  - SSH Reachability & Latency
  - Hostname, Uptime & System Load
  - Active Users & Home Directories (to see which students/groups are on each server)
  - Active Scraper / Python Processes (ps aux)
  - User Crontab Schedules
  - Recent CSV Files Generated Today

Outputs:
  - Clean formatted Terminal summary
  - JSON dump: InflationItems/Logs/Audit/servers/servers_audit_YYYY-MM-DD.json
  - Markdown report: InflationItems/Logs/Audit/servers/servers_audit_report.md
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import socket
import sys
import time
from datetime import datetime
from pathlib import Path

try:
    import paramiko
except ImportError:
    paramiko = None


BASE_DIR = Path(__file__).resolve().parent
AUDIT_SERVERS_DIR = BASE_DIR / "InflationItems" / "Logs" / "Audit" / "servers"

SERVERS_POOL = [
    # Keyubu (25 servers)
    {"ip": "87.248.157.107", "provider": "Keyubu", "note": "Enroll Server"},
    {"ip": "87.248.157.112", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.114", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.115", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.119", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.123", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.129", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.137", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.138", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.146", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.147", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.152", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.157", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.168", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.172", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.200", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.202", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.80",  "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.88",  "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.93",  "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.97",  "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.98",  "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.206", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.207", "provider": "Keyubu", "note": "Linux"},
    {"ip": "87.248.157.68",  "provider": "Keyubu", "note": "Linux"},

    # Kayizer (10 servers)
    {"ip": "85.235.74.205",  "provider": "Kayizer", "note": "Linux"},
    {"ip": "185.254.28.163", "provider": "Kayizer", "note": "Group 13 Host"},
    {"ip": "185.254.28.166", "provider": "Kayizer", "note": "Linux"},
    {"ip": "185.254.28.119", "provider": "Kayizer", "note": "Linux"},
    {"ip": "185.254.28.190", "provider": "Kayizer", "note": "Windows Server"},
    {"ip": "185.254.28.193", "provider": "Kayizer", "note": "Linux"},
    {"ip": "185.254.28.195", "provider": "Kayizer", "note": "Linux"},
    {"ip": "185.254.28.201", "provider": "Kayizer", "note": "Linux"},
    {"ip": "185.254.28.210", "provider": "Kayizer", "note": "Linux"},
    {"ip": "185.254.28.211", "provider": "Kayizer", "note": "Linux"},
]

PROBE_SCRIPT = r"""
echo "===HOSTNAME==="; hostname 2>/dev/null
echo "===UPTIME==="; uptime 2>/dev/null
echo "===HOMES==="; ls -1 /home 2>/dev/null | tr '\n' ','
echo "===LOGGED_IN==="; who 2>/dev/null | awk '{print $1}' | sort -u | tr '\n' ','
echo "===SCRAPER_PROCESSES==="; ps aux | grep -iE 'python|scraper|playwright|chrome|firefox|camoufox' | grep -vE 'grep|scan_all_servers' | head -n 10
echo "===CRONTAB==="; crontab -l 2>/dev/null | grep -v '^#' | grep -v '^$' | head -n 5
echo "===RECENT_CSVS==="; find /srv/previous-work /home -maxdepth 6 -name "*.csv" -mtime -1 2>/dev/null | head -n 6
"""


def check_port_open(ip: str, port: int = 22, timeout: float = 3.0) -> bool:
    try:
        with socket.create_connection((ip, port), timeout=timeout):
            return True
    except Exception:
        return False


def probe_server(srv: dict, username: str, password: str, timeout: float = 5.0) -> dict:
    ip = srv["ip"]
    provider = srv["provider"]
    note = srv["note"]

    res = {
        "ip": ip,
        "provider": provider,
        "note": note,
        "ssh_open": False,
        "auth_ok": False,
        "hostname": "",
        "uptime": "",
        "users_home": [],
        "logged_in": [],
        "scraper_processes": [],
        "crontab_entries": [],
        "recent_csvs": [],
        "error": None,
    }

    if "windows" in note.lower():
        res["error"] = "Windows Host (skipped SSH)"
        return res

    if not check_port_open(ip, 22, timeout=timeout):
        res["error"] = "Port 22 closed / host unreachable"
        return res

    res["ssh_open"] = True

    if paramiko is None:
        res["error"] = "paramiko library not installed"
        return res

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        client.connect(
            hostname=ip,
            port=22,
            username=username,
            password=password,
            timeout=timeout,
            banner_timeout=timeout,
            auth_timeout=timeout,
            look_for_keys=False,
            allow_agent=False,
        )
        res["auth_ok"] = True

        stdin, stdout, stderr = client.exec_command(PROBE_SCRIPT, timeout=timeout + 3)
        raw_out = stdout.read().decode("utf-8", errors="ignore")

        # Parse sections
        sections = raw_out.split("===")
        for i in range(1, len(sections), 2):
            sec_name = sections[i].strip()
            sec_content = sections[i + 1].strip() if i + 1 < len(sections) else ""

            if sec_name == "HOSTNAME":
                res["hostname"] = sec_content.splitlines()[0] if sec_content else ""
            elif sec_name == "UPTIME":
                res["uptime"] = sec_content.splitlines()[0] if sec_content else ""
            elif sec_name == "HOMES":
                res["users_home"] = [u.strip() for u in sec_content.split(",") if u.strip()]
            elif sec_name == "LOGGED_IN":
                res["logged_in"] = [u.strip() for u in sec_content.split(",") if u.strip()]
            elif sec_name == "SCRAPER_PROCESSES":
                res["scraper_processes"] = [line.strip() for line in sec_content.splitlines() if line.strip()]
            elif sec_name == "CRONTAB":
                res["crontab_entries"] = [line.strip() for line in sec_content.splitlines() if line.strip()]
            elif sec_name == "RECENT_CSVS":
                res["recent_csvs"] = [line.strip() for line in sec_content.splitlines() if line.strip()]

    except Exception as e:
        res["error"] = str(e)
    finally:
        try:
            client.close()
        except Exception:
            pass

    return res


def generate_markdown_report(results: list[dict], scan_time: str) -> str:
    md = []
    total = len(results)
    online = sum(1 for r in results if r["ssh_open"])
    auth_ok = sum(1 for r in results if r["auth_ok"])
    with_scrapers = sum(1 for r in results if len(r["scraper_processes"]) > 0)
    with_csvs = sum(1 for r in results if len(r["recent_csvs"]) > 0)

    md.append(f"# 🖥️ Sınıf Sunucu Havuzu Sağlık & Tarama Raporu")
    md.append(f"> **Tarama Zamanı:** `{scan_time}` | **Toplam Sunucu:** `{total}` | **SSH Açık:** `{online}` | **Giriş Başarılı:** `{auth_ok}`\n")

    md.append("### 📊 Genel Özet")
    md.append(f"- **Aktif Scraper Çalışan Sunucular:** `{with_scrapers}` sunucu")
    md.append(f"- **Bugün Yerel CSV Verisi Üreten Sunucular:** `{with_csvs}` sunucu\n")

    md.append("### 📋 Sunucu Detay Tablosu")
    md.append("| IP | Sağlayıcı | Durum | Hostname | Kayıtlı Öğrenciler (/home) | Aktif Scraper | Cron |")
    md.append("| :--- | :---: | :---: | :--- | :--- | :---: | :---: |")

    for r in results:
        status_badge = "🟢 Giriş OK" if r["auth_ok"] else ("🟡 Port Açık" if r["ssh_open"] else "🔴 Erişilemez")
        if "windows" in r["note"].lower():
            status_badge = "🪟 Windows"

        students = ", ".join(r["users_home"][:4]) if r["users_home"] else "-"
        if len(r["users_home"]) > 4:
            students += f" (+{len(r['users_home'])-4})"

        scrapers_count = len(r["scraper_processes"])
        scraper_badge = f"🔥 {scrapers_count} süreç" if scrapers_count > 0 else "💤 Yok"
        cron_badge = f"⏰ {len(r['crontab_entries'])}" if r["crontab_entries"] else "—"

        md.append(f"| `{r['ip']}` | {r['provider']} | {status_badge} | `{r['hostname'] or '-'}` | {students} | {scraper_badge} | {cron_badge} |")

    # Collapsible details for active scrapers
    active_servers = [r for r in results if r["scraper_processes"] or r["crontab_entries"] or r["recent_csvs"]]
    if active_servers:
        md.append("\n---\n")
        md.append("### 🔍 Aktif Çalışma / Scraper / Cron Tespit Edilen Sunucular\n")
        for r in active_servers:
            md.append(f"#### 🌐 `{r['ip']}` ({r['provider']} - `{r['hostname']}`)")
            if r["scraper_processes"]:
                md.append("**Çalışan Scraper Süreçleri:**")
                md.append("```bash")
                for p in r["scraper_processes"][:5]:
                    md.append(p)
                md.append("```")
            if r["crontab_entries"]:
                md.append("**Cron Görevleri:**")
                md.append("```bash")
                for c in r["crontab_entries"]:
                    md.append(c)
                md.append("```")
            if r["recent_csvs"]:
                md.append("**Bugün Oluşan Yerel CSV Dosyaları:**")
                md.append("```text")
                for f in r["recent_csvs"]:
                    md.append(f)
                md.append("```")
            md.append("\n")

    return "\n".join(md)


def main():
    import os
    parser = argparse.ArgumentParser(description="Scan all class servers for health, users, and scraper activity.")
    parser.add_argument("--username", default=os.environ.get("CLASS_SSH_USER", "onurkaandemirtas"), help="SSH username")
    parser.add_argument("--password", default=os.environ.get("CLASS_SSH_PASSWORD", ""), help="SSH password (or set CLASS_SSH_PASSWORD env var)")
    parser.add_argument("--workers", type=int, default=12, help="Parallel worker threads")
    parser.add_argument("--timeout", type=float, default=4.0, help="Socket & SSH timeout in seconds")
    args = parser.parse_args()

    AUDIT_SERVERS_DIR.mkdir(parents=True, exist_ok=True)
    scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    date_str = datetime.now().strftime("%Y-%m-%d")

    print(f"🚀 Scanning {len(SERVERS_POOL)} servers in pool with {args.workers} workers...")
    start_t = time.time()

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            executor.submit(probe_server, srv, args.username, args.password, args.timeout): srv
            for srv in SERVERS_POOL
        }
        for future in concurrent.futures.as_completed(futures):
            res = future.result()
            results.append(res)
            status = "OK" if res["auth_ok"] else ("OPEN" if res["ssh_open"] else "FAIL")
            print(f"  [{status:<4}] {res['ip']:<16} ({res['provider']:<7}) - {res['hostname'] or res['error'] or ''}")

    # Sort results in initial list order
    ip_order = {s["ip"]: i for i, s in enumerate(SERVERS_POOL)}
    results.sort(key=lambda r: ip_order.get(r["ip"], 999))

    elapsed = time.time() - start_t
    print(f"\n✅ Scan completed in {elapsed:.2f} seconds!")

    # Save JSON
    json_path = AUDIT_SERVERS_DIR / f"servers_audit_{date_str}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump({"scan_time": scan_time, "elapsed_seconds": elapsed, "servers": results}, f, indent=2, ensure_ascii=False)

    # Save Markdown Report
    md_content = generate_markdown_report(results, scan_time)
    md_path = AUDIT_SERVERS_DIR / "servers_audit_report.md"
    latest_md_path = AUDIT_SERVERS_DIR / f"servers_audit_{date_str}.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    with open(latest_md_path, "w", encoding="utf-8") as f:
        f.write(md_content)

    print(f"📁 Reports saved:")
    print(f"   Markdown : {md_path}")
    print(f"   JSON     : {json_path}")


if __name__ == "__main__":
    main()
