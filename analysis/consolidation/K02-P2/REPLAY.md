# Replay

Run from the repository root of a clean checkout containing these deliverables. The frozen seed commit is `0edeb6280e93a646435948b27e6ac60c786fc49a`. This reconstructs the assigned list and skeleton, fetches only the selected historical heads, checks the immutable seed fields and quotes, and verifies the three payload hashes. The semantic classifications in `rows_pass2.jsonl` are human-readable judgments.

```bash
set -eu
export PYTHONDONTWRITEBYTECODE=1
S=analysis/consolidation/_seed
D=analysis/consolidation/K02-P2
mkdir -p /tmp/work
cat > /tmp/work/part.json <<'JSON'
{"P2":[9,38,45,108,143,206,241,246,290,326,373,406,488,503,515,522,539,545,623,662,665,795,812,822,969,983,1064,1069,1168,1192,1246,1273,1330,1339,1345,1391,1400,1475,1500,1526,1529,1573,1584,1629,1630,1684,1686,1745,1765,1776,1802,1838,1858,1897,1919,2003,2028,2056,2078,2097,2098,2156,2166,2200,2212,2213,2269,2284,2286,2305,2358,2419,2451,2529,2600,2603,2633,2670,2676,2709,2748,2753,2783,2792,2885,2954,3000,3077,3110,3118,3149,3195,3255,3275,3350,3355,3360,3402,3431,3432,3434,3523,3544,3550,3588,3622,3694,3737]}
JSON

python3 "$S/tools/extract_batch.py" --prs-file /tmp/work/part.json --part P2 --out /tmp/work
python3 - <<'PY'
import json
import subprocess
from pathlib import Path

rows = [
    json.loads(line)
    for line in Path('/tmp/work/P2_skeleton.jsonl').read_text(encoding='utf-8').splitlines()
]
refspecs = [f'+refs/pull/{row["pr"]}/head:refs/pr/{row["pr"]}' for row in rows]
subprocess.run(
    ['git', '-c', 'fetch.prune=false', 'fetch', '--no-tags', 'origin', *refspecs],
    check=True,
)
for row in rows:
    sha = row['head_sha']
    if subprocess.run(['git', 'cat-file', '-e', sha + '^{commit}']).returncode:
        subprocess.run(['git', 'fetch', '--no-tags', 'origin', sha], check=True)
        subprocess.run(['git', 'cat-file', '-e', sha + '^{commit}'], check=True)
PY

python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
  --prs-file /tmp/work/part.json --part P2 --repo . --strict "$D/rows_pass2.jsonl"
(cd "$D" && sha256sum -c SHA256SUMS)
```

Expected validator output has 108 rows, 0 errors, and 0 warnings.
