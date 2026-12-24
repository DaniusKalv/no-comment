#!/usr/bin/env bash
# Copyright 2026 Example Authors
# SPDX-License-Identifier: MIT
set -euo pipefail

count=$#
name="release #1"
tag='v1 # not a comment'
trimmed=${name#release }
length=${#name}
url=http://example.com/#anchor

cat <<EOF
# not a comment, this is heredoc text
it's got an apostrophe
EOF

cat <<-'USAGE'
	# also heredoc text
	USAGE

# shellcheck disable=SC2086
echo $count "$tag" "$trimmed" "$length" "$url" $((1 << 2))
grep -c '#' <<<"$name"
