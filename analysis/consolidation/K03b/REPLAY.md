# K03b 复验

在包含 K03b 的干净 checkout 根目录运行。使用 Python 3.12.14 生成本次输出。从固定 integration 提交验证输入文件，按冻结 digest 的完整 `head_sha` 补取引文所需的 Git 对象，然后运行冻结 validator。重建产物写入临时目录，逐字节对照提交文件。历史 PR 正文及其命令仅作证据。

```bash
set -euo pipefail
export LC_ALL=C.UTF-8
export GIT_NO_REPLACE_OBJECTS=1
export GIT_TERMINAL_PROMPT=0
cd "$(git rev-parse --show-toplevel)"

C=analysis/consolidation
S=$C/_seed
O=$C/K03b
DIG=$S/seed/digests.jsonl.xz
SEED=$S/seed/ledger_seed.jsonl.xz
base=2bddab104dbc33f01d9dfac3511beef91771b8cc
seed_commit=0edeb6280e93a646435948b27e6ac60c786fc49a

git merge-base --is-ancestor "$base" HEAD
git merge-base --is-ancestor "$seed_commit" "$base"
git diff --exit-code "$seed_commit" "$base" -- "$S"
inputs=("$S" "$C/K03a" "$C"/K02-P{1,2,3,4})
git diff --exit-code "$base" -- "${inputs[@]}"
for input in "${inputs[@]}"; do
  (cd "$input" && sha256sum --status -c SHA256SUMS)
done
(
  cd "$O"
  diff -u <(cut -c67- SHA256SUMS) \
    <(find . -type f ! -path './SHA256SUMS' -printf '%P\n' | LC_ALL=C sort)
  sha256sum -c SHA256SUMS
)

tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
PYTHONPATH="$S/tools" python3 -B - "$DIG" "$C" > "$tmp/required-heads" <<'PY'
import sys
from pathlib import Path

from ledger_lib import check_quote, load_jsonl

digest_file, consolidation = sys.argv[1:]
root = Path(consolidation)
digests = {row['pr']: row for row in load_jsonl(digest_file)}
paths = [root / 'K03a/ledger.jsonl', *sorted(root.glob('K02-*/rows_pass2.jsonl'))]
heads = {
    digests[row['pr']]['head_sha']
    for path in paths
    for row in load_jsonl(str(path))
    if any(check_quote(ev, digests[row['pr']]) for ev in row['evidence'])
}
print(*sorted(heads), sep='\n')
PY
missing=()
while IFS= read -r head; do
  if ! git cat-file -e "$head^{commit}" 2>/dev/null; then
    missing+=("$head")
  fi
done < "$tmp/required-heads"
if ((${#missing[@]})); then
  git -c fetch.prune=false fetch --no-tags --no-write-fetch-head origin "${missing[@]}"
fi

validator=(python3 -B "$S/tools/validate_ledger.py" --seed "$SEED" --digests "$DIG" --repo .)
"${validator[@]}" --full --json "$tmp/validation.json" "$C/K03a/ledger.jsonl" > "$tmp/validation.log"
cmp "$tmp/validation.json" "$C/K03a/validation.json"
tail -1 "$tmp/validation.log"
for part in P1 P2 P3 P4; do
  "${validator[@]}" --strict --prs-file "$C/K03a/crosscheck_parts.json" --part "$part" \
    "$C/K02-$part/rows_pass2.jsonl"
done

python3 -B "$S/tools/agreement.py" "$C/K03a/ledger.jsonl" "$C/K02-*/rows_pass2.jsonl" --out-dir "$tmp"
mkdir -p "$tmp/packets"
python3 -B "$S/tools/make_packets.py" "$tmp/disputes.jsonl" --digests "$DIG" --size 25 --out-dir "$tmp/packets"
python3 -B "$O/audit.py" "$tmp" > "$tmp/agreement-report.md"
sed -n '/^<!-- agreement:start -->$/,/^<!-- agreement:end -->$/{ /^<!-- agreement:/!p; }' "$O/README.md" \
  > "$tmp/readme-agreement.md"
cmp "$tmp/agreement-report.md" "$tmp/readme-agreement.md"
for name in agreement.json disputes.jsonl SUPPORTING_AUDIT.md; do
  cmp "$tmp/$name" "$O/$name"
done
diff -r "$tmp/packets" "$O/packets"
```
