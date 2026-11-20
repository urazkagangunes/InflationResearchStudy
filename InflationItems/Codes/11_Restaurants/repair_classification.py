"""Preview/apply the bounded 20 November 2026 menu classification repair.

Only the four specifically reviewed product families are changed. This is
not a rerun of every historical row through today's general classifier.
Unchanged CSVs retain their original bytes. Changed rows retain name,
price, category and order; excluded observations remain in the JSON receipt.
The receipt and byte-for-byte backups are written before the first change.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
import hashlib
import io
import json
import os
from pathlib import Path
import re
import tempfile

from scraper_common.output import FIELDNAMES
from scraper_common.text import fold


_DATED = re.compile(r"_(\d{4}-\d{2}-\d{2})\.csv$")
_SUFFIX = r"(?:\s*\([^)]*\))*"
_ICE_CREAM = re.compile(r"algida\s+(?:magnum\s+sandwich|max\s+classics\s+kakao)" + _SUFFIX)
_UNCOOKED = re.compile(r"manti\s*\(pisirilmemis\)" + _SUFFIX)
_TEST_DONATION = re.compile(r"test\s*bagis\s*pizzasi" + _SUFFIX)


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def decision(product_name: str) -> tuple[str, str] | None:
    """Return (action, reason) only for a reviewed, unambiguous source name."""
    parts = product_name.split("|")
    # Active menu CSVs record brand | product | section | source. Do not
    # reinterpret an unrelated hotel/dormitory or older unknown row layout.
    if len(parts) != 4:
        return None
    brand, product, _, source = (part.strip() for part in parts)
    name = fold(product)
    if brand == "Domino's" and source == "dominos.com.tr":
        if _ICE_CREAM.fullmatch(name):
            return "recode", "named_ice_cream_is_dessert"
        if _TEST_DONATION.fullmatch(name):
            return "exclude", "non_consumption_test_donation"
    if brand == "Aşkana Mantı" and source.startswith("yemeksepeti.com branch "):
        if _UNCOOKED.fullmatch(name):
            return "exclude", "raw_food_not_served_hot_meal"
    return None


def repair_csv_bytes(raw: bytes) -> tuple[bytes, list[dict]]:
    """Pure, idempotent repair; return original bytes if no change is needed."""
    text = raw.decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text, newline=""), strict=True)
    if tuple(reader.fieldnames or ()) != FIELDNAMES:
        raise ValueError("CSV must use the exact four category-11 result columns")
    rows = list(reader)
    events, kept = [], []
    for number, row in enumerate(rows, 2):
        if set(row) != set(FIELDNAMES) or any(value is None for value in row.values()):
            raise ValueError(f"CSV record {number}: malformed columns")
        if row["category_number"] != "11" or not row["product_name"].strip():
            raise ValueError(f"CSV record {number}: wrong category or empty name")
        try:
            price = Decimal(row["price"])
            if not price.is_finite() or price <= 0:
                raise ValueError(f"CSV record {number}: nonpositive/nonfinite price")
        except InvalidOperation as error:
            raise ValueError(f"CSV record {number}: invalid price") from error
        action = decision(row["product_name"])
        if action is None or (action[0] == "recode" and row["sub_category_number"] == "1111144"):
            kept.append(row)
            continue
        corrected = dict(row, sub_category_number="1111144") if action[0] == "recode" else None
        events.append({"csv_record_number": number, "action": action[0], "reason": action[1],
                       "original_row": dict(row), "replacement_row": corrected})
        if corrected is not None:
            kept.append(corrected)
    if not events:
        return raw, []
    buffer = io.StringIO(newline="")
    line_end = "\r\n" if "\r\n" in text else "\n"
    writer = csv.DictWriter(buffer, FIELDNAMES, lineterminator=line_end)
    writer.writeheader()
    writer.writerows(kept)
    encoded = buffer.getvalue().encode("utf-8")
    return (b"\xef\xbb\xbf" + encoded if raw.startswith(b"\xef\xbb\xbf") else encoded), events


def atomic_write(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile("wb", dir=path.parent, prefix=".repair-", delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
        temporary = None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True,
                        help="New JSON path; existing audit receipts are never overwritten")
    parser.add_argument("--backup-root", type=Path, help="Required for --apply; preserves complete original CSVs")
    parser.add_argument("--apply", action="store_true", help="Otherwise only write a dry-run receipt")
    args = parser.parse_args(argv)
    root = args.data_root.resolve(strict=True)
    if root.name != "11_Restaurants" or not root.is_dir():
        parser.error("--data-root must be the category's 11_Restaurants directory")
    if args.receipt.exists():
        parser.error("receipt already exists; use a new path to preserve the prior audit")
    if args.apply and args.backup_root is None:
        parser.error("--apply requires --backup-root")
    backup = args.backup_root.resolve() if args.backup_root else None
    if backup is not None and (backup == root or root in backup.parents):
        parser.error("backups must be outside the canonical data directory")
    plans, scanned = [], 0
    for path in sorted(root.rglob("*.csv")):
        relative = path.relative_to(root)
        if any(part.casefold() == "archive" for part in relative.parts):
            continue
        matched = _DATED.search(path.name)
        if not matched:
            continue
        date.fromisoformat(matched[1])
        resolved = path.resolve(strict=True)
        if root not in resolved.parents:
            raise ValueError(f"CSV escapes data root: {path}")
        before = path.read_bytes()
        after, events = repair_csv_bytes(before)
        scanned += 1
        if events:
            plans.append((path, before, after, {"source_file": relative.as_posix(),
                "observation_date": matched[1], "before_sha256": digest(before),
                "after_sha256": digest(after), "events": events}))
    counts = Counter(event["action"] for *_, entry in plans for event in entry["events"])
    receipt = {"repair_version": "2026-11-20-product-semantics-v1", "data_root": str(root),
               "mode": "apply" if args.apply else "dry_run", "status": "prepared",
               "policy": "Product-based project mapping retained, including the existing Simit Sarayi exception; no service-setting recoding.",
               "scanned_csv_files": scanned, "changed_csv_files": len(plans), "event_counts": dict(counts),
               "backup_root": str(backup) if backup else None,
               "files": [entry for *_, entry in plans], "applied_files": []}
    # A new receipt is mandatory, so an idempotent second pass cannot erase
    # the first pass's excluded observations.
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    with args.receipt.open("x", encoding="utf-8") as handle:
        json.dump(receipt, handle, ensure_ascii=False, indent=2)
        handle.flush()
        os.fsync(handle.fileno())
    if args.apply:
        try:
            # Validate every snapshot and preserve every backup before any
            # canonical file is replaced.
            for path, before, _, entry in plans:
                if path.read_bytes() != before:
                    raise RuntimeError(f"CSV changed since preview: {path}")
                saved = backup / entry["source_file"]
                saved.parent.mkdir(parents=True, exist_ok=True)
                with saved.open("xb") as handle:
                    handle.write(before)
                    handle.flush()
                    os.fsync(handle.fileno())
            for path, before, after, entry in plans:
                if path.read_bytes() != before:
                    raise RuntimeError(f"CSV changed before replacement: {path}")
                atomic_write(path, after)
                receipt["applied_files"].append(entry["source_file"])
            receipt["status"] = "applied"
        except Exception:
            receipt["status"] = "failed"
            atomic_write(args.receipt, json.dumps(receipt, ensure_ascii=False, indent=2).encode("utf-8"))
            raise
    else:
        receipt["status"] = "preview_only"
    atomic_write(args.receipt, json.dumps(receipt, ensure_ascii=False, indent=2).encode("utf-8"))
    print(json.dumps({key: receipt[key] for key in
        ("mode", "status", "scanned_csv_files", "changed_csv_files", "event_counts")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
