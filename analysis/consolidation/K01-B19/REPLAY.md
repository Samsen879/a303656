# B19 复验

在含本任务提交的干净 checkout 根目录运行以下命令。代码块从 `origin` 取回校验引文所需的冻结 PR heads。如广告中的 head 已变动，则按冻结 SHA 取回。所有历史材料只作为文本读取。要求 Bash、Git、Python 3 和 `sha256sum`。

```sh
set -euo pipefail

S=analysis/consolidation/_seed
D=analysis/consolidation/K01-B19
(
    cd "$D"
    sha256sum -c SHA256SUMS
)

while read -r pr sha; do
    if git cat-file -e "$sha^{commit}" 2>/dev/null; then
        continue
    fi
    git fetch --no-tags origin "+refs/pull/$pr/head:refs/pr/$pr" || git fetch --no-tags origin "$sha"
    if ! git cat-file -e "$sha^{commit}" 2>/dev/null; then
        git fetch --no-tags origin "$sha"
        git cat-file -e "$sha^{commit}"
    fi
done <<'FROZEN_HEADS'
2282 b373e90f46245e522a50d16955f1ae6e82d16c9a
2474 0cc54cdb7312a7c9ff23b0b9f94bba8b72f9ea0e
2477 5cc164b05508ce528e9723491555baa701a339e2
2489 b3e103e501cbd9cc1f19b52404ffbacfab5e2bc7
2493 07f67bece5b210a1037cfe9c819110499e17f87b
2496 5e299780620c744af1fdc9013562a4e40df5369a
2499 1740be5f81c5ea919a38d8b7611e7f93dc769c1f
2501 7e1b72ddaadb5a64f06d3d8aca61e39e89136757
2503 945a163158e489fcd1229d18f54ef221d6c855ac
2506 0ccb828540eb1e85cedc6cf26369148d2f00d094
2511 7544befb79f8f4c97488541fe8d2d77f41e7905f
2513 2a320f2b034cd5f30667d7f7943558bd0e5ff5eb
2517 6f795b6412e3be63c93c9f4d820c5c4f58e561f1
2518 547768fb3356c58cc5a501cda27ab31e6f5e8b53
2521 f66263a4b7ee8ac8e23f636e8d57935fe1df19e4
2524 0af85b722b1eac34c04fef5a048cc684b9787caf
2527 ac606a9cb6eb40448b0bdc312c65a8e908291bdd
2532 be7c103c537715266c8b89f3a8534f18f49f7c6c
2537 78d8be9484ffe0356a009d251a7aef6377ae15f9
2544 4f3862b71e3b85a3b34a63da11623f4a19aca651
2564 86c81807287d733f8674ce4cd77e1a486846dd1a
2572 a5e42aaea543c3f60ce631fd156bfad92eccd244
2594 4e5a99771d7a782c6bed7683ef6dba7b910a1f7d
2612 825afd3ff6a694d90c60331a2d0895161dcc7d59
2633 d20c874d0ff51a23ba8d16e10b05dcbed198045b
2635 34ea08ae7b52d6a59bcfbb0900fffca5cebb4edb
2647 797ad680a87079b4e990dc626afd9b59d29b52ab
2669 16d73dcd852df4c1f3e426282439e6ebf032f69c
2685 6d340eb41fcb9b970efa89df73203bbc35acbc58
2691 34e9a45740dab59c18303239e30d568f2b555aa5
2700 67392b03c35e91d5f3cbad8f2707ef8eadd3134c
FROZEN_HEADS

PYTHONDONTWRITEBYTECODE=1 python3 "$S/tools/validate_ledger.py" \
    --seed "$S/seed/ledger_seed.jsonl.xz" \
    --digests "$S/seed/digests.jsonl.xz" \
    --batches "$S/seed/batches.json" --batch B19 \
    --repo . --strict "$D/rows.jsonl"
```

预期结果为 126 条记录，0 errors、0 warnings。`SHA256SUMS` 包含 `README.md`、`REPLAY.md` 和 `rows.jsonl` 的相对路径校验和。
