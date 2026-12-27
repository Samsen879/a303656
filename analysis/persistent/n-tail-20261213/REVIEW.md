# A303656 无穷尾部交叉审阅入口 · P-NTAIL-01 至 907

**截至 2026-12-16 的研究快照。T 和 (N) 均未在此得到证明。** 最接近第 C 档的结果是精确等价的正项和与经过实算的余量。D 类障碍各有限定模型。文献原文仍有 UNVERIFIED 项。这里记录中途进度，后续成果另看分支最新提交。

本地数学快照为 `9f16b89242d544202bb88704dbc77919cc56ae35`，基线 `8f548b4f0b8222cc48808a6609aefc6d57b082e7`。研究目录为 `analysis/persistent/n-tail-20261213/`。独立压缩包内的 `analysis/wave4/` 仅放基线的相关参照材料。声明及证据用 [CLAIMS.md](CLAIMS.md) 的 Claim ID 定位，标签 PROVED 表示作者候选。没有改变任何已冻结结论。

## 第一轮优先审三处

1. **精确等价和严格门槛**。先读 [TARGET.md](TARGET.md) §§2–3、[原报告](../../wave4/rounds/R01/S1-A-D-CRIT/report.md) §§5、10，再核 [ENERGY.md](ENERGY.md) §1、[SHAPES.md](SHAPES.md) §§1–4 的 P113 和 [WEIGHTED.md](WEIGHTED.md) §2.1 的 P211。检查约分阶比配对后仍是 (9) 的三个最小值、同轮有序 pair 和自配对，$p\mid n$ 时的例外必须剔除。还需查从每个有限面板的严格不等式到截断上确界取等的双向论证。
2. **两边的有限锚点**。旧集见 [RESERVE.md](RESERVE.md) P04。重建并另行合计给 $K_O(0.78)\le0.7981364604729898$，足以用 $0.044$。新集见 [SMOOTH.md](SMOOTH.md) §5.4 的 P208。$10^7<p\le4\cdot10^9$ 的 94650316 颗惰性素数，另加共同阶 $D=[h_p,g_p]\le300001$ 的两颗，共 400820689020 个有序项，原 (9) 费用在 $[0.005181480010835031,0.005181480011749123]$。核对整数舍入和每个交叉项。[ANTICHAIN.md](ANTICHAIN.md) §3 的 P407 允许余集再加 $H>100001$。
3. **最容易误判为全证明的地方**。P211 (W5) 中把 $v_N$ 改为**余集真实重数**后，仍需对每个 $N$ 控制内部价格和两倍交叉价格。用 $0.038818519988250877$ 是充分条件，改用 $11/250-\mathcal Y(a_4)$ 才是等价版本。这个无穷不等式仍然 OPEN。[ANGULAR_RANK.md](ANGULAR_RANK.md) P457 是平方和。仅在 $D=3^a5^b$ 且 $3^K\le D<3^{2K}$ 这一关，阶数可达 $O(K^2)$，逐段 Cauchy 给出的 $1/D$ 质量上界仍是常数量级。即便处理这一个支撑，尚有其它 top 和交叉费用。

## 13 批的审阅顺序

每批以紧邻的上一批为基线，第 1 批从 `wave4/integration` 的指定提交开始。点批次号看该批文件树，文档链接以本总表所在的完整版本为准。优先审第 1、3、5、9、13 批。第 2、4 批行数主要来自 `code/receipts/`。公开分支每批一个提交，保留相应本地快照的完整文件树，避免公开原始提交的私人邮箱。文中本次研究的历史短哈希只在本地可用。P830 的充分宽度常数在本地 `21e815daf` 从 14 更正为 27，审第 13 批时以更正后的式子为准。

