# K01-B39 · Ledger pass 1

冻结种子为 `consolidation-seed`（`0edeb6280e93a646435948b27e6ac60c786fc49a`），任务分支从 `consolidation/integration` 的 `a61c4c09abfd234bd49826b9778d5ca9a649ef7e` 建立。按种子的 PR 顺序分类 130 条，保留全部 seed fields。用冻结 digest 和 `head_sha` 对照主文、证明、checker 与适用范围。严格 validator 返回 **0 errors、0 warnings**。

| 字段 | 非零计数 | 零计数 |
|---|---|---|
| `status` | `SUPPORTING` 127、`INFRA` 3 | `SPINE_CANDIDATE`、`SUPERSEDED`、`DUPLICATE`、`DRIFT`、`ABANDONED` |
| `claim_type` | `PROVED` 98、`CONDITIONAL` 2、`FINITE` 27、`NONE` 3 | `OBSERVATIONAL`、`HEURISTIC`、`UNKNOWN` |
| `polarity` | `POSITIVE` 55、`NEGATIVE` 56、`NEUTRAL` 19 | 无 |

`POSITIVE` 包括缩小潜在反例或字面候选的排除，以及有方向的定量改进。`NEGATIVE` 用于给出方法失效的结论或反例。只复跑冻结结果、核验投影或提供无方向的计数工具时，记为 `NEUTRAL`。`SELF_CHECK` 表示该 PR 给出了自身 checker 或可复跑控制。历史资料里记载的 root replay 有时只覆盖一部分，范围已记录在相应行的 `notes`。

## Spine candidates

0 条。局部证书、受限公式排除及定量分项均有明确范围。对已证贡献有依赖但仍待闭合的线路，按 `SUPPORTING` 记录。

## 供 K03 核对的跨批潜在替换

- #2962 may supersede #2825 — 仅指 `8 mod 60` 两个原始 cuts 上的支持率数值下界。#2966 独立核验了 #2962 的较高有限窗下界。#2825 仍提供 directed triangle 的最优证书。
- #2849 may supersede #2847 — 仅指两个 worked cuts 的 unequal-shift allowance。#2849 沿用 #2847 的分解与原始端点。#2847 的一般 effective pair-error 结果仍是依赖。

两个候选都只替换分项或数值，保留原行的依赖与原 `status`。同批 #606 与 #571 的范围有交集，#571 另有固定 head 与 reserve-count 表。

## Route proposals

| PR | `route_proposal` |
|---|---|
| #2227 | `Exact divisor-join rank certificates` |
| #2686、#2695 | `Finite sheaf and modular trace interfaces` |
| #2722、#2734、#2740、#2745 | `Synthetic ternary selector and incidence bounds` |
| #2726、#2730 | `Synthetic modular radix carries` |

## 分类难点

