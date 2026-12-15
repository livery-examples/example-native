# Seeded from the python-cmake-library template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
cmake_minimum_required(VERSION 3.24)
project(cmakelib CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_library(cmakelib INTERFACE)
add_library(cmakelib::cmakelib ALIAS cmakelib)
target_include_directories(
  cmakelib
  INTERFACE
    $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
    $<INSTALL_INTERFACE:include>
)

enable_testing()
add_executable(test_cmakelib tests/test_cmakelib.cpp)
target_link_libraries(test_cmakelib PRIVATE cmakelib::cmakelib)
add_test(NAME test_cmakelib COMMAND test_cmakelib)
