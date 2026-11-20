"""Collect IDO's published ferry tariffs with route and payment context."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ferry_core import CLASSIFICATION_URL, parse_fares, publish

URL = "https://www.ido.com.tr/tr/tarife/ucret-tarifesi"
TSI = ZoneInfo("Europe/Istanbul")


def now() -> datetime:
    return datetime.now(TSI)


def fetch_html() -> tuple[str, dict]:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            page = browser.new_page()
            response = page.goto(URL, wait_until="domcontentloaded", timeout=45000)
            if response is None or response.status >= 400:
                raise RuntimeError(f"Fare page HTTP status: {response.status if response else 'missing'}")
            page.wait_for_selector("table", timeout=30000)
            return page.content(), {"url": page.url, "http_status": response.status, "title": page.title()}
        finally:
            browser.close()


def collect(output_dir: Path, evidence_dir: Path) -> dict:
    started = now()
    evidence_dir.mkdir(parents=True, exist_ok=True)
    receipt = {"source": "Ferry", "source_url": URL, "observed_at": started.isoformat(),
               "observation_day": started.date().isoformat(), "classification_reference": CLASSIFICATION_URL,
               "measurement": "First published fare column per route/service table; not a booking quote"}
    try:
        html, response = fetch_html()
        evidence = html.encode("utf-8")
        (evidence_dir / "ido-response.html").write_bytes(evidence)
        receipt.update(response)
        receipt["response_sha256"] = hashlib.sha256(evidence).hexdigest()
        rows = parse_fares(html)
        if now().date() != started.date():
            raise RuntimeError("Istanbul date changed during collection; refusing dated CSV")
        output = output_dir / f"ido_fares_{started.date().isoformat()}.csv"
        publish(output, rows)
        reasons = dict(Counter(row["classification_reason"] for row in rows))
        unknown = [row for row in rows if row["sub_category_number"] == "0"]
        receipt.update(status="ok", rows=len(rows), output_csv=str(output),
                       output_sha256=hashlib.sha256(output.read_bytes()).hexdigest(),
                       classification_counts=reasons, unknown_subcategories=len(unknown), observations=rows,
                       warnings=[f"{len(unknown)} commercial/mixed or unreviewed observations retained with subcategory 0"] if unknown else [])
    except Exception as error:
        receipt.update(status="failed", rows=0, error=f"{type(error).__name__}: {error}")
    (evidence_dir / "ferry_status.json").write_text(json.dumps(receipt, ensure_ascii=False, indent=2), encoding="utf-8")
    return receipt


def main(argv=None) -> int:
    data_root = Path(os.environ.get("INFLATION_DATA_ROOT", str(Path(__file__).resolve().parents[4] / "Datas")))
    default_evidence = Path(os.environ.get("INFLATION_DIAGNOSTICS_ROOT", str(Path(tempfile.gettempdir()) / "inflation-ferry")))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=data_root / "07_Transport/PublicTransportation/Ferry")
    parser.add_argument("--evidence-dir", type=Path, default=default_evidence)
    args = parser.parse_args(argv)
    result = collect(args.output_dir, args.evidence_dir)
    print(json.dumps({key: value for key, value in result.items() if key != "observations"}, ensure_ascii=False))
    return 0 if result["status"] == "ok" else 1


if __name__ == "__main__":
    raise SystemExit(main())