| 批次 | P-NTAIL 编号 | 研究范围 | 入口 |
|---|---|---|---|
| [01](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-01/analysis/persistent/n-tail-20261213) | 01–48 | 尾部定义、旧集余量与 top 3 首轮证书 | [TARGET](TARGET.md)、[RESERVE](RESERVE.md)、[HEAD3](HEAD3.md)、[TOWER_DATA](TOWER_DATA.md) |
| [02](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-02/analysis/persistent/n-tail-20261213) | 49–94 | 多素数方向、阶窗与揭示顺序的限制 | [BOX](BOX.md)、[GRAM](GRAM.md)、[TILING](TILING.md)、[PRECISION](PRECISION.md) |
| [03](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-03/analysis/persistent/n-tail-20261213) | 95–139 | 原 T 的正项等价式与覆盖模型反例 | [SHAPES](SHAPES.md)、[SHARP](SHARP.md)、[SHELL](SHELL.md)、[POSTERIOR](POSTERIOR.md) |
| [04](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-04/analysis/persistent/n-tail-20261213) | 140–158 | 矩估计、局部阶统计与实算反例 | [MOMENT](MOMENT.md)、[RANK_POOL](RANK_POOL.md)、[SYMMETRIC](SYMMETRIC.md)、[ABC](ABC.md) |
| [05](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-05/analysis/persistent/n-tail-20261213) | 159–215 | 四十亿完整前缀、交叉费用与条件判据 | [SMOOTH](SMOOTH.md)、[WEIGHTED](WEIGHTED.md)、[SPLITTING](SPLITTING.md)、[DIFFERENCE](DIFFERENCE.md) |
| [06](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-06/analysis/persistent/n-tail-20261213) | 216–274 | 非零目标的陪集估计与共同周期 | [COSETS](COSETS.md)、[PEEL](PEEL.md)、[SHARED_POWER](SHARED_POWER.md)、[TOP_SADDLE](TOP_SADDLE.md) |
| [07](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-07/analysis/persistent/n-tail-20261213) | 275–353 | 多移位、真实命中与短方向 | [SHIFT_MOMENTS](SHIFT_MOMENTS.md)、[FIVE_SHIFTS](FIVE_SHIFTS.md)、[DENSE_PATH](DENSE_PATH.md)、[SHORT_DIRECTIONS](SHORT_DIRECTIONS.md) |
| [08](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-08/analysis/persistent/n-tail-20261213) | 354–391 | 原生扭点、联合指数与第 21 层计算 | [JET_INDEX](JET_INDEX.md)、[TORSION_RANK](TORSION_RANK.md)、[TOWER_DATA](TOWER_DATA.md)、[DUAL_SPECTRUM](DUAL_SPECTRUM.md) |
| [09](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-09/analysis/persistent/n-tail-20261213) | 392–457 | 真幂点高度、短窗 gcd 与方向平方和 | [FIXED_LOGS](FIXED_LOGS.md)、[INVERSE_JETS](INVERSE_JETS.md)、[ANTICHAIN](ANTICHAIN.md)、[ANGULAR_RANK](ANGULAR_RANK.md) |
| [10](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-10/analysis/persistent/n-tail-20261213) | 458–564 | 高重插值、轨道变形与真点分离 | [TORUS_INTERPOLANT](TORUS_INTERPOLANT.md)、[SHORT_SEPARATOR](SHORT_SEPARATOR.md)、[ORBIT_DEFORM](ORBIT_DEFORM.md)、[TEICH_LINES](TEICH_LINES.md) |
| [11](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-11/analysis/persistent/n-tail-20261213) | 565–677 | 局部商、饱和格高度与混合阶窗口 | [ADELIC_PROFILE](ADELIC_PROFILE.md)、[LOCAL_QUOTIENT](LOCAL_QUOTIENT.md)、[RELATIVE_JET](RELATIVE_JET.md)、[POWER_PLATEAU](POWER_PLATEAU.md) |
| [12](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213-12/analysis/persistent/n-tail-20261213) | 678–797 | 全循环群插值与真幂例外点分类 | [PUNCTURE](PUNCTURE.md)、[FREE_VALUES](FREE_VALUES.md)、[ROOT_FILTER](ROOT_FILTER.md)、[LABEL_BASIS](LABEL_BASIS.md) |
| [13](https://github.com/Samsen879/a303656/tree/persistent/n-tail-20261213/analysis/persistent/n-tail-20261213) | 798–907 | 多幂点重数、对数比证书与高精度插值 | [LOG_RATIO_CERTIFICATE](LOG_RATIO_CERTIFICATE.md)、[EXCEPTIONAL_PROJECTION](EXCEPTIONAL_PROJECTION.md)、[FILTERED_TAYLOR](FILTERED_TAYLOR.md) |

## 可分开的复核任务

- 验证 [TOWER_DATA.md](TOWER_DATA.md) P377 的 $Q_{21}=g_{21}=1$ 及 [SHELL.md](SHELL.md) P128。只取 top 3 且 $k\le21$ 或 $k\ge208$ 时费用上界 $0.043810888162$。中段不在该断言中。
- 尝试反驳 [SHARP.md](SHARP.md) P108–109、[POSTERIOR.md](POSTERIOR.md) 的模型障碍，逐条指出被否定的方法类。不能据此声称有真实全空间覆盖。
- 若审最新的算术路线，先看 [FILTERED_TAYLOR.md](FILTERED_TAYLOR.md) P905–907。依赖 [FREE_VALUES.md](FREE_VALUES.md) P780、[HEAVY_POINTS.md](HEAVY_POINTS.md) P784、[ROOT_FILTER.md](ROOT_FILTER.md) P792–793 和 [LABEL_BASIS.md](LABEL_BASIS.md) P794–796。重点看升到 $p^{se_p}$ 后 $j$ 阶 Hasse 系数只保 $(s-j)e_p$ 位，以及局部解构造与真扭点上的整式恒等消失之间的差别。
- 若审短曲线方向，见 [COMMON_DENOMINATOR.md](COMMON_DENOMINATOR.md) 和 [EXCEPTIONAL_PROJECTION.md](EXCEPTIONAL_PROJECTION.md)。必须逐字保留 (CD1) 的见证假设。[LOG_RATIO_CERTIFICATE.md](LOG_RATIO_CERTIFICATE.md) 的有限证书排除了指定范围的一类见证，不能由此推得小 gcd。
- 标准假设部分见 [INPUTS.md](INPUTS.md)、[SPLITTING.md](SPLITTING.md)、[WEIGHTED.md](WEIGHTED.md) §§3–4。只用写出的 GRH 所能推出的部分，逐一标出另需的假设。未核原文的引文不得作为已证依据。

## 快速复现

从项目根或解压后的根目录开始。以下只做小检查。全窗复算需按各文档的依赖顺序重建中间数据，超大原始表没有随包交付，生成命令和摘要在 [LOG.md](LOG.md)。

```sh
python3 -I -B analysis/wave4/tools/test_fibrekit.py
cd analysis/persistent/n-tail-20261213
python3 -I -B -S code/filtered_taylor.py
python3 -I -B -S code/label_basis.py
python3 -I -B -S code/root_filter.py
```

## 建议交给复核者的问题

请先攻击 P113、P208、P211 的逻辑衔接。每条给 ACCEPT、REVISE 或 REJECT，附精确到公式或代码位置的理由。发现问题时给最小反例或指出哪一行的哪个方向缺证。请列出仍待验证的外部输入，区分已付款的有限部分、尚缺的无穷估计和只否定特定证明方法的结论。若这三项无误，再独立检查 P905–907 能否导出超出局部格指数的新约束。
