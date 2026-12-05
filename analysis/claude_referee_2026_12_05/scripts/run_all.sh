#!/usr/bin/env bash
# Rerun every check of this review. Raw logs go to outputs/logs/, return codes and timings to
# outputs/RUNLOG.tsv, environment to outputs/ENVIRONMENT.txt; result JSONs are written to outputs/.
# Usage (inside a clone of Samsen879/a303656):
#   analysis/claude_referee_2026_12_05/scripts/run_all.sh [certdir] [all|A|B]
#   group A: R(146) budgets, Haar-only budgets, catalogue gcd, chain checks   (about 15 min)
#   group B: exact rechecks of large primes                                   (about 17 min)
# Needs python3, numpy, gmpy2; about 1 GB RAM for the gcd.
set -uo pipefail
HERE=$(cd "$(dirname "$0")/.." && pwd); S="$HERE/scripts"; OUT="$HERE/outputs"; LOG="$OUT/logs"
CERTS=$(realpath -m "${1:-${ACP_CERTS:-/tmp/acp_certs_4548059}}"); GROUP=${2:-all}
mkdir -p "$LOG"
if [ ! -f "$CERTS/catalogue_B32768.json" ]; then "$S/fetch_acp_certs.sh" "$CERTS" || exit 1; fi
(cd "$CERTS" && sha256sum -c "$HERE/INPUTS.sha256") > "$LOG/00_inputs_sha256.log" 2>&1 \
  || { echo "certificate hash mismatch, see $LOG/00_inputs_sha256.log"; exit 1; }
export ACP_CERTS="$CERTS"
C="$CERTS/catalogue_B32768.json"; W="$CERTS/weights_B32768.json"
NU=("$CERTS/nu_B16384_N45_c00.json" "$CERTS/nu_B16384_N45_c01.json" "$CERTS/nu_B16384_N45_c10.json" "$CERTS/nu_B16384_N45_c11.json")
RUNLOG="$OUT/RUNLOG.tsv"
[ -f "$RUNLOG" ] || printf 'step\trc\tseconds\tcommand\n' > "$RUNLOG"
{
  echo "date_utc: $(date -u +%FT%TZ)"; echo "uname: $(uname -srm)"; echo "nproc: $(nproc)"
  echo "python: $(python3 -V 2>&1)"
  python3 -c "import numpy;print('numpy:',numpy.__version__)"; python3 -c "import gmpy2;print('gmpy2:',gmpy2.version())"
  echo "repo_head: $(git -C "$HERE" rev-parse HEAD 2>/dev/null)"
} > "$OUT/ENVIRONMENT.txt" 2>&1
run() {  # run <step> <command...>; working directory is outputs/
  local name=$1; shift; local t0; t0=$(date +%s)
  ( cd "$OUT" && "$@" ) > "$LOG/$name.log" 2>&1; local rc=$?
  printf '%s\t%s\t%s\t%s\n' "$name" "$rc" "$(( $(date +%s) - t0 ))" "$*" >> "$RUNLOG"; echo "$name rc=$rc"
}
if [ "$GROUP" = all ] || [ "$GROUP" = A ]; then
  run 01_r146_K146_nu0       env EXACT=4000000 python3 -I "$S/r146_fast.py" "$C" "$W" 146 nu0 "${NU[@]}"
  run 02_r146_K147_nu0_c11   env EXACT=4000000 CLS=11 python3 -I "$S/r146_fast.py" "$C" "$W" 147 nu0 "${NU[@]}"
  run 03_r146_K146_c11_exact2e6 env EXACT=2000000 CLS=11 OUTTAG=_exact2e6 python3 -I "$S/r146_fast.py" "$C" "$W" 146 nu0 "${NU[@]}"
  run 04_r146_haar_K29       python3 -I "$S/r146_indep.py" "$C" 29 haar
  run 05_r146_haar_K30       python3 -I "$S/r146_indep.py" "$C" 30 haar
  run 10_catalogue_gcd       python3 -I "$S/complete_gcd.py"
  run 11_chain_checks        python3 -I "$S/chain_checks.py"
fi
if [ "$GROUP" = all ] || [ "$GROUP" = B ]; then
  run 06_large_bruteforce    python3 -I "$S/spot_large2.py"
  run 07_large_todo          python3 -I "$S/spot_large3.py"
  run 08_large_fft_crosscheck python3 -I "$S/spot_fft.py" todo_pairs.json
  run 09_large_exact_pairs   python3 -I "$S/spot_exact_pairs.py" todo_pairs.json
fi
