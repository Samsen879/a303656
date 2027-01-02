# 2027-01-02 独立 AI 审阅记录

本目录收录两份独立 Claude 对话在 2027-01-02 完成的审阅，以及复核用脚本。两份都是 AI 审阅，**未经人工审阅**。它们只是审阅意见，不改变仓库里任何冻结结论，也没有改动被审原稿。

- 被审基线：main `44587dcd18dfbae079c005c22dd9b69977f4c91b`。两次审阅都只读仓库。
- 文件完整性：[SHA256SUMS](SHA256SUMS)。在本目录下执行 `sha256sum -c SHA256SUMS` 核对。

## 文件

|文件|内容|结论摘要|
|---|---|---|
|[REVIEW_WALL_WD3.md](REVIEW_WALL_WD3.md)|逐行复核 WALL 的 B(2) 相对障碍（MODEL §§1–6，P-WALL-08、09），以及 WD3 的亏空论证、等价归约和 (41)（P-WD3-01–02、07–10、21、26–27）|全部 ACCEPT，未发现 ERROR。需修改的主要是 wall REPORT §1 标题句的措辞（它合并了 P-WALL-09、64、70），另有一处写法缺口：MODEL §2 应把 P195 (P7) 对任意单位类的推广单列为引理 P195′。详见该文 §1|
|[LITERATURE_REVIEW.md](LITERATURE_REVIEW.md)|联网文献调研：A303656 及同类问题的已有结果、三条缺口 G1–G3 的独立陈述与最接近的文献、旧 UNVERIFIED 引用的补核|所查范围内，未见 A303656 或"两平方加两个不同固定底数的幂"的 almost-all 结论。G1 在 GRH 下可由文献推出；G2 可由 MSS 型猜想或更弱的 SO_δ 推出；G3 看来需要 GRH 之外的输入|
|[review_wall_wd3_scripts/](review_wall_wd3_scripts/)|REVIEW_WALL_WD3 的 13 个独立检查脚本（未复用原作者代码）、原始输出和一键重放脚本 `run_all.sh`|见下节重放记录|

## 重放记录

依赖 Python 3 以及 numpy、sympy（含 mpmath）、networkx。在 `review_wall_wd3_scripts/` 下执行 `bash run_all.sh`，全程约 3–4 分钟。

2027-01-02 整理本目录时，在另一环境（Python 3.13.18、numpy 2.5.3、sympy 1.14.0、networkx 3.7）以隔离模式（`python3 -I`）重跑了全部 13 个脚本。每个脚本的输出都与 `outputs/` 中的记录逐字节一致，全部 PASS。这些只是有限范围内的检查，用来核对定义、计数和不等式，不代表渐近参数已经达到，也不替代证明。

## 整理时的补充核对

- **Brun–Titchmarsh。** REVIEW_WALL_WD3 §2 B.2 (6) 行凭记忆写了 Montgomery–Vaughan 的版本。已核出处：H. L. Montgomery, R. C. Vaughan, *The large sieve*, Mathematika 20 (1973) 119–134，DOI 10.1112/S0025579300004708。对一切 $k<x$，$\pi(x;k,l)\le 2x/(\varphi(k)\log(x/k))$。
- **Zenodo 10.5281/zenodo.24707894。** LITERATURE_REVIEW §4 未能读取。已读记录页：Yi Yu（New York University），2026-12-01，*Sun's Two-Squares Conjecture (OEIS A303656): Positive-Density Multiplicity in Exponent Rectangles*。它声称正比例的整数有许多 $3^c+5^d$ 型表示，写明完整猜想仍开放，并注明内容由 AI 流水线生成、未经人工同行评审。属于正比例型结果，不是 almost-all。另一条 Zenodo 24698244 因抓取服务限流，仍未读到。
- **Corvaja–Zannier (2013)。** LITERATURE_REVIEW §5 指出，wall SOURCES §3 的编号应为 Corollary 2，常数也与转录不同。经查，该行在 wall SOURCES 中只作线索，注明"本轮使用仓库的三角形支撑自证界"，WALL 的证明没有用到这个界。

## 使用说明

- 两份报告建议的措辞和引用更正，请按报告原文使用，并注明"经 AI 独立复核，未经人工审阅"。
- 报告中标为 UNVERIFIED、CANNOT-CHECK 或"建议人工对照原页"的内容，不应作为证明依据。
