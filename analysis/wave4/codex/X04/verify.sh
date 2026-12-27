#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 2 ]]; then
    echo "Usage: bash verify.sh /path/to/drat-trim /path/to/lrat-check" >&2
    exit 2
fi
drat=$(realpath "$1")
lrat=$(realpath "$2")
lane=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
repo=$(git -C "$lane" rev-parse --show-toplevel)
scratch=$(mktemp -d "${TMPDIR:-/tmp}/wave4-x04.XXXXXXXX")
trap 'rm -rf -- "$scratch"' EXIT
(cd "$lane" && sha256sum -c SHA256SUMS)

cd "$scratch"
mkdir acp x2
git -C "$repo" archive 4548059e32dbbec29cc6bf597bea3591698a380c \
    analysis/acp_wave2_2026_11_16/source/acp_packet |
    tar -x -C acp --strip-components=4
git -C "$repo" archive b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa analysis/wave3/X2 |
    tar -x -C x2 --strip-components=3
bash x2/unpack.sh > x2-unpack.log
sha256sum -c "$lane/inputs.sha256"

cases=(a_630 a_6930 b_h3_3465)
for id in "${cases[@]}"; do
    instance="$lane/instances/$id.json"
    python3 -I "$lane/encode.py" "$instance" "$id.plain.cnf"
    python3 -I "$lane/encode_crt.py" "$instance" "$id.plain.cnf" "$id.clean.cnf"
    python3 -I "$lane/verify.py" acp "$instance" --cnf "$id.plain.cnf" --crt "$id.clean.cnf"
    gzip -dc "$lane/proofs/$id.drat.gz" > "$id.clean.cadical.drat"
done
sha256sum -c "$lane/generated.sha256"

for id in "${cases[@]}"; do
    timeout -k 5s 120s "$drat" "$id.clean.cnf" "$id.clean.cadical.drat" -L "$id.lrat" > "$id.drat.log"
    tr '\r' '\n' < "$id.drat.log" | sed -n '/^s VERIFIED$/p' > "$id.status"
    test "$(cat "$id.status")" = 's VERIFIED'
    timeout -k 5s 120s "$lrat" "$id.clean.cnf" "$id.lrat" > "$id.lrat.log"
    cat "$id.lrat.log"
    grep -qx 'c VERIFIED' "$id.lrat.log"
    printf '%s\n' "$id DRAT and LRAT verified"
done

: > empty.drat
rc=0
timeout -k 5s 120s "$drat" a_630.clean.cnf empty.drat > adverse-proof.log || rc=$?
test "$rc" -lt 124
tr '\r' '\n' < adverse-proof.log > adverse-proof.status
grep -qx 's NOT VERIFIED' adverse-proof.status
printf '%s\n' 'PASS rejected empty proof for a_630'
