# Seeded from the python-cmake-library template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
"""The package exposes its C/C++ headers and CMake config directory."""

from __future__ import annotations

import example.cmakelib as package


def test_imports_and_exposes_native_directories() -> None:
    from importlib.metadata import version

    assert package.__version__ == version("example-cmakelib")
    assert (package.include_dir() / "cmakelib" / "cmakelib.hpp").is_file()
    assert (package.cmake_dir() / "cmakelibConfig.cmake").is_file()


def test_the_public_surface_is_pinned() -> None:
    assert set(package.__all__) == {"__version__", "cmake_dir", "include_dir"}
