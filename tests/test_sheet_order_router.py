from __future__ import annotations

import csv
from pathlib import Path

import pytest

from conftest import REPO_ROOT, load_module


order_router = load_module("order_router", "sheet-order-router/order_router.py")


def test_sample_csv_routes_rows_by_vendor(workspace_tmp_path: Path) -> None:
    rows = order_router.read_orders(REPO_ROOT / "sample_data" / "orders_sample.csv")
    grouped = order_router.route_by_vendor(rows)

    assert set(grouped) == {"Beauty Supply A", "Linen Vendor B", "Office Supply C"}
    assert len(grouped["Beauty Supply A"]) == 2

    order_router.write_vendor_files(grouped, workspace_tmp_path)
    order_router.write_summary(grouped, workspace_tmp_path)

    summary_rows = list(csv.DictReader((workspace_tmp_path / "summary.csv").open(encoding="utf-8")))
    assert {row["vendor"] for row in summary_rows} == set(grouped)


def test_missing_required_columns_raise_clear_error(workspace_tmp_path: Path) -> None:
    bad_file = workspace_tmp_path / "bad_orders.csv"
    bad_file.write_text("order_id,date,item\nORD-1,2026-07-01,Sample Item\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Missing required columns"):
        order_router.read_orders(bad_file)


def test_xlsx_input_is_supported(workspace_tmp_path: Path) -> None:
    from openpyxl import Workbook

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.append(["order_id", "date", "location", "item", "quantity", "unit", "vendor", "needed_by"])
    worksheet.append(["ORD-X1", "2026-07-01", "Sample Branch", "Sample Item", 2, "ea", "Sample Vendor", "2026-07-05"])
    xlsx_path = workspace_tmp_path / "orders.xlsx"
    workbook.save(xlsx_path)

    rows = order_router.read_orders(xlsx_path)

    assert rows[0]["vendor"] == "Sample Vendor"


def test_sample_xlsx_routes_rows_by_vendor() -> None:
    rows = order_router.read_orders(REPO_ROOT / "sample_data" / "orders_sample.xlsx")
    grouped = order_router.route_by_vendor(rows)

    assert set(grouped) == {"Beauty Supply A", "Linen Vendor B", "Office Supply C"}
    assert len(grouped["Beauty Supply A"]) == 2
