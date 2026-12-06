#!/bin/sh
set -eu
test "$#" -eq 1 || { echo "Usage: sh prepare.sh /absolute/path/to/checkout-with-pinned-pr-refs" >&2; exit 1; }
repo=$1
cd "$(dirname "$0")"
dir=analysis/native-d1-literal-u-independence-lean
for m in Incidence Valuation Native PrimeValuation NativePrime LiteralU LiteralNative; do
  git -C "$repo" show "b903914f5120be4b8b58143d221d12e69020d4ed:$dir/$m.lean" > "$m.lean"
done
git -C "$repo" show dd41e70b09bc88daff4786f93bf47e6ab58260e8:analysis/native-d1-literal-gaussian-geometry-lean/LiteralGeometry.lean > LiteralGeometry.lean
git -C "$repo" show 7b67c78d4a3b08cf8b1a46478410799dce9fa880:analysis/native-d1-original-certificate-bundle-lean/LiteralCertificate.lean > LiteralCertificate.lean
git -C "$repo" show df79d5ce84903e20077ee32fe9f92de9cb771e84:analysis/o6-d13-symbolic-orientation-trace-lean/D13.lean > D13.lean
git -C "$repo" show f39252136fd93e758dc3cbb6f15f77775a9f562c:analysis/o6-d13-literal-five-row-anchor-lean/LiteralD13Anchor.lean > LiteralD13Anchor.lean
sha256sum -c SOURCE_SHA256SUMS
