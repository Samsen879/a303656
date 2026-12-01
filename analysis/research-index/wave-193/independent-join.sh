#!/usr/bin/env bash
set -euo pipefail
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
g++ -O3 -std=c++17 independent-join.cpp -o "$tmp/join"
python3 -I -B sources/1912/replay.py "$tmp/join"
