# K01-B26 复验

在包含本任务四件产物的干净 checkout 的仓库根目录执行。冻结 seed 为
`0edeb6280e93a646435948b27e6ac60c786fc49a`。三个 PR 的引文超出 digest 的截取范围，validator 需要对应冻结 Git 对象。以下核对固定 SHA，避免把移动的 PR head 当作证据。

```bash
set -eu
S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B26
SEED_COMMIT=0edeb6280e93a646435948b27e6ac60c786fc49a

git cat-file -e "${SEED_COMMIT}^{commit}"
git diff --exit-code "$SEED_COMMIT" HEAD -- "$S"

b26_head() {
    if ! git cat-file -e "$2^{commit}" 2>/dev/null; then
        if ! git fetch --no-tags origin "+refs/pull/$1/head:refs/pr/$1" ||
            ! git cat-file -e "$2^{commit}" 2>/dev/null; then
            git fetch --no-tags origin "$2"
        fi
    fi
    git cat-file -e "$2^{commit}"
}

b26_head 150 94c1031cbc09270cbed869763f3997a6d463cc61
b26_head 306 2ab434dd8cec99577ad8865dd6f40fa614944a7d
b26_head 394 3f386ac28145f1f79182029b25ce48c0057cb578

python3 -B "$S/tools/validate_ledger.py" \
    --strict --seed "$S/seed/ledger_seed.jsonl.xz" \
    --digests "$S/seed/digests.jsonl.xz" \
    --batches "$S/seed/batches.json" --batch B26 --repo . "$B/rows.jsonl"

(cd "$B" && sha256sum --check --strict SHA256SUMS)
```

期望输出 94 行、0 errors、0 warnings，三项文件校验均为 `OK`。`SHA256SUMS` 记录其余三个文件的 SHA-256。

如需重取本批的只读 digest 和空白 skeleton，可在仓库根目录另行运行：

```bash
S=analysis/consolidation/_seed
B26_WORK=$(mktemp -d /tmp/consolidation-B26.XXXXXX)
python3 -B "$S/tools/extract_batch.py" --batch B26 --out "$B26_WORK"
```
