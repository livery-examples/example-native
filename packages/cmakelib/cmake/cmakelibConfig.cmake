# Seeded from the python-cmake-library template at
# birth; this file is the workspace's own. Edit it directly:
# nothing rewrites it.
if(NOT TARGET cmakelib::cmakelib)
  add_library(cmakelib::cmakelib INTERFACE IMPORTED)
  set_target_properties(cmakelib::cmakelib PROPERTIES
    INTERFACE_INCLUDE_DIRECTORIES "${CMAKE_CURRENT_LIST_DIR}/../include"
  )
endif()
