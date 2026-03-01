"""
Utility helpers for path management and reproducibility.

Keeping these helpers in /src is optional, but it helps keep the notebook cleaner.
"""

from __future__ import annotations

from pathlib import Path


def get_project_root() -> Path:
    """
    Return the project root directory, assuming this file lives in <root>/src/.

    This function is useful if you later convert the notebook into scripts.
    """
    return Path(__file__).resolve().parents[1]
