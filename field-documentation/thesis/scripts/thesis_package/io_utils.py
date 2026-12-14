"""Indonesian number formatting, timestamp parsing, and CSV I/O helpers."""

from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path

from .config import TAG05_EPC


def fmt_id(val: float, dec: int = 2) -> str:
    """Format a floating-point number using Indonesian decimal comma notation."""
    return f"{val:.{dec}f}".replace(".", ",")


def fmt_int_id(val: int) -> str:
    """Format an integer using Indonesian thousands-dot notation."""
    return f"{val:,}".replace(",", ".")


def parse_ts(s: str) -> datetime:
    """Parse the first 19 characters ('YYYY-MM-DD HH:MM:SS') of a WITA timestamp string."""
    return datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S")


def load_csv_rows(path: Path) -> list[dict[str, str]]:
    """Read immutable Setup v2 raw telemetry CSV filtered strictly to TAG #05."""
    with path.open("r", encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if r.get("epc", "").strip() == TAG05_EPC]


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    """Write rows deterministically to UTF-8 CSV with LF line endings."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)
