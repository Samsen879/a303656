#!/usr/bin/env bash
set -euo pipefail
if (( $# < 3 || $# > 4 )); then
  echo "usage: bash replay.sh ORDER_CAPS.zip ASSEMBLED_SIX_FLOORS AUDIT_SOURCE_DIR [31|remaining|all]" >&2
  exit 2
fi
scope=${4:-remaining}
case $scope in
  31) lanes=(31) ;;
  remaining) lanes=(31 30 29) ;;
  all) lanes=(31 30 29 35 32 33) ;;
  *) echo "unknown scope: $scope" >&2; exit 2 ;;
esac

src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
leanbin=$(command -v "${LEAN_BIN:-lean}")
version=$("$leanbin" --version)
printf '%s\n' "$version"
grep -F 'version 4.28.0,' <<<"$version" >/dev/null
grep -F 'commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b' <<<"$version" >/dev/null
(cd "$src" && sha256sum --check --quiet SHA256SUMS)

work=$(mktemp -d "${TMPDIR:-/tmp}/d13-inherited-completion.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
python3 "$src/prepare_replay.py" "$1" "$2" "$3" "$work" "${lanes[@]}"
cp "$src"/*.lean "$work"

cd "$work"
export LEAN_PATH="$work" leanbin
compile() {
  "$leanbin" -j 1 -M 1300 -DwarningAsError=true -o "$1.olean" "$1.lean"
}
compile_lane() {
  set -euo pipefail
  local b=$1 i
  local parts=(Old"${b}"Part*.lean)
  compile "OldWindow$b"
  printf 'Block %s: %s proof files\n' "$b" "${#parts[@]}"
  for ((i=${#parts[@]}-1; i>=0; --i)); do
    compile "Old${b}Part$i"
  done
  printf 'Block %s kernel lane complete\n' "$b"
}
export -f compile compile_lane
for module in ModularFold PrimeSupport OrderBridge Certificate BinaryCertificate IntervalChain \
  Ledger ReceiptContract StockCover RouteKernel RouteData StockData FactorRoute NativeFactorRoute \
  Fermat InverseOrder NativeOrderData NativeOrders ProgressionFloor FloorData FloorInputs PowerFloor \
  BaselineKernel; do
  compile "$module"
done
printf '%s\n' "${lanes[@]}" | xargs -n 1 -P "${LEAN_BUILD_JOBS:-3}" bash -c 'compile_lane "$1"' _

compile Block31Scope
if [[ $scope != 31 ]]; then
  compile RemainingNative
fi
if [[ $scope == all ]]; then
  compile BaselineNative
  compile JoinInherited
fi
bash "$src/audit_lean.sh" "$scope" "$leanbin"
