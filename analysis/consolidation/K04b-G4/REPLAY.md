# K04b-G4 重查

从含有本交付的干净 checkout 的仓库根目录执行。历史文件从 ledger 的完整 `head_sha` 读取，重查不会执行历史 PR 中的程序。

```sh
git cat-file -e 0d2986aa7aeba37d9f40a87f31aae860998838cc^{commit}
git show 0d2986aa7aeba37d9f40a87f31aae860998838cc:analysis/consolidation/K03c/ledger.jsonl |
  sha256sum
(cd analysis/consolidation/K04b-G4 && sha256sum -c SHA256SUMS)
python3 analysis/consolidation/K04b-G4/recheck.py --sources --frontiers
```

如果是 shallow checkout 且本地缺少授权 commit，可执行以下命令获取该 commit，再从上一组命令开始。

```sh
git fetch --no-tags --depth=1 https://github.com/Samsen879/a303656.git 0d2986aa7aeba37d9f40a87f31aae860998838cc
```

预期 ledger SHA-256 为 `33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c`。校验和覆盖除自身之外的七个交付文件。

重查程序从固定 commit 读取 ledger 和 seed digests，核对首末 PR、分类计数、frontier 数量及最近五条、引文长度与其 ledger 字段，以及所有链接和文件清单的 head/path。`--sources` 从完整 SHA 重新读取 66 份主文档，核对原始字节 SHA-256 及 29 条引文所在行。`--frontiers` 列出完整 frontier 和 ledger 已标记的 defect PR 号。已有 git objects 时可省略 `--sources` 做离线核对。原 PR 的证明、外部依赖与数学脚本执行不属于此重查。 [SOURCES.json](SOURCES.json)

| 路线 | Ledger | Frontier | 引用主文档 | 逐字引文 |
| --- | ---: | ---: | ---: | ---: |
| PADIC_LIFTS | 240 | 238 | 27 | 10 |
| BOOLEAN_SIEVE | 295 | 295 | 21 | 10 |
| ALGEBRAIC | 251 | 249 | 18 | 9 |

`--sources` 成功时最后一行是 `K04b-G4 checks passed.`。
