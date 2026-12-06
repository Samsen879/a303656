# Replay K04

在包含本目录的干净仓库 checkout 的根目录运行。需要 Git、Python 3.10 或更新版本、`sha256sum`，以及可从 `origin` 获取 Git 对象的权限。

```sh
git cat-file -t 0d2986aa7aeba37d9f40a87f31aae860998838cc
python3 analysis/consolidation/K04/replay_k04.py --fetch --check
(cd analysis/consolidation/K04 && sha256sum -c SHA256SUMS)
```

`--fetch` 只在本地缺少对象时使用 `git fetch --stdin` 获取 SHA 精确固定的 commit，并将获取的对象保存在本地 `refs/k04/source/`。输入通过固定 integration commit 的 Git blobs 读取，三份数据须通过固定的 SHA-256。Python 会调用冻结的 `validate_ledger.py --strict` 和 `build_spine_graph.py`，对 ledger PR 边作独立拓扑排序，重算两案的路径与 blob 字节，逐字核对引用，最后逐字节比较 9 个自动生成的交付物。历史 PR 中的 `verify_cmd` 作为数据读取。

要将相同的自动生成文件写入独立目录，运行以下命令。

```sh
k04_replay_dir="$(mktemp -d)"
python3 analysis/consolidation/K04/replay_k04.py --fetch --out-dir "$k04_replay_dir"
printf '%s\n' "$k04_replay_dir"
```

`report_claims.tsv` 保存人工撰写的中文摘要和来源选择。数字选择器引用冻结 ledger 中从零开始的 `evidence` 序号，其余选择器给出 Git 路径和从 1 开始的行号。`quote_sources.jsonl` 保存已核对的原文、Git blob 和精确 commit。`SHA256SUMS` 覆盖清单自身以外的全部 K04 文件。
