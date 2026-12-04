#!/usr/bin/env bash
set -euo pipefail
project="$(cd "$(dirname "$0")" && pwd)"
menu="$(realpath "${1:-$project/../A303656LeanFiniteMenu.zip}")"
norm="$(realpath "${2:-$project/../A303656LeanOddInertNorm3557.zip}")"
freshness="$(realpath "${3:-$project/../A303656LeanInertPrimeFreshness3557.zip}")"
lean="$(command -v "${LEAN_BIN:-lean}")"
case "$lean" in /*) ;; *) lean="$PWD/$lean" ;; esac
cd "$project"
sha256sum -c SHA256SUMS
version="$(cat lean-toolchain)"
version="${version##*:v}"
reported="$("$lean" --version)"
printf '%s\n' "$reported"
case "$reported" in
  "Lean (version $version, "*) ;;
  *) printf '%s\n' "Expected Lean $version" >&2; exit 1 ;;
esac
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT
stage_dependency() {
  local input="$1" target="$2" digest="$3"
  if [[ -d "$input" ]]; then
    mkdir "$target"
    cp -a "$input/." "$target/"
  else
    printf '%s  %s\n' "$digest" "$input" | sha256sum -c -
    unzip -q "$input" -d "$target"
  fi
}
stage_dependency "$menu" "$tmp/menu" 38c9a9058ff1e0f5a0a4706f13f2667c25ef82e317da0ea6163e40583486772e
stage_dependency "$norm" "$tmp/norm" 312004ce117b36c3549981ce3fec7927c6866d2d0f853337d7187906fdcc1ceb
stage_dependency "$freshness" "$tmp/freshness" cd42bb123d6f38e1dcd640947bf062808920e073617b8c9f9feed87441248d4f
for source in menu norm freshness; do
  (cd "$tmp/$source" && sha256sum --quiet -c SHA256SUMS)
done
cp "$tmp"/menu/A303656Menu.lean "$tmp"/norm/{InertNonresidue,OddInertNorm}.lean \
  "$tmp"/norm/prior/InertSquareDescent.lean \
  "$tmp"/freshness/prior/{SplitReflection3557,FreshnessLock3557}.lean \
  "$tmp"/freshness/{InertPrime3557,FreshWitness3557}.lean ./*.lean LEAN_OUTPUT.txt lean-toolchain "$tmp/"
cd "$tmp"
export LEAN_PATH="$tmp"
deps=(
  A303656Menu SplitReflection3557 FreshnessLock3557 InertPrime3557 FreshWitness3557
  InertSquareDescent InertNonresidue OddInertNorm
)
for m in "${deps[@]}"; do
  if ! "$lean" -o "$m.olean" "$m.lean" >> dependency-axioms.log 2>&1; then
    cat dependency-axioms.log >&2
    exit 1
  fi
done
{
  "$lean" -o A303656Sparse.olean A303656Sparse.lean
  "$lean" A303656SparseControls.lean
} | tee replay.log
cmp LEAN_OUTPUT.txt replay.log
printf '%s\n' 'Cold replay passed for the sparse rejection certificate and original-label controls.'
