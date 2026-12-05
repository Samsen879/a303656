# K01-B40 复查

在同时包含冻结种子和本批四件产物的干净 checkout 中，从仓库根目录执行下列命令。引用超出 digest 的 PR 按冻结 head 读取。已有对应 Git 对象时直接使用，PR ref 移动时按冻结 SHA 获取。

```bash
set -eu
export PYTHONDONTWRITEBYTECODE=1
S=analysis/consolidation/_seed
out=analysis/consolidation/K01-B40
seed_commit=0edeb6280e93a646435948b27e6ac60c786fc49a
if ! git cat-file -e "$seed_commit^{commit}" 2>/dev/null; then
    git fetch --no-tags origin refs/tags/consolidation-seed
fi
git diff --exit-code "$seed_commit" -- "$S"

while read -r pr sha; do
    if ! git cat-file -e "$sha^{commit}" 2>/dev/null; then
        if ! git fetch --no-tags origin "+refs/pull/$pr/head:refs/pr/$pr" ||
            [ "$(git rev-parse "refs/pr/$pr")" != "$sha" ]; then
            git fetch --no-tags origin "+$sha:refs/pr/$pr"
        fi
        git cat-file -e "$sha^{commit}"
    fi
done <<'HEADS'
52 10d9b86b5183aac65e4755d439ea018a17fa00f5
56 d9da25e4b6545cd3cc907ccfd893fbbab7808433
61 ae4af9e002979234ef86968751b194e7ed26ed5f
1391 33e0d2bc2cc35357dfa8f37461deea93e9f42118
1428 0f6440572c8a834cbbd6e7e467f686a360ae8d28
2173 2f732c8c3af8bee10669599954a763a04a1de59d
2185 19ecea6ed4889adaa445ea0673fd0c3b9ccd9f6b
2191 591bcb4bf0dfac08155fc1699c83f5404c243075
3491 bb9e5da3498a5ed970661d0c88dd3c8cf520549b
HEADS

python3 "$S/tools/validate_ledger.py" --seed "$S/seed/ledger_seed.jsonl.xz" \
    --digests "$S/seed/digests.jsonl.xz" --batches "$S/seed/batches.json" \
    --batch B40 --repo . --strict "$out/rows.jsonl"
(cd "$out" && sha256sum --check SHA256SUMS)
```

预期为 69 行、0 errors、0 warnings 和 3 项文件哈希通过。`SHA256SUMS` 记录其余三件产物的相对路径。
