#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -ne 1 ]; then
  printf 'usage: bash assemble-high-s-predecessors.sh PATCH_DIRECTORY\n' >&2
  exit 2
fi
here=$(cd -- "$(dirname -- "$0")" && pwd)
patches=$(cd -- "$1" && pwd)
(cd -- "$patches" && sha256sum -c "$here/HIGH-S-PRIOR-PATCHES.SHA256")
cd -- "$here"
git apply --include=check_high_s.py "$patches/D13-high-s-one-prime.patch"
git apply --include=check_owner35.py --include=OWNER35.REPLAY.txt "$patches/D13-high-s-owner35-tag17.patch"
git apply --include=audit_next_sector.py --include=OWNER35-TAG1.receipt.json "$patches/D13-high-s-owner35-tag1.patch"
git apply --include=OWNER33-TAG1.receipt.json "$patches/D13-high-s-owner33-tag1.patch"
git apply --include=audit_owner33_tag17.py --include=OWNER33-TAG17.receipt.json "$patches/D13-high-s-owner33-tag17.patch"
git apply --include=audit_owner32_tag1.py --include=OWNER32-TAG1.receipt.json "$patches/D13-high-s-owner32-tag1.patch"
git apply --include=OWNER32-TAG17.receipt.json "$patches/D13-high-s-owner32-tag17.patch"
git apply --include=audit_owner31_tag1.py --include=OWNER31-TAG1.receipt.json "$patches/D13-high-s-owner31-tag1.patch"
git apply --include=OWNER31-TAG17.receipt.json "$patches/D13-high-s-owner31-tag17.patch"
git apply --include=audit_owner30_tag17.py --include=OWNER30-TAG17.receipt.json "$patches/D13-high-s-owner30-tag17.patch"
git apply --include=audit_owner29_tag17.py --include=OWNER29-TAG17.receipt.json "$patches/D13-high-s-owner29-tag17.patch"
git apply --include=OWNER30-TAG1.receipt.json "$patches/D13-high-s-owner30-tag1.patch"
