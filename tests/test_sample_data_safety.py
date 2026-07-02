from __future__ import annotations

import re
from pathlib import Path

from openpyxl import load_workbook

from conftest import REPO_ROOT


SENSITIVE_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{20,}"),
    re.compile("AI" + r"za[0-9A-Za-z_-]{20,}"),
    re.compile(r"ya29\.[0-9A-Za-z_-]+"),
    re.compile(r"010-\d{3,4}-\d{4}"),
    re.compile(r"C:\\Users\\", re.IGNORECASE),
    re.compile("G:" + r"\\", re.IGNORECASE),
    re.compile(r"(cookie|authorization|password|secret|service account)", re.IGNORECASE),
]


def test_sample_data_contains_no_sensitive_patterns() -> None:
    sample_dir = REPO_ROOT / "sample_data"
    hits: list[str] = []
    for path in sample_dir.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() == ".xlsx":
            workbook = load_workbook(path, read_only=True, data_only=True)
            values = []
            for worksheet in workbook.worksheets:
                for row in worksheet.iter_rows(values_only=True):
                    values.extend("" if value is None else str(value) for value in row)
            text = "\n".join(values)
        else:
            text = path.read_text(encoding="utf-8")
        for pattern in SENSITIVE_PATTERNS:
            if pattern.search(text):
                hits.append(str(path.relative_to(REPO_ROOT)))

    assert hits == []
