# K02-P1 replay

From a clean copy of the deliverable commit or from the seed with the four
deliverables applied, run this block at the repository root. It checks the
frozen inputs, extracts the exact P1 assignment, obtains any missing historical
objects for the assigned PRs, runs the strict validator, and verifies the file
manifest. Classification is editorial and the skeleton is only the input.

```bash
set -euo pipefail
S=analysis/consolidation/_seed
O=analysis/consolidation/K02-P1
seed=0edeb6280e93a646435948b27e6ac60c786fc49a
git cat-file -e "${seed}^{commit}"
git diff --exit-code "$seed" -- "$S"
mkdir -p /tmp/work
cat > /tmp/work/part.json <<'JSON'
{"P1":[24,47,56,85,187,197,204,238,275,319,353,393,466,494,514,516,586,649,661,708,772,820,903,934,977,1022,1055,1139,1158,1221,1225,1252,1326,1368,1383,1415,1422,1454,1492,1497,1520,1561,1582,1607,1626,1665,1674,1749,1762,1794,1819,1830,1891,1905,1941,1944,1981,2011,2074,2087,2091,2152,2192,2219,2294,2339,2341,2354,2410,2472,2519,2569,2608,2632,2646,2693,2732,2742,2773,2790,2872,2886,3038,3064,3099,3131,3190,3248,3271,3285,3309,3319,3341,3376,3395,3398,3509,3514,3520,3521,3536,3537,3569,3599,3633,3661,3714,3728]}
JSON
python3 -B "$S/tools/extract_batch.py" --prs-file /tmp/work/part.json --part P1 --out /tmp/work
python3 -B - "$O/rows_pass2.jsonl" <<'PY'
import json
import subprocess
import sys
from pathlib import Path

def have(sha):
    return subprocess.run(
        ['git', 'cat-file', '-e', f'{sha}^{{commit}}'], capture_output=True
    ).returncode == 0


rows = [json.loads(line) for line in Path(sys.argv[1]).read_text().splitlines()]
skeleton = [
    json.loads(line)
    for line in Path('/tmp/work/P1_skeleton.jsonl').read_text().splitlines()
]
assert [row['pr'] for row in rows] == [row['pr'] for row in skeleton]
missing = [row for row in skeleton if not have(row['head_sha'])]
if missing:
    refs = [f"+refs/pull/{row['pr']}/head:refs/pr/{row['pr']}" for row in missing]
    subprocess.run(['git', 'fetch', '--no-tags', 'origin', *refs], check=False)
    for row in missing:
        if not have(row['head_sha']):
            subprocess.run(['git', 'fetch', '--no-tags', 'origin', row['head_sha']], check=True)

for row in rows:
    assert row['pass'] == 2 and row['classified_by'] == 'K02-P1/codex-blind-2'
    for ev in row['evidence']:
        lines = subprocess.check_output(
            ['git', 'show', f"{row['head_sha']}:{ev['path']}"]
        ).split(b'\n')
        assert 1 <= ev['line'] <= len(lines), (row['pr'], ev)
        assert ev['quote'].encode('utf-8') in lines[ev['line'] - 1], (row['pr'], ev)
        assert len(ev['quote'].split()) <= 25, (row['pr'], ev)
PY
python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
  --prs-file /tmp/work/part.json --part P1 --repo . --strict "$O/rows_pass2.jsonl"
(cd "$O" && sha256sum -c SHA256SUMS)
```

The expected validator result is 108 rows, 0 errors, and 0 warnings. The
manifest covers the other three files in the deliverable directory.
