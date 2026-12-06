# A303656 归档合并报告

- 已由 GitHub 核实合并的原始 PR：3659。
- 跳过：8。
- 路径重叠：4。
- 本报告 PR 创建前 GitHub 开放 PR：9。
- A303656 仍为 **UNRESOLVED**。

## 按原因跳过
- 压缩包嵌套超过扫描深度（`maximum_archive_depth`）：1
- 改动涉及 analysis/ 之外（`outside_analysis`）：5
- 本地隐私扫描超出 CI 的时间预算（`privacy_scan_exceeds_ci_timeout`）：2

## 批次

- #3798 · pilot · `e83962aace059b3a08ae62b92471b2947725df1a` · CI success（运行 47670941509）
- #3800 · batch-01 · `adbaeba48e0ebcf91bc9038505dd0d4c5f694a0f` · CI success（运行 47674288416）
- #3801 · batch-02 · `a075eb84cdb5b80aedc164e61ef5699c934d641c` · CI success（运行 47678004711）
- #3802 · batch-03 · `043b449aae5d092b53e56692d687e29c91fb2eb5` · CI success（运行 47681433128）
- #3803 · batch-04 · `2b5ed469a1df95a110ce7bc851cf54710cc5b8e2` · CI success（运行 47685064918）
- #3804 · batch-05 · `89f9b14717fd164dda3e15ee10c4b2ebb86afae8` · CI success（运行 47688559552）
- #3806 · batch-06 · `b08b62bce7b2f2824236ed81a2b7013ef7748c29` · CI success（运行 47698000824）
- #3807 · batch-07 · `86e432136f8bea31205a8991a628f5b2c41a3539` · CI success（运行 47701596778）
- #3808 · batch-08 · `1bb6e55e233a87e434639a178068d25fab24d7d2` · CI success（运行 47705381706）
- #3809 · batch-09 · `44b713fa1b73ff3aa009f031344196524b6873a9` · CI success（运行 47709319526）
- #3810 · batch-10 · `e96ee2fd2652165b39197d00c5fd10b10ae713fe` · CI success（运行 47710492772）
- #3811 · wave3-n2a · `f34e425b4025f88c3afef9f550f574409322e8c3` · CI success（运行 47710947685）
- #3812 · wave3 · `8386f954eb835c4438d4c27bd5443bfb96601535` · CI success（运行 47711546119）
- #3813 · consolidation · `7ed355eb22eff67702a232eee7cc65940c772aa8` · CI success（运行 47712276932）

## 未合并的归档尝试

- #3805 · CI cancelled（运行 47693812870）。CI 在 15 分钟预算处取消，仍在运行隐私扫描。已隔离 #2142，改用新分支重试；旧归档 PR 按规则保留 open。

## 核验口径

仅通过 merge commit 归档。原 head 保留在对应目标的历史中；GitHub merged 状态单独核对。仅归档 analysis/，不改写历史或已存在的其他路径。不运行新研究。报告 PR 不计入批次。

被取消的 #3805 本地隐私检查依据 SHA 相同的完整文件树，身份和权威检查对实际候选历史重新执行；该证据没有代替远端 CI。
