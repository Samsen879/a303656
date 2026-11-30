# #787 定理索引附录 · 第十三轮

锚定 #787 草稿头 `3dfbe5baca3f7497d6eb182a8394b3795621aa61`，固定 FOLLOWUP blob `641b003afebf2ede7758373a1faafa7d47519b11`。#913–#923 均按编号核对了题名、固定头、路径和 blob。查验时均是开放且未合并的草稿。 [固定基线][787]

## 原 Type II：已获节省的导子与仍欠的跨侧核

| PR | 指定实际窗内的结论及依赖 | 本轮独立复验与剩余范围 |
|---|---|---|
| [#914][914] | 将 [#905][905] 的四个真实素数精确作 CRT 完备化。在匹配硬带内窗、Cauchy–Schwarz 后的区间指示权下，四类单素数导子合计 \(O(H(E/c)^2X^{-1/250})\)。逐频内估计允许更一般外权。 | 两个原地址、相反符号与四根 CRT 通过。整类节省仅在指定内窗和权下；零频、跨窗单元、混合高导子及全局 Type II 仍开。 |
| [#917][917] | 延用 #914 匹配内窗。两类同侧导子 \(K_1=\ell_1r_1\)、\(K_2=\ell_2r_2\) 合计 \(O_A(H(E/c)^2(\log X)^{-A})\)，对任意固定 \(A\)。先合并导子内的 Ramanujan 相位，再用另一侧的真实素数候选作有符号平均。 | 两个真实伴随对照通过，保持固定低模乘积类，有限净和仍可异号。此处可结清两类同侧项；跨侧需另外估计。 |
| [#918][918] | 依赖 #914 的匹配内窗与 #917 的同侧比较。对跨侧导子 \(\ell_1\ell_2\)，三项含背景因子的分量有任意反对数幂节省，留下 \(\ell_i\mid De_i+w\) 的双移动整除相关。 | 原生零项和正负双整除地址通过。真实双移动条件与原 Vaughan 权下的有符号平均仍未结清。 |
| [#921][921] | 延续 #918。在双整除核中，\(G=\gcd(k_1,k_2)>Z\) 的原权绝对和 \(\ll_\varepsilon H(E/c)^2X^\varepsilon/Z\)。把共同因子约去后，符号恰为 \(\chi_4((k_1/G)(k_2/G))\)。 | 两个 \(G=1\) 的相反符号和一个 \(\delta=G=317>|j|\) 的实地址通过。精确 gcd 公式须保留 \((D,w)\)；剩下的是小 gcd 上的有符号平均。 |
| [#923][923] | 在 #921 的小 gcd 核、#914 的代表指数盒中，按原权绝对和删去 \(|u x_1-v x_2|\le X^{.150}\)、\(1\le u,v\le X^{.100}\)、\(\gcd(u,v)=1\) 的邻域，节省 \(X^{-1/100}\)。\(x_i=k_i/G\)，删项包括非零偏差。 | 三个有限最小偏差 547、1913、1 通过。读素数唯一性比较用区间宽 8000。邻域补集仍只有原有符号权条件，未获主阶节省。 |

这些节省继续使用 [#553][553] 的原切片与归一化，#905 的全平均和全局 Boolean 上界保持原状态。 [#908 的绝对完成范围][908]

## 临界盘与 rank 7

- **#915** 以 [#904][904] 的仿射提升与 [#912][912] 的直向商带为前驱。在 \(|V|<10g\) 的近折返点反解 \(\kappa=k/625\)，斜率带初始半宽 50，仍与同一非 5 标记单元相交。与 #912 合在一起覆盖两个指定临界盘中的互补普通高度区，其中 \(|V|=10g\) 归 #912。轻量复验在 #904 的 \(3,5\) 小夹具把两侧各 10 个矩形残类选成 1 和 0 个逆带叶，与穷举一致，唯一小控 \(s=-32,k=-142500,n=302288487620\)。原生 floor sum 未求值，小 \(k\) 测试各自保留。 [#915][915]
- **#920** 以 #915 的逆带和 [#902][902] 的深度二唯一性为前驱。固定符号、盘与同一标记单元，一个完整逆周期至多一候选。中心区 \(V^2T\le10^6g^3\) 的斜率绝对值落在宽 24 的区间，两个许可模 125 类间距至少 39，故跨双盘、双符号和六余因子合计至多一目标。有限对照两侧各有 20 单位槽，试查 1 和 0 个，唯一小控 \((-18,-87,3113314)\)。原生斜率和提升仍未求值。位长下界只针对显式整数实现。 [#920][920]
- **#913** 沿 [#910][910] 的未饱和 CM gcd。只保存未消去区间积模 \(C^{s_i}\) 的不透明模型中，至少一侧总精度指数须 \(>2^{414}\)。匹配整数完成在相同区间积残数下复现 gcd 1、7。实际阶乘积和原二项式 gcd 仍未求值，rank 7 为 **UNKNOWN**。 [#913][913]
- **#916** 固定的有限多项式 gcd 探针族无法保证检出奇惯性赋值，即使同余和两反射整性条件都成立。复验原 \(C\) 的三个坐标、三个点积及一个行列式均为单位 gcd，并验匹配正负小控。这个探针家族的限制未判定 rank 7。 [#916][916]
- **#919** 给出本原垂直格中非零平方长度与 \(C\) 为整数两平方的精确等价，并可从已给平方向量用有理反射、Gaussian gcd 回收整数见证。三格 86、76、83 个首向量 pivot 及三个最终第二向量检查通过，均无平方范数或非平凡 gcd。原 rank 7 仍 **UNKNOWN**。 [#919][919]
- **#922** 沿 #919 的回收接口。两反射格经定向搬回后 \(3J_+=\mathfrak p^2I,\ 3J_-=\overline{\mathfrak p}^{\,2}I\)，其中 \(\mathfrak p=(3,\sqrt{-C}-1)\)。本轮复验两条字面理想等式及小控。三格可转移已知平方方向，至今未产生原 \(C\) 的平方方向，rank 7 仍 **UNKNOWN**。 [#922][922]

## 保留的原证据与便携入口

- **#911** 仍是这一批同祖先图中唯一已完整复验的 \(11^{16}\) 图族。指定键 211 张 p13 非空图中覆盖 11 张，每张 \(31\cdot11^{39}\)。本轮由固定回执重建已有稠密摘要 `d14dfd2a569ff2ee047c237dac1a371cdc7cf1c8c0d3a861cd49655485ca1083`。较深十一图及其余 200 张图仍由主线程独立回放，均未录为通过。 [#911][911] · [#893][893] · [第十二轮][787-w12]
- **#367** 的最优上极限保持全窗 \(224885250841757/10^{18}\) 与各固定模 216 切片 \(227577731963248/10^{18}\)，分母是原窗与相应切片的整数数。**#356** 保留有限共同 CRT 父类 \(348499/348511\) 物理行和 4788 对已验范围。**#693** 保留固定 index 76 的 19487171 个父点与模 \(11^{11}\) 首次全灭绝；合并器读取固定 #345 账本，独立全生成尚未完成。**#765–#774** 的逐条原证书与量词保留在冻结首轮索引。 [#367][367] · [首轮固定索引][787-initial] · [第二轮][787-w2] · [第三轮][787-w3]

在本目录运行 `python3 -B check.py` 校验 38 个固定 blob、11 项回执与既有 #911 账本；`python3 -B check.py --replay-light` 独立重跑本轮轻量脚本，其中 #918/#921/#923 使用 Node，其他使用 Python 标准库。本轮使用 Node v24.22.3。原文件与依赖见 [源映射](source-map.json)，证书范围、当前值与待验项见 [清单](manifest.json)，计时和摘要见 [回执](receipts/light-runs.json)。

[367]: https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md
[553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md
[893]: https://github.com/Samsen879/a303656/blob/27a293fbf6c93156a04ee8bd463256dd2e6d6041/analysis/index14_j9_first_key_census_and_new_chart/README.md
[902]: https://github.com/Samsen879/a303656/blob/46a970c949327c1e1900a1e2fa76de0a86630e37/analysis/native-critical-disk-depth-two/README.md
[904]: https://github.com/Samsen879/a303656/blob/b104f90079583f5938be54cfdcc466180ce4da17/analysis/native-critical-affine-floor-filter/README.md
[905]: https://github.com/Samsen879/a303656/blob/8cacc0a12caa83314eb35ae5bfcd79ba35edf794/analysis/native-typeii-long-gap-completion/README.md
[908]: https://github.com/Samsen879/a303656/blob/dd2573a33a30138724ac09d7a2464956559a0cd4/analysis/native-label-gram-completion-obstruction/README.md
[910]: https://github.com/Samsen879/a303656/blob/a2d452f12f959b5911b5c52aa5fa4b0de6119160/analysis/rank7-prime-blind-unsaturated-cm-gcd/README.md
[911]: https://github.com/Samsen879/a303656/blob/549e015bfe61841ce75a34c28cef4d4053707cd0/analysis/index14-j9-eleven-chart-p16/README.md
[912]: https://github.com/Samsen879/a303656/blob/d9f0771e2860a6e33eee47b928a7a8706519fb07/analysis/native-critical-quotient-ribbon/README.md
[913]: https://github.com/Samsen879/a303656/blob/e7676482a0daca6adf46c9a30475d50925d53c8d/analysis/rank7-cm-opaque-product-oracle/README.md
[914]: https://github.com/Samsen879/a303656/blob/61a00c1c4edd55893193ae9156985c3965232a97/analysis/native-typeii-signed-prime-conductor/README.md
[915]: https://github.com/Samsen879/a303656/blob/eafc99115c2e467bd60de469168f395c89c525a8/analysis/native-critical-inverse-turning-ribbon/README.md
[916]: https://github.com/Samsen879/a303656/blob/6b537c1b4ad26e7051bcbb4db81ad327922feb38/analysis/rank7-fixed-polynomial-probe-obstruction/README.md
[917]: https://github.com/Samsen879/a303656/blob/4a4fd91a89c391be6d1de9109cd5077cae4b85f7/analysis/native-typeii-same-side-conductors/README.md
[918]: https://github.com/Samsen879/a303656/blob/2bc8645c712d03771c1b1eb48c82814ae0cd8161/analysis/native-typeii-crossside-ramanujan-core/README.md
[919]: https://github.com/Samsen879/a303656/blob/7030ca37553e10a14faeb928372a5ae3d5b11f4a/analysis/rank7-perpendicular-gauss-descent/README.md
[920]: https://github.com/Samsen879/a303656/blob/da2aa13c8906b22bbd6a741616962c40fbf35959/analysis/native-critical-inverse-cycle-center/README.md
[921]: https://github.com/Samsen879/a303656/blob/fb37ed015fd0fa81bd0ef1aaa0578994229efb38/analysis/native-typeii-crossside-gcd-tail/README.md
[922]: https://github.com/Samsen879/a303656/blob/c970a36f2a4373fbaeaec74ec1b3ccd52dcff7c3/analysis/rank7-perpendicular-ideal-neighbors/README.md
[923]: https://github.com/Samsen879/a303656/blob/e78579107e389aa2d651c006eb9161374a227103/analysis/native-typeii-small-gcd-near-ratios/README.md
[787]: https://github.com/Samsen879/a303656/blob/3dfbe5baca3f7497d6eb182a8394b3795621aa61/analysis/research-index/FOLLOWUP.md
[787-initial]: https://github.com/Samsen879/a303656/blob/3dfbe5baca3f7497d6eb182a8394b3795621aa61/analysis/research-index/README.md
[787-w2]: https://github.com/Samsen879/a303656/blob/3dfbe5baca3f7497d6eb182a8394b3795621aa61/analysis/research-index/wave-02/README.md
[787-w3]: https://github.com/Samsen879/a303656/blob/3dfbe5baca3f7497d6eb182a8394b3795621aa61/analysis/research-index/wave-03/README.md
[787-w12]: https://github.com/Samsen879/a303656/blob/3dfbe5baca3f7497d6eb182a8394b3795621aa61/analysis/research-index/wave-12/README.md
