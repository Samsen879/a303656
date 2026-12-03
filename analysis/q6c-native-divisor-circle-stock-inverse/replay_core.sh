#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
for f in verify_q6c.py source_crossing_check.py support_seven_check.py denominator_complement_check.py divisor_circle_independent.py verify_source_support_height.py; do
 case "$f" in verify_q6c.py) python3 -E -B "$f";; *) python3 -I -B "$f";; esac | sed -E 's/("elapsed_seconds": )[0-9]+([.][0-9]+)?/\1 0/' | cmp "${f%.py}.receipt.txt" -
 printf '%s\n' "$f exact receipt passed"
done
