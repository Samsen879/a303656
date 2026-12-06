# K01-B40 · Ledger pass 1

依据 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`），按冻结清单顺序判读 B40 的 69 个 PR。每个 PR 保留原 seed 字段并填写一行语义记录。工作分支基于启动时的 `consolidation/integration`（`a61c4c09abfd234bd49826b9778d5ca9a649ef7e`）。证据取自冻结 digest 或相同的 `head_sha`，包括按完整 SHA 读取的 #1389。严格 ledger validator 返回 0 errors、0 warnings。

| 字段 | 分类计数 |
| --- | --- |
| `status` | `SUPPORTING` 60、`INFRA` 5、`SPINE_CANDIDATE` 3、`SUPERSEDED` 1、`DUPLICATE` 0、`DRIFT` 0、`ABANDONED` 0 |
| `claim_type` | `PROVED` 46、`FINITE` 18、`NONE` 5、`CONDITIONAL` 0、`OBSERVATIONAL` 0、`HEURISTIC` 0、`UNKNOWN` 0 |
| `polarity` | `POSITIVE` 31、`NEGATIVE` 21、`NEUTRAL` 17 |

## SPINE_CANDIDATE

- #45 的 Q* 与 Q-dagger 给出固定复杂度、有连续见证的 rational recursion 的 density-zero 限制，界定这类点态证明架构。
- #55 给出独立的 `EMPTY_D` 至少 17 个惰性素数的下界，且其无 3 时至少 25 个惰性素数的 `NO_BRIDGE` 下界是 #56 的依赖。
- #56 将一般完整 `NO_BRIDGE` 所需支持推进到至少 17 个惰性素数，覆盖全部父整数和 digit。

## K03 跨批替代线索

- #1438 may supersede #1424 的单个原生端点排除。#1424 的 continued-fraction 枚举另有一般结论。
- #1438 may supersede #1429 的单个原生端点排除。#1429 的 modular-root lattice 枚举另有一般结论。
- #2155 may supersede #2147 的有限排除范围。#2155 明示全集包含关系，且精确差分复验仍调用 #2147 的 verifier。
- #2184 may supersede #2120 的 14 个 pinned endpoints 的排除。后者用 27-piece stock，前者用 complete plus29，保留各自的地址与碰撞读数。

批内 #2158 给 #2152 的同一 opposite pair 提供更短的独立 cover，因此标记 #2152 为 `SUPERSEDED`。#56 重用 #55 的无 3 证明并保留其 `EMPTY_D` 下界。#2182 的 all-ratio 定理主要扩展指定的正宽度 support，#2171 的累计切片和 #2178 的固定比率渐近仍各有读数。

## route_proposal

`p-adic evaluation and query complexity` 适用于下列 9 条。它们的对象是一般 integer-valued polynomial lattice 或其 evaluation code。

- #1379 与 #1383 给出 degree (p+1) 的混合半径查询数与等半径 first spill。
- #1389 与 #1391 给出 degree (2p) 的 Smith spectrum 与最优 literal evaluation nodes。
- #1394 与 #1397 给出固定查询的距离判据与鲁棒最小值。
- #1399、#1401 与 #1404 给出 adaptive query 代价，其中 #1401 的 ternary minimax 来自有限决策树搜索。

## 边界判读与证据问题

- #46 找到首个 `L5,3` 失败，两个整数均有表示，因此是方法反例。#51 是不扩窗的 exact replay，字面两门留下 2 条，原参考称 47 条，因此 #51 的完整复跑预期以 exit 2 记录这项差异。#52 的另一种 `lambda` gate 也留下 47 条，但 digit 分布为 `[21,5,7,12,2]`，原参考为 `[32,4,1,4,6]`。原代码与完整清单未找到，差异原因仍是 `NOT_ESTABLISHED`。#52 的新充分门为正向结果，非正 margin 保持 `UNKNOWN`。#53 的人工删位量化门的敏感性，保留桥仍可能同时得到 `UNKNOWN`。
- #54 与 #55 的原研究压缩包无法逐字节复跑，PR 用重新生成的 exact certificates 核验各自的下界。#54 的有限窗口对照和整数 checker 各有范围。#56 的旧 W1 平方 fixture 亦不可得。新构造显示 16 个惰性素数可覆盖 W1 的 107 个标签，实际仍有 (0	o0) 桥。#54–#56 缩小的是完整潜在反例证书的支持范围，palette survivor 的平方状态及最小支持能否达到仍未决。
- #60 与 #61 是 #57 的 scoped extractions。#60 的 base-3 降精度依赖 (cge v_3(M))，#61 的 denominator 可达性依赖两端已有真范数。#61 还给出普通相邻指数转移的局部失败。#1424、#1429 与 #1442 归入 Pell 路线，主结论是完整种子枚举或精确提升归约，具体原生排除各有固定窗口或端点。
- #1425 的主结论是 CRT 有限面板正生存，另有删去 lopsided LLL 依赖边的反例。#1428 的 greedy deletion 决定 ordered-load certificate 是否存在。exact contraction 反控和正密度残余说明两种推论的限制。#1740 的复验纳入了先前遗漏的合法同侧 W17 分支，排除限于 C=1 whole-block construction。
- #2152、#2158、#2162 与 #2176 的排除针对寻找 literal bridge 的方法。#2168 与 #2172 的 persistent fibres 反驳指定 period 的 cover。#2172 印出的两个十进制根无法通过平方核对，#2192 用 CRT 重建正确根并确认四个 fibre 的子类计数 `0,0,2,2`。#2180 与 #2188 的主结论是给定 tuple 的归约，#2183 给有效指数界。#2191 说明四个已知乘子素数的联合局部门不足以关闭一个真实 assignment，所报 density 属于未按高度截断的指数等差数列。
- #2155、#2159、#2165、#2184 与 #2189 排除的是指定 seventh-row 构造族。#2170、#2175 与 #2179 给候选压缩。只有 interior-minus 的查询是 singleton，互补 endpoint 只能保证每个 word 至多一个相位。局部和高度条件可允许 rational control，整数 divisor 仍是独立要求。#2194 的新点修复 inert gate，其完整固定 key 族没有新增小行。#2199 与 #2201 分别证实特定的三行与四行组合，六行 frontier 仍是原来的记录。
- #2156、#2167 与 #2173 给指定投影族的退款上界。#2173 补上初次推导遗漏的 base-3 transient，并分别记载同一族和扩大族的上界。纯 (s=75) onset 未获证明。#2185、#2192 与 #2200 的主要交付是已有证书或付款账的 checker，在 ledger 归为 `INFRA`。#2185 缺可用的 Lean 工具链。#2200 消费既有分析输入，三项 passing caps 和失败控制均来自已记录的参数。
- #2157 记录并修补 #2154 所需的 (Y) 上界与 harmonic 误差的归一化；冻结 #2154 head 已载明这两处。#2171、#2174 与 #2182 的主结论是 analytic estimates，带符号主项为负的分量属于估计内容。#2198 的冻结 head 修正 Bettin–Chandee 第二项，`76.910454%` 是 published-input 的 signed CRT limiting share，`77.098040%` 另需 Pascadi preprint。#2203 只给实际绝对贡献上界，#2223 只覆盖明确的 primitive slices。#2228 构造 centered test weights 给出方法下限，实际 inert Möbius 权的同等下界仍未证。
- #1029 的短频率删除服务 #367 相关的分析路线。#1342 排除原 support 下的 common-T cubic 构造，其放宽 support 的正控仍成立。#1635 给稀疏窗已进入标签的 exact zero-event 等价，低尾仍开放。#1789 反驳给定同余读数与单侧通过推出逐点联合通过的做法，配对平均仍开放。#3491 的结论是共享算术 DAG 的 soundness，固定范围的假 transport、重复 label 与高度混用由控制例检验。

`verification` 记录历史 PR 或独立 PR 所载的 checker 证据。本批复查的是 frozen fields、证据引文、覆盖与交付文件哈希。

```text
=== TASK CARD ===
Task: K01-B40
Result (one sentence): 按冻结种子完成 B40 的 69 条 pass 1 分类，区分排除潜在反例、方法限制与复验。
Exact scope (which PRs or files, how many): B40 共 69 个 PR（#10, #45, #46, #1379, #1383, #1389, #1391, #1394, #1397, #1399, #1401, #1404, #1424, #1425, #1428, #1429, #1442, #25, #51, #52, #53, #54, #55, #56, #60, #61, #1740, #2152, #2154, #2155, #2156, #2157, #2158, #2159, #2162, #2165, #2167, #2168, #2170, #2171, #2172, #2173, #2174, #2175, #2176, #2178, #2179, #2180, #2182, #2183, #2184, #2185, #2188, #2189, #2191, #2192, #2194, #2198, #2199, #2200, #2201, #2203, #2223, #2228, #1029, #1342, #1635, #1789, #3491），四件产物。
Validator result (errors / warnings): 0 / 0
Mismatches / failures / UNKNOWN items: 0 条缺失，0 条 UNKNOWN 行。#51/#52 的历史 47 条差异仍未解释；#2172 的两处印刷根经 #2192 重建。其余证据问题和未决范围见 README。
How to verify (one command): `awk '/^```bash$/{run=1;next} /^```$/{run=0} run' analysis/consolidation/K01-B40/REPLAY.md | bash`
Out-of-scope leads (at most 3 lines): #1438 对 #1424/#1429、#2155 对 #2147、#2184 对 #2120 的替代范围见 README。
=== END CARD ===
```
