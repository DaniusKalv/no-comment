#!/bin/sh
# FLAG deploys the release
set -eu

name="release #1" # FLAG after a string with a hash

cat <<EOF
# heredoc text
EOF
# FLAG right after a heredoc

if [ "$#" -gt 0 ]; then # FLAG after an argument count
  echo "$name"
fi
