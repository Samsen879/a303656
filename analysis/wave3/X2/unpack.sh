#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
sha256sum -c DELIVERY.sha256
cat data/frozen-replay.tar.xz.* > frozen-replay.tar.xz
sha256sum -c PACK.sha256
tar -xJf frozen-replay.tar.xz
sha256sum -c SHA256SUMS
