#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
sha256sum -c DELIVERY.sha256
cat data/frozen-certificates.tar.xz.* > frozen-certificates.tar.xz
sha256sum -c PACK.sha256
tar -xJf frozen-certificates.tar.xz
sha256sum -c SHA256SUMS
