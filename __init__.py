"""Hermes directory-plugin entry point for rtk-hermes.

The package also registers itself through a pip entry point
(``rtk-rewrite``). On PM-managed Hermes installs that entry point is not
persistent — unmanaged pip installs are evicted on the next launch — so
this shim lets the same source load as a normal directory plugin instead
(``hermes plugins install ogallotti/rtk-hermes``). All logic stays in the
``rtk_hermes`` module under ``src/``.
"""

from __future__ import annotations

import sys
from pathlib import Path

_SRC = str(Path(__file__).resolve().parent / "src")
if _SRC not in sys.path:
    sys.path.insert(0, _SRC)

from rtk_hermes import register  # noqa: E402

__all__ = ["register"]
