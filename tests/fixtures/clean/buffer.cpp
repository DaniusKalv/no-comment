/*
 * Copyright (c) 2026 Example Authors
 * Licensed under the MIT License.
 */
#ifndef BUFFER_H
#define BUFFER_H
#include <string>

namespace buffer {

const char* kUrl = "http://example.com/a//b";
const char* kRaw = R"sql(
  SELECT 1; -- not ours
  // not a comment
  /* not a comment */
)sql";
const char kSlash = '/';
const char kQuote = '"';
const long kBig = 1'000'000;

int read(int fd) {  // NOLINT(readability-identifier-naming): matches the POSIX name
  // clang-format off
  int table[] = {1, 2,
                 3, 4};
  // clang-format on
  return fd / table[0] / table[1];
}

}  // namespace buffer
#endif  // BUFFER_H
