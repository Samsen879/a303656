#!/bin/sh
set -eu
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
g++ -O2 -std=c++17 sources/1933/support.cpp -o "$tmp/support" -lgmpxx -lgmp
if [ "${1-}" = independent ]; then
    python3 -I -B independent.py 1933 "$tmp/support"
else
    python3 -I -B sources/1933/replay.py "$tmp/support"
fi
