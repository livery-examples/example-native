# Seeded from the nanobind-module template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
"""example-pymath-nb: a package of the example-native workspace."""

from __future__ import annotations

from example.pymath.nb._native import native_hello

__all__ = ["__version__", "hello", "native_hello"]

__version__ = "0.0.0"


def hello() -> str:
    """Return the placeholder greeting; replace with the real API."""
    return "hello from example-pymath-nb"