| PR | 判定依据 |
|---|---|
| #538 | 两个局部证书最小模数，附 scalar quota 失效控制。主结果属于证书层。 |
| #589 | 四个 nonsplit rows 的联合相位有精确判据。同阶反例限制只用 order 的方法。 |
| #614 | 精确值是 fractional relaxation 的根式。整数最优值来自此前证书。 |
| #970 | 主结果支付 far layer，真实双命中另证明固定地址内抵消的局限。 |
| #1018 | 固定 cofactor 后的稀疏进程和常签名构成主要障碍。large content 的支付是分项。 |
| #1038 | 退化导子有可支付的界，固定首素数的预算障碍只针对剩余部分的逐项方法。 |
| #1043 | 打包复跑本身无方向。新增结论是低 237 位投影无法剪枝。 |
| #1056 | 重排后保留两个真实 Fourier channels。单点元组给出逐项差分的障碍。 |
| #1062 | 合并通道精度可控。同号实际左地址说明仅依赖短位移相位无法抵消。 |
| #1064 | 两个 mixed-prime slices 确定无解，额外的 3-adic 与 7-adic 条件限定了排除范围。 |
| #1068 | CRT trie 定理伴随一个精确的尾窗排除。整层与字面 `C` 仍待定。 |
| #1072 | floor-sum 剪枝只覆盖指定近轴进程与 valuation 分支。 |
| #1190 | 一枚 seed 的五行 refund 有新精确区间。aggregate bound 仍待建立。 |
| #1316 | 新计数恒等式处理 nonunit residual，数值验证复现已有排除区间。 |
| #1347 | 局部计数定理有明确假设。wild cubic 控制与原生地址适用性各有独立范围。 |
| #1390 | 扩展 #1333 的 aligned gate 到非零的 nonunit 系数，沿用其 lattice certificate。 |
| #1526 | 一般最小 rank 公式有证明。原生两行应用以两余量可表示为前提。 |
| #1632 | 正确投影之外，明确列出冻结误差包络与 sparse-window 转移的两个障碍。 |
| #1653 | inert sieve 收紧必要条件的幸存权重界。通往真实 zero event 的桥仍缺失。 |
| #1835 | 双边 clock 条件缩小字面 allocation。两种精确 order depth 的结论另需 silence 假设。 |
| #1857 | 真实 swap 成功的例子超出 ordinary height。合格旧见证的两行均无法靠 shallow carry 修复。 |
| #1875 | split-weight chart 确有真实整数坐标，字面例子未过 3-head。 |
| #1916 | 真实素因子与必要 incoming order 缩小同 slope 搜索。六行见证仍待找到。 |
| #2018 | 三个新见证有效。README 的复跑说明早于更新后的 PR body 与 focus.receipt。focus join 已复跑，其余汇总仍据来源记载。 |
| #2040 | proper split divisor 结论依赖 genuine candidate、gcd 与导数条件。all-split equivalence 只覆盖给定 controls。 |
| #2042 | lifted-lock 的菜单已在 root 全复跑。unlocked 汇总含来源与复跑命令，本批据其报告记载。 |
| #2102 | 有限深度规则已给出。Euler zero 与 finite extinction 的等价依赖 reciprocal-sum 收敛。 |
| #2202 | 高度上界下有精确 detecting modulus。固定指数族给出有限模兼容性方法的反例。 |
| #2227 | exact join 的压缩定理和 nonunit 反例属于通用证书，原生 `D=1` 适用性待核。 |
| #2558 | 冻结 `L20` onset 上有两套严格核验的上界。更强 capacity coefficient 未用于这两个数值。 |
| #2682 | exact width evaluator 给出有限频率，固定行保留依赖并推翻边际概率乘积。 |
| #2686 | standalone sheaf theorem 覆盖 mod-two 模型与 base change。原生 lattice 比较待定。 |
| #2694 | 早期 onset 有严格上界。其他 onset 的更强界与同一范围的最佳性分开记录。 |
| #2695 | 真实结论是有限 Frobenius 信息不足。构造的对照与原生 `Q4` lattice 不同。 |
| #2722 | collapsing chirp 反例与修复都作用于合成 selector。 |
| #2726 | quartic radix 有最小 carry width，强制 divisor 另有精确循环反例。 |
| #2734 | second-moment saving 属于 toy grid。sharpness 只针对 positive majorant。 |
| #2735 | clipping 上下界固定 past history。异号控制推翻直接代入均值的做法。 |
| #2740 | directional norm 处理合成相关 mask。ambient L2 障碍针对 positive completion。 |
| #2745 | 四组 Smith profiles 给精确 directional occupancy。单一普通 profile 的不足有显式反例。 |
| #2767 | degree-one 项有显式界，仍超过剩余 allowance。primitive mode 限制 marginal-only 抵消。 |
| #2825 | 改进是渐近且只涉及 class `8 mod 60`。两方向最优证书沿用单射线 framework。 |
| #2829 | 有限算术项已明示，未定价的 pair constant 与过大的 signed tail 仍使 onset 待定。 |
| #2849 | 两个 unequal-shift error allowances 已低于 drop margin。其他独立项还欠支付。 |
| #2854 | 精确 prefix contraction 降低两窗损失，equal-shift repeat 与 signed tail 仍过大。 |
| #3409 | wrong kernel 与 constant twist 是两种可分别失败的检查。原生 `H91` 整数问题仍待定。 |

## 未决项和证据范围

- 130 条均有分类。`UNKNOWN` 作为行级 `claim_type` 的计数为 0。字面 `C`、`T` 相关结论只达到行内写明的排除、归约、局部原像或方法障碍。六行、全局 signed Type II、有限 onset 等未解决的目标也保留在相应行的 `notes`。
- #2966 与 #3257 的冻结种子 `main_doc` 为空。分别核对 frozen head 内的 `INDEX.txt` 与 `LEDGER.txt`，引文取自对应的冻结 `PR_BODY`。两者均为 audit 或 index；`verification=NONE` 指本行自身没有 checker。
- #588 的最优 modulus、#592 的同模数最小整数、#594 的不限 reserve 最小整数及 #597 的四 reserve 最小整数分别使用各自的量化范围。#592 进一步辨认出同一个 head mask state 对应两个物理 head residue pairs。

```text
=== TASK CARD ===
Task: K01-B39
Result (one sentence): 已完成 B39 的 130 条 pass-1 ledger 分类，保留冻结字段并核验原文引证。
Exact scope (which PRs or files, how many): batches.json 中 B39 的 130 个 PR，K01-B39 下四件产物。
Validator result (errors / warnings): 0 / 0（strict）。
Mismatches / failures / UNKNOWN items: 无缺行、引文警告或行级 UNKNOWN。#2018 的焦点复跑以更新后的 PR body 和 receipt 为准。
How to verify (one command): bash -e < <(sed -n '/^```bash$/,/^```$/{ /^```/!p; }' analysis/consolidation/K01-B39/REPLAY.md)
Out-of-scope leads (at most 3 lines): 两处仅涉及数值或分项的跨批替换候选见 README。
=== END CARD ===
```
