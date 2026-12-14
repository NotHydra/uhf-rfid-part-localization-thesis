"""Shared pytest fixtures for field-documentation/thesis/scripts tests."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import generate_thesis_package as gtp  # noqa: E402


@pytest.fixture(scope="session")
def computed_ctx() -> dict:
    """Compute the full Setup v2 thesis context once per test session (read-only)."""
    return gtp.compute_all()
