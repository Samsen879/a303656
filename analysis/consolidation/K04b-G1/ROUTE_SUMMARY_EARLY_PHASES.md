# EARLY_PHASES

## 1. 路线

早期 C=1 工作研究前两个 exponent anchors 能否被同一算术状态的局部掩码同时覆盖。Regular-lift no-go 转向 nonregular roots 的必要数量、prefix-frontier 与带 provenance 的消去。七根极端情形进一步把 terminal realization 化为固定 order-DAG 和 cyclotomic square-hit 检验。后期 AJT5 分支研究相邻 parent/child rows 的桥、失败证书需要的 inert prime palette 及实际 Gaussian norm transfer。[#3](https://github.com/Samsen879/a303656/blob/9ae583fcaa7b0a46ed638d7ab25423b55e1a8f8d/analysis/one_sided_strip_audit/results/REPORT.md) [#7](https://github.com/Samsen879/a303656/blob/964d2079eba370fbd14875b06ea981f1b7c80a94/analysis/c1_minimal_saturated_coordinate_inverse/README.md) [#13](https://github.com/Samsen879/a303656/blob/b57edfb765f8fc6132cbc591171e52a47620e76b/analysis/c1_hereditary_shell_phase_a/README.md) [#17](https://github.com/Samsen879/a303656/blob/6271c271a1e479029d049ab3f595dea556773ebc/analysis/c1_unified_endgame_phase_b/README.md) [#24](https://github.com/Samsen879/a303656/blob/ce8ce47132cf8144db73211f0e6cd60434421a49/analysis/c1_order_dag_phase_c/README.md) [#34](https://github.com/Samsen879/a303656/blob/05cbcd745cb09b22724e163da4a5c0c308e765af/analysis/c1_b31_odd_phase_f/README.md) [#51](https://github.com/Samsen879/a303656/blob/9e371d1ef47138de880208eebf4a81e276aa80c1/analysis/ajt5_exact_audit/README.md) [#56](https://github.com/Samsen879/a303656/blob/d9da25e4b6545cd3cc907ccfd893fbbab7808433/analysis/ajt5_budget16/README.md) [#61](https://github.com/Samsen879/a303656/blob/ae4af9e002979234ef86968751b194e7ed26ed5f/analysis/ajt5_overnight_2026_11_26/DIRECT_GAUSSIAN_NORM_TRANSFER.md)

## 2. 时间线与计数

首条 [#3](https://github.com/Samsen879/a303656/blob/9ae583fcaa7b0a46ed638d7ab25423b55e1a8f8d/analysis/one_sided_strip_audit/results/REPORT.md)（2026-08-16T14:04:27Z），末条 [#61](https://github.com/Samsen879/a303656/blob/ae4af9e002979234ef86968751b194e7ed26ed5f/analysis/ajt5_overnight_2026_11_26/DIRECT_GAUSSIAN_NORM_TRANSFER.md)（2026-11-27T14:28:34Z）。时间为冻结 ledger 的 `created_at`（UTC），按 `route` 精确分组。

| 总数 | status | claim_type | polarity |
| ---: | --- | --- | --- |
| 46 | SUPPORTING 46 | CONDITIONAL 3 · FINITE 8 · PROVED 35 | NEGATIVE 31 · NEUTRAL 3 · POSITIVE 12 |

## 3. 代表性最强结果

1. **#3 · PROVED · SELF_CHECK**。在 admitted regular-lift local masks 下，含允许的 sound 2-adic row，不能同时覆盖 $c=0,1$。10,584-residue 小模型和截至 $10^8$ 的扫描是其有限检查。[#3](https://github.com/Samsen879/a303656/blob/9ae583fcaa7b0a46ed638d7ab25423b55e1a8f8d/analysis/one_sided_strip_audit/README.md) [#3](https://github.com/Samsen879/a303656/blob/9ae583fcaa7b0a46ed638d7ab25423b55e1a8f8d/analysis/one_sided_strip_audit/results/REPORT.md)

   > even the two anchors `c=0,1`. Consequently it cannot cover any strip `C>=1`.

   [#3](https://github.com/Samsen879/a303656/blob/9ae583fcaa7b0a46ed638d7ab25423b55e1a8f8d/analysis/one_sided_strip_audit/results/REPORT.md#L98)

2. **#17 · PROVED · INDEPENDENT_REPLAY（#20）**。完整 admitted simultaneous $C=1$ 证书要求至少七个不同的 original base-5 nonregular primes 和真实 descended nonlinear core。#20 重证必要界并比对至 $2\cdot10^9$ 的两份有限 inventory，记有 shared author/model provenance。[#17](https://github.com/Samsen879/a303656/blob/6271c271a1e479029d049ab3f595dea556773ebc/analysis/c1_unified_endgame_phase_b/README.md) [#20](https://github.com/Samsen879/a303656/blob/4baf86edd8c566348a34f34af6e9087e22a5e19e/analysis/c1_seven_prime_audit_phase_b/README.md)

   > certificate has at least seven distinct original base-5 nonregular primes.

   [#17](https://github.com/Samsen879/a303656/blob/6271c271a1e479029d049ab3f595dea556773ebc/analysis/c1_unified_endgame_phase_b/README.md#L7)

3. **#24 · PROVED · SELF_CHECK**。恰七 original roots 强制 pure-3 first nonlinear frontier $(2,2,3)$ 及 disjoint regular basins，固定 heads 有 7、31、19、5167，其余来自六个 depth-3 heads。结论以假设存在 admitted 证书为前提。[#24](https://github.com/Samsen879/a303656/blob/ce8ce47132cf8144db73211f0e6cd60434421a49/analysis/c1_order_dag_phase_c/README.md)

   > Exactly seven roots force a pure3, seven-origin (2,2,3) first nonlinear frontier.

   [#24](https://github.com/Samsen879/a303656/blob/ce8ce47132cf8144db73211f0e6cd60434421a49/analysis/c1_order_dag_phase_c/README.md#L7)

4. **#34 · PROVED · SELF_CHECK**。恰七情形的全奇阶 31-basin 只有两个 first relays 878851、625552508473588471。排除两顶点，三顶点归约为八个 indices，并给任意 branching 的 fixed-state square-hit criterion。Phase E ZIP 无法取得，记录从 Phase C/D 重构的论证。[#32](https://github.com/Samsen879/a303656/blob/bf06ac374343cfbec46cfe0f33a456963cc85aff/analysis/c1_seven_basin_global_shared_state_phase_e/README.md) [#34](https://github.com/Samsen879/a303656/blob/05cbcd745cb09b22724e163da4a5c0c308e765af/analysis/c1_b31_odd_phase_f/README.md)

   > an exact eight-index three-vertex reduction

   [#34](https://github.com/Samsen879/a303656/blob/05cbcd745cb09b22724e163da4a5c0c308e765af/analysis/c1_b31_odd_phase_f/README.md#L9)

5. **#44 · FINITE · SELF_CHECK**。精确因子证书给 $\mathrm{Sq}(279)=\varnothing$，排除需要至少三个 hits 的 frozen I7 $N=9$、$(1,5,3)$ architecture。原文给两个独立实现、同一证书数据。[#44](https://github.com/Samsen879/a303656/blob/c947a9fa51053311d81e2cfa4c4d9120653149a0/analysis/constructive_n_gt_7_phase_i/c279_closure/README.md)

   > FROZEN I7 / N=9 (1,5,3) ARCHITECTURE: CLOSED.

   [#44](https://github.com/Samsen879/a303656/blob/c947a9fa51053311d81e2cfa4c4d9120653149a0/analysis/constructive_n_gt_7_phase_i/c279_closure/README.md#L4)

6. **#56 · PROVED · SELF_CHECK**。每个 $m\ge2$、五个 digit 中任一个、至多 16 个 inert primes 的 palette，至少留一条相邻 parent/child active pair。完整 NO_BRIDGE 解释至少要 17 个 inert primes，排除 3 时至少 25 个由 #55 提供；#55 的 EMPTY_D 门槛 17 属另一陈述。#56 自报 7,246 个检验 leaves。[#55](https://github.com/Samsen879/a303656/blob/8122d1d9b9d3f6cdcd2c4829bfa5a2965087d5d4/analysis/ajt5_frontier/README.md) [#56](https://github.com/Samsen879/a303656/blob/d9da25e4b6545cd3cc907ccfd893fbbab7808433/analysis/ajt5_budget16/README.md)

   > Two palette survivors alone leave the square question open.

   [#56](https://github.com/Samsen879/a303656/blob/d9da25e4b6545cd3cc907ccfd893fbbab7808433/analysis/ajt5_budget16/README.md#L5)

7. **#60 · PROVED · SELF_CHECK**。当 $c\ge v_3(M),\,d\ge0$，descending order 与 lift balls 把给定模量缩至 divisor，保持同一 feasible targets。ledger 记录九个有限 panel replays；允许移动 base-3 指数时，更小 $c$ 另需验证。[#60](https://github.com/Samsen879/a303656/blob/4edf04401a268e2b5a1ee3b932b7e37e9125aa49/analysis/ajt5_overnight_2026_11_26/TWO_BASE_PRECISION_CLOSURE.md)

   > The resulting divisor of M has exactly the same feasible target integers in the stated exponent range.

   [#60](https://github.com/Samsen879/a303656/blob/4edf04401a268e2b5a1ee3b932b7e37e9125aa49/analysis/ajt5_overnight_2026_11_26/TWO_BASE_PRECISION_CLOSURE.md#L5)

8. **#61 · PROVED · SELF_CHECK**。同一生成目标可有四个 positive Gaussian norm points，示例 $n=5418$。另构造指定中心的无界指数差族，并给从两个已知 norms 转换的分母条件。[#61](https://github.com/Samsen879/a303656/blob/ae4af9e002979234ef86968751b194e7ed26ed5f/analysis/ajt5_overnight_2026_11_26/DIRECT_GAUSSIAN_NORM_TRANSFER.md)

   > this same \(n\) has four positive-residual points

   [#61](https://github.com/Samsen879/a303656/blob/ae4af9e002979234ef86968751b194e7ed26ed5f/analysis/ajt5_overnight_2026_11_26/DIRECT_GAUSSIAN_NORM_TRANSFER.md#L9)

## 4. 负结果与当前缺口

- **OPEN（exactly seven）**。七个 mandatory basin 的 actual nonregular terminals 仍未实例化。B7 的三顶点清单有 48 个 orders，#31 精确排除其中 12 个，r43 的两个优先 orders 仍 OPEN。四顶点 inventory 只完成 fork 部分及部分 serial cases。[#28](https://github.com/Samsen879/a303656/blob/6bddbc67ef77b31a850fb4e0a2279edd7fb700e7/analysis/c1_b7_pure3_phase_d/README.md) [#31](https://github.com/Samsen879/a303656/blob/155b5cda307ebb48201786d3ffb6c034e7a7e224/analysis/c1_b7_three_vertex_phase_e/README.md) [#32](https://github.com/Samsen879/a303656/blob/bf06ac374343cfbec46cfe0f33a456963cc85aff/analysis/c1_seven_basin_global_shared_state_phase_e/README.md) [#36](https://github.com/Samsen879/a303656/blob/37874a91bed877db926c6590052fa4cea301ce4b/analysis/c1_r43_squarepart_phase_f/README.md) [#37](https://github.com/Samsen879/a303656/blob/a952fdd076a9430a05c3d05172f12b3abc4074a2/analysis/c1_b7_four_vertex_phase_f/README.md)
- **BARRIER（fixed-state square hits）**。Exact-index strata 不许同一 prime 在 closed states 间迁移。B7 internal replacement 失效；外部移植仍需 actual root。B31 reciprocity 和已审 tame invariants 不决定 square hit；所试 power substitution 与 Aurifeuilian 方法未闭合八个端点。[#35](https://github.com/Samsen879/a303656/blob/6e5e621f6dd2886f1ae404bcf1698bb36c23f8f1/analysis/c1_closed_state_sqd_phase_f/README.md) [#38](https://github.com/Samsen879/a303656/blob/eb5303c510e5148abc9f8da20689bf4269f0ca20/analysis/c1_different_prime_replacement_phase_g/README.md) [#39](https://github.com/Samsen879/a303656/blob/4f21427ea91af3faa21090b434695fdca5701dff/analysis/c1_b31_branching_phase_g/README.md) [#40](https://github.com/Samsen879/a303656/blob/8fae2ac4c50176402470733e9b32bc37cb31d9c0/analysis/c1_b31_squarehit_phase_g/producer_core/README.md)
- **GAP（较大证书）**。#41 的 $N=8$ 与 $N=9$ 架构仍需实际根及共同状态，#44 的裁决只覆盖 frozen I7 分支。[#41](https://github.com/Samsen879/a303656/blob/6408dd8a162614f3c9f63e12326da6c83075a2b5/analysis/constructive_n_gt_7_phase_i/README.md) [#44](https://github.com/Samsen879/a303656/blob/c947a9fa51053311d81e2cfa4c4d9120653149a0/analysis/constructive_n_gt_7_phase_i/c279_closure/README.md)
- **MISMATCH（AJT5 replay）**。固定 $2\le m\le10{,}000{,}000$ 与五个 digits 的 literal two-gate scan 有 49,999,995 个 cases，第二门复得 2 个，原参考为 47。扩大该实验与普适 AJT5 尚未解决；#56 的 palette survivors 仍需 square witnesses。[#51](https://github.com/Samsen879/a303656/blob/9e371d1ef47138de880208eebf4a81e276aa80c1/analysis/ajt5_exact_audit/README.md) [#56](https://github.com/Samsen879/a303656/blob/d9da25e4b6545cd3cc907ccfd893fbbab7808433/analysis/ajt5_budget16/README.md)

## 5. Frontier

按 spec 从冻结 ledger 计算，有 **46** 条（SUPPORTING 46；PROVED 35、FINITE 8、CONDITIONAL 3）。完整编号可由 [REPLAY](REPLAY.md) 打印。

- C=1 的有效 frontier 是 #24 的七根分类、#34 的 fixed-state 检验、#38–#40 的方法障碍、#41 的有条件架构及 #44 的局部门关闭。共同 target 与 lower states 的更强同步仍 OPEN。[#15](https://github.com/Samsen879/a303656/blob/d911a2daa090b911f157cc65242790d661f71068/analysis/c1_two_anchor_sync_phase_a/README.md) [#24](https://github.com/Samsen879/a303656/blob/ce8ce47132cf8144db73211f0e6cd60434421a49/analysis/c1_order_dag_phase_c/README.md) [#34](https://github.com/Samsen879/a303656/blob/05cbcd745cb09b22724e163da4a5c0c308e765af/analysis/c1_b31_odd_phase_f/README.md) [#38](https://github.com/Samsen879/a303656/blob/eb5303c510e5148abc9f8da20689bf4269f0ca20/analysis/c1_different_prime_replacement_phase_g/README.md) [#39](https://github.com/Samsen879/a303656/blob/4f21427ea91af3faa21090b434695fdca5701dff/analysis/c1_b31_branching_phase_g/README.md) [#40](https://github.com/Samsen879/a303656/blob/8fae2ac4c50176402470733e9b32bc37cb31d9c0/analysis/c1_b31_squarehit_phase_g/producer_core/README.md) [#41](https://github.com/Samsen879/a303656/blob/6408dd8a162614f3c9f63e12326da6c83075a2b5/analysis/constructive_n_gt_7_phase_i/README.md) [#44](https://github.com/Samsen879/a303656/blob/c947a9fa51053311d81e2cfa4c4d9120653149a0/analysis/constructive_n_gt_7_phase_i/c279_closure/README.md)
- AJT5 的后段保存 #56 的 NO_BRIDGE 有限支持解释门槛、#57 的 boundary replay、#60 的模量压缩及 #61 的直接 norm family。[#56](https://github.com/Samsen879/a303656/blob/d9da25e4b6545cd3cc907ccfd893fbbab7808433/analysis/ajt5_budget16/README.md) [#57](https://github.com/Samsen879/a303656/blob/04418339242a0fd4a03b5f9eb8de8cbef033f548/analysis/ajt5_overnight_2026_11_26/README.md) [#60](https://github.com/Samsen879/a303656/blob/4edf04401a268e2b5a1ee3b932b7e37e9125aa49/analysis/ajt5_overnight_2026_11_26/TWO_BASE_PRECISION_CLOSURE.md) [#61](https://github.com/Samsen879/a303656/blob/ae4af9e002979234ef86968751b194e7ed26ed5f/analysis/ajt5_overnight_2026_11_26/DIRECT_GAUSSIAN_NORM_TRANSFER.md)

## 6. 与核心障碍的关系

- **LP 与 joint-nonregular count**。#17 的七根阈值计 admitted $C=1$ 中 base-5 nonregular originals。对 LP 所需的全局双底数 joint-nonregular prime count 的直接结论为 none。[#17](https://github.com/Samsen879/a303656/blob/6271c271a1e479029d049ab3f595dea556773ebc/analysis/c1_unified_endgame_phase_b/README.md) [#20](https://github.com/Samsen879/a303656/blob/4baf86edd8c566348a34f34af6e9087e22a5e19e/analysis/c1_seven_prime_audit_phase_b/README.md) [#3734](https://github.com/Samsen879/a303656/blob/d9f9a98f2657283e822c50981129b37e4ebd5d88/analysis/wave3/W/A303656-extraction-receipt.md)
- **(N) 与 Proposition H**。共享 lower states 和 fractional/integral realizability 障碍已有 C=1 算术对照；对 global (N) 或 Proposition H 的直接结论为 none。[#22](https://github.com/Samsen879/a303656/blob/673e6bff249ade539999a2c0355aed1c9d19f6ca/analysis/c1_global_shared_state_phase_c/README.md) [#27](https://github.com/Samsen879/a303656/blob/545e35ca198086cb31b5b9955ea56548404a847a/analysis/c1_two_nonregular_global_shared_state_phase_d/README.md) [#50](https://github.com/Samsen879/a303656/blob/4548059e32dbbec29cc6bf597bea3591698a380c/analysis/acp_wave2_2026_11_16/README.md)
- **Every-n**。AJT5 给受限 failure-certificate 下界及指定目标的 actual norm witnesses。全域 bridge 与原逐整数结论仍 OPEN。[#56](https://github.com/Samsen879/a303656/blob/d9da25e4b6545cd3cc907ccfd893fbbab7808433/analysis/ajt5_budget16/README.md) [#61](https://github.com/Samsen879/a303656/blob/ae4af9e002979234ef86968751b194e7ed26ed5f/analysis/ajt5_overnight_2026_11_26/DIRECT_GAUSSIAN_NORM_TRANSFER.md) [#3733](https://github.com/Samsen879/a303656/blob/d02d4ead2f4a93c640d17040f42cc0ee838a32f6/analysis/wave3/TRIAGE/STATUS.md)

## 7. 路线状态

**UNCLEAR**。冻结 ledger 全为 SUPPORTING。#44 仅关一个 architecture，#41 的其他条件项和 #56 的普适 AJT5 仍 OPEN。[#41](https://github.com/Samsen879/a303656/blob/6408dd8a162614f3c9f63e12326da6c83075a2b5/analysis/constructive_n_gt_7_phase_i/README.md) [#44](https://github.com/Samsen879/a303656/blob/c947a9fa51053311d81e2cfa4c4d9120653149a0/analysis/constructive_n_gt_7_phase_i/c279_closure/README.md) [#56](https://github.com/Samsen879/a303656/blob/d9da25e4b6545cd3cc907ccfd893fbbab7808433/analysis/ajt5_budget16/README.md)

## 8. 建议处置

- **Spine 建议**。none。保留 #3、#17/#20、#24、#34、#44、#55/#56 与 #60/#61 为 scoped record。[#3](https://github.com/Samsen879/a303656/blob/9ae583fcaa7b0a46ed638d7ab25423b55e1a8f8d/analysis/one_sided_strip_audit/results/REPORT.md) [#17](https://github.com/Samsen879/a303656/blob/6271c271a1e479029d049ab3f595dea556773ebc/analysis/c1_unified_endgame_phase_b/README.md) [#20](https://github.com/Samsen879/a303656/blob/4baf86edd8c566348a34f34af6e9087e22a5e19e/analysis/c1_seven_prime_audit_phase_b/README.md) [#24](https://github.com/Samsen879/a303656/blob/ce8ce47132cf8144db73211f0e6cd60434421a49/analysis/c1_order_dag_phase_c/README.md) [#34](https://github.com/Samsen879/a303656/blob/05cbcd745cb09b22724e163da4a5c0c308e765af/analysis/c1_b31_odd_phase_f/README.md) [#44](https://github.com/Samsen879/a303656/blob/c947a9fa51053311d81e2cfa4c4d9120653149a0/analysis/constructive_n_gt_7_phase_i/c279_closure/README.md) [#55](https://github.com/Samsen879/a303656/blob/8122d1d9b9d3f6cdcd2c4829bfa5a2965087d5d4/analysis/ajt5_frontier/README.md) [#56](https://github.com/Samsen879/a303656/blob/d9da25e4b6545cd3cc907ccfd893fbbab7808433/analysis/ajt5_budget16/README.md) [#60](https://github.com/Samsen879/a303656/blob/4edf04401a268e2b5a1ee3b932b7e37e9125aa49/analysis/ajt5_overnight_2026_11_26/TWO_BASE_PRECISION_CLOSURE.md) [#61](https://github.com/Samsen879/a303656/blob/ae4af9e002979234ef86968751b194e7ed26ed5f/analysis/ajt5_overnight_2026_11_26/DIRECT_GAUSSIAN_NORM_TRANSFER.md)
- **记录与归档候选**。保留 #41 的条件、#51 的 2/47 差异和 #44 的精确闭合范围。可将已关的 I7 子架构归入历史记录，由 G2/G3 决定。[#41](https://github.com/Samsen879/a303656/blob/6408dd8a162614f3c9f63e12326da6c83075a2b5/analysis/constructive_n_gt_7_phase_i/README.md) [#44](https://github.com/Samsen879/a303656/blob/c947a9fa51053311d81e2cfa4c4d9120653149a0/analysis/constructive_n_gt_7_phase_i/c279_closure/README.md) [#51](https://github.com/Samsen879/a303656/blob/9e371d1ef47138de880208eebf4a81e276aa80c1/analysis/ajt5_exact_audit/README.md)
