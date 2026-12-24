"""Zero-dependency CSV profiler for duplicates, constant columns, and missing values."""

from __future__ import annotations

import csv
import sys
from pathlib import Path


def profile_csv(path: Path) -> None:
    with path.open("r", encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if not header:
            print("Empty CSV file.")
            return

        rows = list(reader)

    seen: set[tuple[str, ...]] = set()
    duplicates = 0
    missing_counts = [0] * len(header)
    unique_vals: list[set[str]] = [set() for _ in header]

    for row in rows:
        key = tuple(row)
        if key in seen:
            duplicates += 1
        seen.add(key)

        for idx in range(len(header)):
            val = row[idx].strip() if idx < len(row) else ""
            if val == "" or val.lower() in {"na", "nan", "null", "none"}:
                missing_counts[idx] += 1
            else:
                unique_vals[idx].add(val)

    print(f"File: {path} | Rows: {len(rows)} | Columns: {len(header)} | Duplicate rows: {duplicates}")
    for idx, col in enumerate(header):
        miss_pct = (missing_counts[idx] / len(rows) * 100) if rows else 0.0
        const_flag = " [CONSTANT]" if len(unique_vals[idx]) <= 1 else ""
        print(f"  - {col}: {miss_pct:.1f}% missing, {len(unique_vals[idx])} unique{const_flag}")


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python check_dataset.py <file.csv>")
        return 2
    target = Path(argv[1])
    if not target.is_file():
        print(f"File not found: {target}")
        return 2
    profile_csv(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
