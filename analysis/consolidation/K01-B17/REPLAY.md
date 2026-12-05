# K01-B17 复验

在仓库根目录运行以下命令。checkout 需包含本任务文件、冻结的 `_seed` 目录，以及指向 Samsen879/a303656 的 `origin`。十个 PR 的引文需要读取冻结的 head 文件，其余引文由 seed digests 核验。

```sh
set -eu

git fetch --no-tags origin refs/tags/consolidation-seed:refs/tags/consolidation-seed
test "$(git rev-parse 'consolidation-seed^{commit}')" = 0edeb6280e93a646435948b27e6ac60c786fc49a
git diff --quiet consolidation-seed HEAD -- analysis/consolidation/_seed

while read -r pr sha; do
  git cat-file -e "$sha^{commit}" 2>/dev/null ||
    git fetch --no-tags origin "+refs/pull/$pr/head:refs/pr/$pr"
  git cat-file -e "$sha^{commit}" 2>/dev/null ||
    git fetch --no-tags origin "$sha"
  git cat-file -e "$sha^{commit}"
done <<'B17_QUOTE_HEADS'
2070 67a06ab778ef69ccecd09a57b05ce02700ea4e08
2074 7857dc92e8b6db7365f52d08a91048d789f37dd2
2078 bf74b09de9e8aab581c5278e959595b8ab17854f
2082 8453b1a8628192469571c00fc81a019cee24efb7
2137 0d7b500bc26b6bd5dc51d258a8d1aa6817b26ba3
2283 8310f7120f25ad692a3c5f3cf4ef4314e45ec67b
2466 307bbd701387496aa770bca16444048a66396230
2479 201bc274370f8e170f714b2a7bf677d70c39fce4
2482 061d6fa9b7daa7d2c044ad7f30ebdeddadfd8775
2484 19f037ed6abe79c5e6474651e8647e4ce1ec3558
B17_QUOTE_HEADS

B17_SEED=analysis/consolidation/_seed
B17_TASK=analysis/consolidation/K01-B17
python3 -B "$B17_SEED/tools/validate_ledger.py" \
  --seed "$B17_SEED/seed/ledger_seed.jsonl.xz" \
  --digests "$B17_SEED/seed/digests.jsonl.xz" \
  --batches "$B17_SEED/seed/batches.json" \
  --batch B17 --repo . --strict "$B17_TASK/rows.jsonl"
(cd "$B17_TASK" && sha256sum -c SHA256SUMS)
```

预期为 131 条、0 errors、0 warnings，三项文件哈希均通过。
