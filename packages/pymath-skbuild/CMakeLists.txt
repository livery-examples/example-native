# Seeded from the scikit-build-module template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
cmake_minimum_required(VERSION 3.24)
project(skbuild_native LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(Python 3.11 COMPONENTS Interpreter Development.Module REQUIRED)

Python_add_library(_native MODULE src/example/pymath/skbuild/_native.cpp WITH_SOABI)
install(TARGETS _native DESTINATION example/pymath/skbuild)
