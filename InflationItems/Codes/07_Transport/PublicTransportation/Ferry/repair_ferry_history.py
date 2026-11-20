"""Preview/review/apply classification repairs without changing recorded prices."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from datetime import datetime
from decimal import Decimal
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ferry_core import FIELDS, CLASSIFICATION_URL, classify, parse_fares, service_label

ISO_NAME = re.compile(r"ido_fares_(\d{4}-\d{2}-\d{2})\.csv")


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def load_rows(content: bytes) -> list[dict]:
    reader = csv.DictReader(io.StringIO(content.decode("utf-8-sig"), newline=""))
    if reader.fieldnames != FIELDS:
        raise ValueError(f"Unexpected CSV columns: {reader.fieldnames}")
    rows = list(reader)
    if any(None in row or any(value is None for value in row.values()) for row in rows):
        raise ValueError("Malformed CSV record")
    return rows


def encode_rows(rows: list[dict], original: bytes) -> bytes:
    newline = "\r\n" if b"\r\n" in original else "\n"
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator=newline)
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8-sig" if original.startswith(b"\xef\xbb\xbf") else "utf-8")


def snapshot(path: Path | None, receipt_path: Path | None) -> dict | None:
    if path is None and receipt_path is None:
        return None
    if path is None or receipt_path is None:
        raise ValueError("Snapshot HTML and its observation receipt are both required")
    raw = path.read_bytes()
    html = path.read_text(encoding="utf-8")
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    expected = receipt.get("response_sha256", receipt.get("html_sha256"))
    if expected not in {digest(raw), digest(html.encode("utf-8"))}:
        raise ValueError("Snapshot does not match receipt hash")
    if receipt.get("http_status") != 200 or receipt.get("url") != "https://www.ido.com.tr/tr/tarife/ucret-tarifesi":
        raise ValueError("Snapshot is not a successful official IDO observation")
    observed = datetime.fromisoformat(receipt.get("observed_at", receipt.get("observed_at_utc", "")))
    if observed.tzinfo is None:
        raise ValueError("Snapshot observation timestamp lacks timezone")
    return {"day": observed.astimezone(ZoneInfo("Europe/Istanbul")).date().isoformat(),
            "rows": parse_fares(html), "html_sha256": digest(raw), "receipt_sha256": digest(receipt_path.read_bytes())}


def repair_rows(rows: list[dict], day: str, source_snapshot: dict | None = None) -> tuple[list[dict], list[dict]]:
    enriched = None
    if source_snapshot and source_snapshot["day"] == day and len(rows) == len(source_snapshot["rows"]):
        candidates = source_snapshot["rows"]
        if all(row["product_name"] == observed["legacy_name"] and row["price"].strip()
               and Decimal(row["price"]) == Decimal(observed["price"])
               for row, observed in zip(rows, candidates)):
            enriched = candidates
    result, changes = [], []
    for number, before in enumerate(rows, 1):
        after = dict(before)
        if enriched:
            after["product_name"] = enriched[number - 1]["product_name"]
        code, reason = classify(service_label(after["product_name"]), after["price"])
        after["sub_category_number"] = code
        if after != before:
            changes.append({"row_number": number, "before": before, "after": after,
                            "reason": reason, "route_provenance": "same_day_exact_ordered_name_price_match" if enriched else "original_name_unchanged"})
        result.append(after)
    if [row["price"] for row in result] != [row["price"] for row in rows]:
        raise AssertionError("Recorded price strings changed")
    return result, changes


def checked(root: Path, relative: str) -> Path:
    result = (root / relative).resolve()
    if not result.is_relative_to(root.resolve()):
        raise ValueError("Path escapes the reviewed directory")
    return result


def immutable_write(path: Path, content: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != content:
            raise FileExistsError(f"Existing review evidence differs: {path}")
    else:
        path.write_bytes(content)


def preview(data_root: Path, review_root: Path, source_snapshot: dict | None = None) -> dict:
    if review_root.resolve().is_relative_to(data_root.resolve()):
        raise ValueError("Review evidence must be outside the source data directory")
    files, skipped = [], []
    totals = Counter()
    for path in sorted(data_root.rglob("*.csv")):
        relative = path.relative_to(data_root).as_posix()
        match = ISO_NAME.fullmatch(path.name)
        if not match or any(part.casefold() == "archive" for part in path.relative_to(data_root).parts[:-1]):
            skipped.append(relative)
            continue
        datetime.strptime(match[1], "%Y-%m-%d")
        original = path.read_bytes()
        rows = load_rows(original)
        repaired, changes = repair_rows(rows, match[1], source_snapshot)
        proposed = encode_rows(repaired, original) if changes else original
        counts = Counter(classify(service_label(row["product_name"]), row["price"])[1] for row in repaired)
        totals.update(counts)
        totals["rows"] += len(rows)
        totals["changed_rows"] += len(changes)
        totals["code_changes"] += sum(c["before"]["sub_category_number"] != c["after"]["sub_category_number"] for c in changes)
        totals["name_changes"] += sum(c["before"]["product_name"] != c["after"]["product_name"] for c in changes)
        totals["positive_prices"] += sum(bool(row["price"].strip()) and Decimal(row["price"]) > 0 for row in rows)
        if changes:
            immutable_write(checked(review_root / "originals", relative), original)
            immutable_write(checked(review_root / "proposed", relative), proposed)
        files.append({"file": relative, "rows": len(rows), "before_sha256": digest(original), "after_sha256": digest(proposed),
                      "prices_sha256": digest(json.dumps([row["price"] for row in rows], ensure_ascii=False).encode("utf-8")),
                      "price_strings_preserved": True, "classification_counts": dict(counts), "changes": changes})
    report = {"status": "preview_only", "data_root": str(data_root.resolve()), "classification_reference": CLASSIFICATION_URL,
              "snapshot_provenance": {key: value for key, value in source_snapshot.items() if key != "rows"} if source_snapshot else None,
              "files_scanned": len(files), "files_changed": sum(bool(f["changes"]) for f in files),
              "totals": dict(totals), "skipped_legacy_or_archive_files": skipped, "files": files}
    review_root.mkdir(parents=True, exist_ok=True)
    (review_root / "preview.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


def compact_audit(report: dict) -> dict:
    result = {key: value for key, value in report.items() if key not in {"files", "data_root"}}
    result["files"] = []
    for entry in report["files"]:
        item = {key: value for key, value in entry.items() if key != "changes"}
        item["row_changes"] = []
        for change in entry["changes"]:
            row = {"row_number": change["row_number"], "before_code": change["before"]["sub_category_number"],
                   "after_code": change["after"]["sub_category_number"], "reason": change["reason"]}
            if change["before"]["product_name"] != change["after"]["product_name"]:
                row.update(before_name=change["before"]["product_name"], after_name=change["after"]["product_name"], route_provenance=change["route_provenance"])
            item["row_changes"].append(row)
        result["files"].append(item)
    return result


def apply_reviewed(data_root: Path, review_root: Path) -> dict:
    report = json.loads((review_root / "preview.json").read_text(encoding="utf-8"))
    if Path(report["data_root"]).resolve() != data_root.resolve():
        raise ValueError("Preview belongs to another data directory")
    planned = []
    for entry in report["files"]:
        if not entry["changes"]:
            continue
        path = checked(data_root, entry["file"])
        current = path.read_bytes()
        proposed = checked(review_root / "proposed", entry["file"]).read_bytes()
        backup = checked(review_root / "originals", entry["file"]).read_bytes()
        if digest(proposed) != entry["after_sha256"] or digest(backup) != entry["before_sha256"]:
            raise ValueError("Review proposal/backup hash mismatch")
        if [row["price"] for row in load_rows(proposed)] != [row["price"] for row in load_rows(backup)]:
            raise ValueError("Reviewed proposal changed prices")
        if digest(current) == entry["after_sha256"]:
            continue
        if digest(current) != entry["before_sha256"]:
            raise ValueError(f"Source changed since preview: {path}")
        planned.append((path, proposed))
    for path, content in planned:
        fd, temporary = tempfile.mkstemp(prefix=".ferry-repair-", suffix=".tmp", dir=path.parent)
        try:
            with os.fdopen(fd, "wb") as handle:
                handle.write(content)
            os.replace(temporary, path)
        finally:
            Path(temporary).unlink(missing_ok=True)
    report["status"] = "applied_verified"
    report["files_written_this_call"] = len(planned)
    for entry in report["files"]:
        if digest(checked(data_root, entry["file"]).read_bytes()) != entry["after_sha256"]:
            raise AssertionError("Post-apply verification failed")
    (review_root / "applied.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return report


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", required=True, type=Path)
    parser.add_argument("--review-root", required=True, type=Path)
    parser.add_argument("--snapshot-html", type=Path)
    parser.add_argument("--snapshot-receipt", type=Path)
    parser.add_argument("--audit-file", type=Path)
    parser.add_argument("--apply-reviewed", action="store_true")
    args = parser.parse_args(argv)
    report = apply_reviewed(args.data_root, args.review_root) if args.apply_reviewed else preview(
        args.data_root, args.review_root, snapshot(args.snapshot_html, args.snapshot_receipt))
    if args.audit_file:
        args.audit_file.write_text(json.dumps(compact_audit(report), ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({key: value for key, value in report.items() if key not in {"files", "skipped_legacy_or_archive_files"}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
