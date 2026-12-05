# 复验 K01-B21

在含本任务四件产物的干净仓库根目录执行下列命令。冻结 seed 为
`0edeb6280e93a646435948b27e6ac60c786fc49a`。#3240 的 claim 文本及 #3334 的较大 coset 量词超出 digest，校验器需读取相应冻结 head 的原文。已取得两个对象时可离线执行。

```sh
set -eu
S=analysis/consolidation/_seed
D=analysis/consolidation/K01-B21
test "$(git rev-parse --verify 0edeb6280e93a646435948b27e6ac60c786fc49a^{commit})" = 0edeb6280e93a646435948b27e6ac60c786fc49a
git diff --exit-code 0edeb6280e93a646435948b27e6ac60c786fc49a -- "$S"
ensure_pr_head() {
  git cat-file -e "$2^{commit}" 2>/dev/null ||
    git fetch --no-tags origin "+refs/pull/$1/head:refs/pr/$1"
  git cat-file -e "$2^{commit}" 2>/dev/null ||
    git fetch --no-tags origin "$2"
  git cat-file -e "$2^{commit}"
}
ensure_pr_head 3240 b64865d10bf01cd48050417559159978c7085179
ensure_pr_head 3334 a46ce6e35d304fe6fa76288665bd991d3c19202a
python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" \
  --batch B21 --repo . --strict "$D/rows.jsonl"
(cd "$D" && sha256sum -c SHA256SUMS)
```

验证器应报告 `126` rows、`0` errors 和 `0` warnings，SHA-256 校验应通过全部三个内容文件。
