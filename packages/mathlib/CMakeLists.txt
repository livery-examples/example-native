# Seeded from the cpp-package template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
cmake_minimum_required(VERSION 3.24)
project(mathlib CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Static or shared as BUILD_SHARED_LIBS says, which conan's shared
# option sets.
add_library(mathlib src/mathlib.cpp)
target_include_directories(mathlib PUBLIC src)
# A Windows DLL exports only what is marked for export; this exports
# every symbol, so the header needs no export macro.
set_target_properties(mathlib PROPERTIES WINDOWS_EXPORT_ALL_SYMBOLS ON)

install(TARGETS mathlib)
install(FILES src/mathlib.hpp DESTINATION include)

enable_testing()
add_executable(test_mathlib tests/test_mathlib.cpp)
target_link_libraries(test_mathlib PRIVATE mathlib)
add_test(NAME test_mathlib COMMAND test_mathlib)
