# Seeded from the python-cmake-library template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
"""example-cmakelib: a package of the example-native workspace.

C++ CMake library distributed as a Python wheel for workspace and isolated
``scikit-build-core`` builds. Dependent modules locate this package's CMake
config via `cmake_dir` (and headers via `include_dir`).
"""

from __future__ import annotations

from pathlib import Path

__all__ = ("__version__", "cmake_dir", "include_dir")

__version__ = "0.0.0"


def _data_dir(name: str) -> Path:
    """Resolve *name* inside the installed wheel or at the editable package root."""
    here = Path(__file__).resolve().parent
    packaged = here / name
    if packaged.is_dir():  # pragma: no cover - wheel layout only
        return packaged
    for ancestor in here.parents:
        candidate = ancestor / name
        if candidate.is_dir() and (ancestor / "pyproject.toml").is_file():
            return candidate
    return packaged  # pragma: no cover - fallback when data dirs are absent


def include_dir() -> Path:
    """Return the directory holding this package's public C/C++ headers."""
    return _data_dir("include")


def cmake_dir() -> Path:
    """Return the directory holding ``cmakelibConfig.cmake``."""
    return _data_dir("cmake")
