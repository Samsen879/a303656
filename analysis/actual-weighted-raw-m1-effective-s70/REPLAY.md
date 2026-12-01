# 最短独立复验与阅读顺序

在解压后的 `A303656_round3` 目录中运行以下命令。Python 代码只依赖标准库；重建原生直方图另需 C++17 编译器。`-B` 禁止写入字节码缓存；带本地辅助模块的 K11 门不加 `-I`。

## 1. 两个最终常数门

```bash
python -I -B verify_m1_s70.py
python -I -B verify_m1_s71.py
```

第一个是单文件入口，独立计算对数、Machin π、根的有理外包以及全部最终付款。应输出 root 总付款 `765185499`，并通过冻结的共同保守 cap `224202350191918`。第二个应输出总付款 `669716908`、cap `224202254723318`。

**这些门核验数值装配及显式适用条件；它们不把未经证明的解析不等式自动变成定理。** 完整证明和有限输入认证如下。

独立写法的最终门：

```bash
python -I -B agent_tail_new/verify_filtered_s70_candidate.py
python -I -B agent_raw/verify_weighted_s71.py
```

s70 另一实现的较粗平方根网格得到 `765185508` ticks；两份实现共同采用较大的冻结 cap。文件名中的 `candidate` 是开发历史，最终数学状态见 `ORDER_FILTERED_WEIGHTED_INTERFACE.md` 与独立审计收据。

## 2. 认证有限输入，不重建直方图

```bash
python -I -B agent_audit/source166/independent_extension35803_check.py
python -I -B root_audit/verify_sixth_moment.py
python -B agent_audit/verify_k11.py
python -I -B root_audit/check_cube_and_physical.py
python -I -B agent_audit/verify_low_lifting_independent.py
python -I -B root_weighted/verify_sparse_inert.py
python -I -B root_weighted/verify_binned_inert_mass.py
python -I -B agent_tail_new/verify_binned_inert_mass.py
python -I -B root_weighted/verify_low_deep.py
python -I -B agent_raw/verify_epstein_lattice_identity.py
python -I -B agent_audit/verify_epstein_height.py
python -I -B agent_raw/verify_ap_main.py
python -I -B agent_raw/verify_weighted_modular.py
```

几何 checker 同时执行相邻的 refined-17 独立 checker；原两个 gzip 均先按哈希认证。六阶与十一阶门保留物理选择器、完整 701 moves 和共享两轴指数。低 lifting 独立程序按字面乘法遍历模素数轨道，不复用 producer 的 factor-reduction 方法。

短惯性质量的两份程序分别采用直接剔除与 least-prime-factor 递推，应恢复 177500 个正权项、21 个桶和整数总和 `8462460465035`。最终 s70 门在它自己的 Z 上使用同一组桶证书并认证 W₀=13.14。

可选的已证明、未纳入冻结 cap 的新输入：

```bash
python -I -B agent_tail_new/verify_two_large_inert.py
```

## 3. 不信任随包直方图时，从原始目标重建

保持当前目录为包根目录，以下两个程序会重新生成包中对应 CSV。物理 seed 重建需要约 232 MB 的相位计数数组，另有少量辅助内存。

```bash
g++ -O2 -std=c++17 root_audit/cube_outcomes.cpp -o /tmp/a303656_round3_cube
/tmp/a303656_round3_cube
g++ -O2 -std=c++17 agent_audit/physical_histogram.cpp -o /tmp/a303656_round3_physical
/tmp/a303656_round3_physical
python -I -B root_audit/check_cube_and_physical.py
python -I -B root_audit/verify_sixth_moment.py
python -B agent_audit/verify_k11.py
```

第一项独立枚举 511 组分区；相同删除 mask 合并并保留整数重数后，共 16165600 组五目标组合。第二项保留 216 个实际切片、3220063 个 seed 地址、原资格与 first-max 选择器。生成的规范串 SHA256 应为：

```text
265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0
```

## 4. 数学证明阅读顺序

1. `A303656_round3_report_zh.md`：精确量词、实际对象、付款表及所有接口。
2. `agent_audit/VERIFIED_K6_HOLDER.md`、`VERIFIED_K11.md`：完整旧历史与物理阈值矩。
3. `agent_raw/WEIGHTED_MODULAR_TAIL.md`、`root_weighted/LOW_DEEP_WEIGHTED_BRIDGE.md`：有限整模权重分解与低深幂符号。
4. `agent_raw/WEIGHTED_AP_BRIDGE_CANDIDATE.md`、`EPSTEIN_HEIGHT_AP.md`：真实整数 AP 桥和正高度恒等式。
5. `agent_tail_new/HIGH_COMPLEMENT_COFACTOR_TAIL.md`、`LOW_PRIME_DEEP_TAIL.md`、`ORDER_FILTERED_TAIL.md`：完整高低尾与截断 Mellin。
6. `agent_raw/WEIGHTED_RAW_BRIDGE_CANDIDATE.md`、`agent_tail_new/LOW_MARKED_FINITE_BRIDGE.md`：有限前缀、rough、重复标签对角与真实归一化。
7. `root_weighted/BINNED_INERT_MASS.md`、`SPARSE_INERT_PREFIX.md`：signed 前缀的有限整数质量改进。
8. `agent_tail_new/ORDER_FILTERED_WEIGHTED_INTERFACE.md`、`ALL_REAL_WINDOW_MONOTONICITY.md`：最终 Q 接口与全部更大实数 X。
9. `agent_raw/ORDER_FILTERED_INTERFACE_AUDIT.md`、`agent_audit/S70_FILTERED_WHOLE_WINDOW_AUDIT.md`：两份最终独立审阅；后者冻结共同保守 cap。

`source2057`、`source2138`、`agent_audit/source166` 是固定历史输入的只读本地摘录/复验材料。#166 checker 仅作读取 gzip 的可移植适配；原两个 gzip 的身份以报告所列哈希核验。其他历史源的固定提交在报告中写明。

## 5. 状态和版本

- `verify_m1_s70.py`、`verify_m1_s71.py` 是最终主门。
- s75/s73/s72 和 `7x2_68` 是有效中间结论，不是最终结论的证明循环。
- `S74_NEW_BUDGET_OBSTRUCTION.md` 及其脚本只讨论当时尚未加入 weighted/Hölder/Epstein/filtered-Q 的付款族。它不限制本轮 s70 方法，不能用来证明最优性。
- `explore*`、其他 moment table 是探索或辅助材料；以正式证明和最终审计的明确量词为准。
- 两大素数短质量引理已证但未计入冻结 cap；更细矩形的浮点结果仅是候选。

核对文件身份：

```bash
sha256sum -c MANIFEST.sha256
```

数学代码不会枚举 X 或构造 Q；这些巨大数由证明中的大小界和显式常数门处理。
