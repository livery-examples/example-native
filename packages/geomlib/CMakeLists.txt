# Seeded from the cpp-package template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
cmake_minimum_required(VERSION 3.24)
project(geomlib CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Static or shared as BUILD_SHARED_LIBS says, which conan's shared
# option sets.
add_library(geomlib src/geomlib.cpp)
target_include_directories(geomlib PUBLIC src)
# A Windows DLL exports only what is marked for export; this exports
# every symbol, so the header needs no export macro.
set_target_properties(geomlib PROPERTIES WINDOWS_EXPORT_ALL_SYMBOLS ON)

install(TARGETS geomlib)
install(FILES src/geomlib.hpp DESTINATION include)

enable_testing()
add_executable(test_geomlib tests/test_geomlib.cpp)
target_link_libraries(test_geomlib PRIVATE geomlib)
add_test(NAME test_geomlib COMMAND test_geomlib)
