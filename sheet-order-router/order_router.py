from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path


REQUIRED_COLUMNS = {"order_id", "date", "location", "item", "quantity", "unit", "vendor", "needed_by"}
SUPPORTED_EXTENSIONS = {".csv", ".xlsx"}


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as fp:
        reader = csv.DictReader(fp)
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
        return list(reader)


def _read_xlsx(path: Path) -> list[dict[str, str]]:
    try:
        from openpyxl import load_workbook
    except ImportError as exc:
        raise RuntimeError("Reading .xlsx files requires openpyxl. Install requirements.txt first.") from exc

    workbook = load_workbook(path, read_only=True, data_only=True)
    worksheet = workbook.active
    rows = worksheet.iter_rows(values_only=True)
    headers = [str(value).strip() if value is not None else "" for value in next(rows, [])]
    missing = REQUIRED_COLUMNS - set(headers)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    records: list[dict[str, str]] = []
    for values in rows:
        if not any(value is not None and str(value).strip() for value in values):
            continue
        row = {
            header: "" if value is None else str(value)
            for header, value in zip(headers, values, strict=False)
            if header
        }
        records.append(row)
    return records


def read_orders(path: Path) -> list[dict[str, str]]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return _read_csv(path)
    if suffix == ".xlsx":
        return _read_xlsx(path)
    raise ValueError(f"Unsupported input file type: {suffix}. Use one of: {', '.join(sorted(SUPPORTED_EXTENSIONS))}")


def route_by_vendor(rows: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[row["vendor"].strip() or "Unknown Vendor"].append(row)
    return dict(grouped)


def safe_filename(value: str) -> str:
    return "".join(ch if ch.isalnum() or ch in ("-", "_") else "_" for ch in value).strip("_")


def write_vendor_files(grouped: dict[str, list[dict[str, str]]], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for vendor, rows in grouped.items():
        path = output_dir / f"{safe_filename(vendor)}.csv"
        with path.open("w", encoding="utf-8", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)


def write_summary(grouped: dict[str, list[dict[str, str]]], output_dir: Path) -> None:
    path = output_dir / "summary.csv"
    with path.open("w", encoding="utf-8", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=["vendor", "line_count", "total_quantity"])
        writer.writeheader()
        for vendor, rows in sorted(grouped.items()):
            total_quantity = sum(float(row.get("quantity") or 0) for row in rows)
            writer.writerow({"vendor": vendor, "line_count": len(rows), "total_quantity": total_quantity})


def main() -> None:
    parser = argparse.ArgumentParser(description="Route CSV or XLSX order rows into per-vendor CSV files.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    rows = read_orders(Path(args.input))
    grouped = route_by_vendor(rows)
    output_dir = Path(args.output)
    write_vendor_files(grouped, output_dir)
    write_summary(grouped, output_dir)
    print(f"Routed {len(rows)} rows to {len(grouped)} vendor files in {output_dir}")


if __name__ == "__main__":
    main()
