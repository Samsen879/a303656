# K05 · A303656 quantitative chain premise map

以种子 SHA `0edeb6280e93a646435948b27e6ac60c786fc49a` 为基准，登记 7 个版本的最终不等式、证明位置及精确 reassembly。另检查 #3725 X5 的 4 条源复算，并定位先前依赖。共固定 33 个 source heads，保存 40 条逐字引文和 145 个 proof locations，涵盖 31 条 analytic premises、6 条 finite certificate 和 3 条 numeric assembly 记录。

- [PREMISE_MAP.md](PREMISE_MAP.md) 总览、权重和固定来源。共 31 个 term keys，20 个发表数值逐一匹配。
- [W3_packet.md](W3_packet.md) 可直接提交审阅的 UTF-8 材料，带排序、逐字陈述和 pinned proof locations。
- [premises.json](premises.json) 包含公式、来源和验证目标。[inputs.json](inputs.json) 保存冻结的精确输入。
- [assemble.py](assemble.py) 用整数和 `Fraction` 复算。 [REPLAY.md](REPLAY.md) 列出命令、源程序重跑和官方 ledger validator 的原始结果。

## 核验范围

- #166 的 665 ppm 是固定相位的局部 terminal zero bound。#238 的 228 ppm、#327 的 226.437 ppm、#1529 的 224.202027299178 ppm 和 #2056 的 224.201827084073 ppm 是实际整数全窗的 limsup 上界。
- #1592 为 #2056 提供 216 个原始切片分数，且本身有独立 finite-window bound。#2091 使用 #2060 joint head 在所有实数 `X ≥ 2^(2^117)` 上得到严格全窗上界 224.202311948323 ppm。原 #2056/#2057 head 的备用门为 `X ≥ 2^(2^118)` 与 224.202356135645 ppm。
- 非线性包络的 share 用冻结分母按系数分摊，支持比较原证书内部的量级。相邻的 proof dependencies 可以支撑同一付款。
- 外部 theorem 的假设、常数与 uniformity 留给 W3 核对。#1529 全量沿用源 binary64 向外舍入，另有 108 个 exact controls。#2056 独立审计报告核对过 support/variance gate，固定包中只有该门的说明和回执。X5 及本次重跑检查了 mod-43 minima、切片字节及物理计数。

```text
=== TASK CARD ===
Task: K05 — W3 的 quantitative premise map。
Result (one sentence): 完成 7 个版本的 premise map，20 个发表上界全部精确匹配，并生成按权重排序的 W3 packet。
Exact scope (which PRs or files, how many): #166、#238、#327、#1529、#1592、#2056、#2091，及 #3725 X5；33 个固定 head，40 条逐字 premise，145 个 proof locations，31 个 term keys。
Validator result (errors / warnings): K05 0 errors / 0 quote warnings；seed ledger validator 0 errors / 0 warnings（本任务 0 ledger rows）。
Mismatches / failures / UNKNOWN items: 0 数值不符。外部定理适用性待 W3；#2056 support/variance gate 的独立完整枚举代码未随固定头提交。
How to verify (one command): python3 -I -B analysis/consolidation/K05/assemble.py --check-quotes .
Out-of-scope leads (at most 3 lines): 无。
=== END CARD ===
```
