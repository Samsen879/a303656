#!/usr/bin/env bash
# Self-test of the consolidation tools on synthetic rows (no real classification).
set -euo pipefail
T=$(cd "$(dirname "$0")/.." && pwd); S="$T/../seed"; W=$(mktemp -d)
SEED="$S/ledger_seed.jsonl.xz"; DIG="$S/digests.jsonl.xz"; BAT="$S/batches.json"
cd "$W"; mkdir -p K01-B01 K01-B05 K02-P1 K03 K04 packets
python3 -I "$T/tests/make_fake_rows.py" "$SEED" "$DIG" "$BAT" K01-B01/rows.jsonl B01 1 no
python3 -I "$T/tests/make_fake_rows.py" "$SEED" "$DIG" "$BAT" K01-B05/rows.jsonl B05 1 no
python3 -I "$T/validate_ledger.py" --seed "$SEED" --digests "$DIG" --batches "$BAT" --batch B05 K01-B05/rows.jsonl
python3 -I "$T/merge_batches.py" --seed "$SEED" --out-dir K03 'K01-*/rows.jsonl'
python3 -I "$T/sample_crosscheck.py" K03/ledger.jsonl --parts 2 --rate 0.3 --out K03/crosscheck_parts.json
python3 -I "$T/tests/make_fake_rows.py" "$SEED" "$DIG" "$BAT" K02-P1/rows_pass2.jsonl B05 2 yes
python3 -I "$T/agreement.py" K03/ledger.jsonl 'K02-*/rows_pass2.jsonl' --out-dir K03
python3 -I "$T/make_packets.py" K03/disputes.jsonl --digests "$DIG" --size 5 --out-dir packets
python3 -I "$T/build_spine_graph.py" K03/ledger.jsonl --out-dir K04
python3 -I "$T/labels_plan.py" K03/ledger.jsonl --out K04/labels_plan.json > K04/labels_dryrun.log
# negative control: a broken row must be rejected
python3 - "$SEED" << 'PY'
import json,lzma,sys
r=json.loads(open('K01-B05/rows.jsonl').readline()); r['status']='SUPERSEDED'; r['superseded_by']=[]; r['title']='tampered'
open('bad.jsonl','w').write(json.dumps(r)+'\n')
PY
if python3 -I "$T/validate_ledger.py" --seed "$SEED" --digests "$DIG" bad.jsonl > bad.log 2>&1; then echo "SELFTEST FAIL: bad row accepted"; exit 1; fi
grep -c ERROR bad.log | xargs echo "negative control errors:"
echo "SELFTEST PASS ($W)"
