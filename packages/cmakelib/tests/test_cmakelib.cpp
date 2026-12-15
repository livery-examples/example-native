// Seeded from the python-cmake-library template at
// birth; this file is the workspace's own. Edit it directly:
// nothing rewrites it.
#include <cassert>
#include <cstring>

#include <cmakelib/cmakelib.hpp>

int main() {
    assert(std::strlen(cmakelib::version()) > 0);
    return 0;
}
