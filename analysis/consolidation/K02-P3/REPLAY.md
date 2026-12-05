# Recheck the frozen P3 ledger

Run this block from the repository root of a clean checkout containing the K02-P3 deliverables. It reconstructs the exact assignment, extracts the frozen evidence index, obtains missing assigned historical heads, validates the rows and checks the release hashes. Review judgments are recorded in `rows_pass2.jsonl` and `README.md`.

```bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
SEED=0edeb6280e93a646435948b27e6ac60c786fc49a
S=analysis/consolidation/_seed
OUT=analysis/consolidation/K02-P3
WORK=$(mktemp -d)
trap 'rm -rf -- "$WORK"' EXIT

if ! git rev-parse --verify --quiet refs/tags/consolidation-seed >/dev/null; then
  git fetch --no-tags origin refs/tags/consolidation-seed:refs/tags/consolidation-seed
fi
test "$(git rev-parse 'refs/tags/consolidation-seed^{commit}')" = "$SEED"
git merge-base --is-ancestor "$SEED" HEAD
git diff --quiet "$SEED" -- "$S"

cat >"$WORK/part.json" <<'JSON'
{"P3":[14,51,66,68,110,166,208,213,256,263,303,321,327,439,441,524,552,553,632,736,750,761,852,853,855,899,925,1034,1035,1121,1172,1235,1250,1285,1310,1359,1390,1484,1510,1540,1548,1562,1588,1611,1664,1688,1692,1753,1771,1783,1811,1845,1877,1886,1934,1990,2007,2048,2059,2111,2117,2194,2202,2229,2258,2276,2297,2311,2336,2364,2407,2414,2453,2465,2556,2605,2651,2704,2738,2752,2784,2805,2823,2824,2825,2972,2983,3054,3125,3138,3153,3164,3227,3259,3276,3366,3383,3424,3447,3457,3481,3517,3540,3554,3570,3660,3678,3713]}
JSON
python3 "$S/tools/extract_batch.py" --prs-file "$WORK/part.json" --part P3 --out "$WORK"
python3 - "$WORK/P3_skeleton.jsonl" >"$WORK/heads" <<'PY'
import json
import sys

with open(sys.argv[1], encoding="utf-8") as skeleton:
    for line in skeleton:
        row = json.loads(line)
        print(row["pr"], row["head_sha"])
PY

while read -r pr sha; do
  if ! git cat-file -e "${sha}^{commit}" 2>/dev/null; then
    git fetch --no-tags --no-write-fetch-head origin "+refs/pull/$pr/head:refs/pr/$pr" || true
    if ! git cat-file -e "${sha}^{commit}" 2>/dev/null; then
      git fetch --no-tags --no-write-fetch-head origin "$sha"
    fi
  fi
  git cat-file -e "${sha}^{commit}"
done <"$WORK/heads"

python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
  --prs-file "$WORK/part.json" --part P3 --repo . --strict "$OUT/rows_pass2.jsonl"
(cd "$OUT" && sha256sum -c SHA256SUMS)
```

Expected validator result is 108 rows, 0 errors, and 0 warnings. The three manifest entries cover the payload files. A particular quotation can also be matched directly to its numbered line with `git show "$head_sha:$path" | nl -ba`.
