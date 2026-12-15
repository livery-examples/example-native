# Seeded from the scikit-build-module template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
"""example-pymath-skbuild: a package of the example-native workspace."""

from __future__ import annotations

from example.pymath.skbuild import _native

__all__ = ("__version__", "hello", "native_add")

__version__ = "0.0.0"


def hello() -> str:
    """Return a greeting naming this package."""
    return "hello from example-pymath-skbuild"


def native_add(a: int, b: int) -> int:
    """Add two integers in the compiled C++ extension module."""
    return _native.add(a, b)
