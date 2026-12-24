// SPDX-License-Identifier: MIT

// FLAG a second block before any code is not a license header
#include <string>

const char* kRaw = R"(// not a comment)"; // FLAG after a raw string
const char kQuote = '"'; // FLAG after a quote character

/* FLAG a block
   over two lines */
int read(int fd) {
  int x = fd; /* FLAG inline */ int y = x;
  // NOLINTNEXTLINE(bugprone-branch-clone)
  // FLAG prose under a directive is still prose
  return y;
}
