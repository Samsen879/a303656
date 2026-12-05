# K03a 复验

在包含 K03a 提交的干净 checkout 根目录执行。以下命令核对冻结输入，必要时从仓库的 GitHub `origin` 按完整 commit SHA 只读 fetch。Python 3.12.14 生成本次交付。重建文件写入临时目录，逐个与提交内容比较。

`off_digest_sources.json` 逐项记录 PR、冻结 head、文件路径、Git blob OID、原始字节 SHA-256 和证据行号。取证使用 Git 对象，不执行 PR 文本。若 GitHub 停止提供某个对象，fresh replay 会失败，已有完整对象的 checkout 仍可按同一清单核对。

```bash
set -euo pipefail
export LC_ALL=C.UTF-8
export GIT_NO_REPLACE_OBJECTS=1
export GIT_TERMINAL_PROMPT=0
cd "$(git rev-parse --show-toplevel)"

C=analysis/consolidation
S=$C/_seed
O=$C/K03a
SEED=$S/seed/ledger_seed.jsonl.xz
DIG=$S/seed/digests.jsonl.xz
base=5cfac47f3b4ca2f1bb84d39eb129c96f71a80fec
seed_commit=0edeb6280e93a646435948b27e6ac60c786fc49a

git merge-base --is-ancestor "$base" HEAD
git merge-base --is-ancestor "$seed_commit" "$base"
git diff --quiet "$seed_commit" "$base" -- "$S"
git diff --exit-code "$base" -- "$S" ":(glob)$C/K01-*/**"
(cd "$S" && sha256sum --status -c SHA256SUMS)
for batch in "$C"/K01-B*; do
  (cd "$batch" && sha256sum --status -c SHA256SUMS)
done
(cd "$O" && sha256sum -c SHA256SUMS)

mapfile -t heads < <(
  python3 -B -c 'import json, sys; print(*sorted({r["head_sha"] for r in json.load(sys.stdin)}), sep="\n")' \
    < "$O/off_digest_sources.json"
)
missing=()
for head in "${heads[@]}"; do
  if ! git cat-file -e "$head^{commit}" 2>/dev/null; then
    missing+=("$head")
  fi
done
if (("${#missing[@]}")); then
  git fetch --no-tags --no-write-fetch-head origin "${missing[@]}"
fi

tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
python3 -B "$S/tools/merge_batches.py" --seed "$SEED" --out-dir "$tmp" "$C/K01-*/rows.jsonl"
validator=(python3 -B "$S/tools/validate_ledger.py" --seed "$SEED" --digests "$DIG" --full --repo .)
"${validator[@]}" --json "$tmp/validation.json" "$tmp/ledger.jsonl" > "$tmp/validation.log"
tail -1 "$tmp/validation.log"

strict_rc=0
"${validator[@]}" --strict --json "$tmp/strict.json" "$tmp/ledger.jsonl" > "$tmp/strict.log" || strict_rc=$?
test "$strict_rc" -eq 1
cmp "$tmp/strict.json" "$tmp/validation.json"
python3 -B - "$tmp/validation.json" <<'PY'
import json
import re
import sys

with open(sys.argv[1], encoding='utf-8') as stream:
    report = json.load(stream)
assert report['summary']['rows'] == 3734
assert report['errors'] == []
assert len(report['warnings']) == 142
assert all(re.fullmatch(r'spine #\d+ depends on SUPPORTING #\d+ \(promote or justify in notes\)', w)
           for w in report['warnings'])
PY

python3 -B "$S/tools/sample_crosscheck.py" "$tmp/ledger.jsonl" \
  --parts 0 --rate 0.08 --seed 20261205 --out "$tmp/crosscheck_parts.json"
python3 -B "$O/audit.py" "$tmp"
for name in ledger.jsonl ledger.csv STATS.md stats.json validation.json remainders.json \
  xsup_candidates.md crosscheck_parts.json off_digest_sources.json audit.json; do
  cmp "$tmp/$name" "$O/$name"
done
```
