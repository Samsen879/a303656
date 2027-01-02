#!/bin/bash
# Here: bash code/fieldaudit.sh | cmp - code/receipts/fieldaudit.txt
set -euo pipefail
export TMPDIR="$PWD/.work"
ulimit -v 760000
g++ -std=c++17 -Wall -Wextra -O3 code/fieldaudit.cpp -o .work/fieldaudit -lzstd -lgmpxx -lgmp
for ((j=38;j<=42;j++));do
  f="code/receipts/view_$((1<<(j-31)))_$((1<<(j-30)))_run.sha256"
  sha256sum -c --quiet "$f"
  mapfile -t sources < <(awk '{print $2}' "$f")
  timeout 2100 .work/fieldaudit "$j" "code/receipts/fieldrows$j.txt" "${sources[@]}"
done
