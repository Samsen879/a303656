# #787 定理索引附录 · 第十一轮

锚定 #787 草稿头 `20fe735e5e51a809a7b023f5f1640a75725f40fe`，固定 FOLLOWUP blob `2a0109e0564aa9e579803cd75021a49b09d0f5a0`。按编号核对了 #894–#902 的题名、固定头和路径。查验时均为开放且未合并的草稿。 [固定基线][787]

每项都独立执行了固定头的轻量脚本。下表最后一列列出实际复验及对公认范围的影响；解析估计仍由各原证明承担。

| PR | 结论、范围及依赖 | 独立复验与最优结果 |
|---|---|---|
| [#894][894] | 沿用 [#553][553] 的支撑与 [#890][890] 的紧盒，真实带权有符号素数对在原窗口保留 \(b(m)b(a)\)、\(g=1\) 和真实 \(\ell,r,q\)。令 \(U_0=X^{1/80}\)，高轴完整 Vaughan Type I 项为 \(O_A((\log X)^{-A})\)。其余项的权为 \((\mu_{>U_0}*\Lambda_{>U_0}*1)/\log X\)。 | 验了除去共因子的实际同余分支和定模有限控制。Type I 的解析消去把问题归约为真实 Type II 有符号和，其符号和全局最优界仍未定。 |
| [#895][895] | 依赖 [#889][889] 的 \(d\ge4225\)、[#891][891] 的 \(10^{112}\) 阈值和 [#892][892] 的分支距离。给定 \(p\mid W_0\) 且 \(d\le10^{112}\)，取最大 \(k\) 使 \(dp^k\le10^{112}\)，则超阈恰当 \(j_p\ge k+1\)；\(k\le29\)，只需初始深度 \(r_p\) 之后至多 30 位。 | 验了整数阈值和 \(e=73\)。所用 Bugeaud–Laurent 显式估计不足以把素数幂阈值升级为素数大小结论，也没有找到除数。 |
| [#896][896] | 由 [#892][892] 的分支深度，把短阶关系传到全 \(p\) 幂。在单位和异根条件成立且两个深度不等时，原赋值等于二者较小值；等深可再抵消。对 \(p\mid W_0\)，排除 \(dp\mid bE\pm a\) 的三组 \((a,b)=(20,9),(28578,17107),(230,1521)\)。 | 六个 gcd、四个深度对照与 \(e=73\) 通过。已移除的 1319 用不同深度得到原赋值 2；等深对照说明需要严格区别。仅排除所列阶族，\(W_0\) 两平方性未判定。 |
| [#897][897] | 依赖 [#888][888] 的互补实界。在 \(H<n\le2H,\ |k|>g^3/(1000T^2)\)，三次行列式在指定 5 进层禁止四个不同子类同时有解；结合六处原商标记给全六余因子、全正深度目标数界 \((T/g)5^{-\nu/100}/60000\)。 | 六个投影、两相位三次系数和有限行列式控制通过。该同范围上界随后由 #900 改进。 |
| [#898][898] | 沿用 [#878][878] 的字面余因子、[#891][891] 的全素数幂阶和 #896 的转移。对字面 \(W_0\) 的全素数幂阶，联合最小公倍数 \(>10^{336}\)。可用一个迹范数约束整个块；不同符号的 CRT 一致性由 \(\gcd(d_i,d_j)\nmid2bE\) 的边控制。饱和除数 \(A\equiv3\bmod4\) 才给原范数否决。 | 相反符号的联合关系、1319 饱和反控、\(e=73\) 通过。联合阶下界加强了可排除的周期模型，仍没有 \(W_0\) 的饱和 \(3\bmod4\) 块。 |
| [#899][899] | 依赖 #894 的 Type II 余项。两轴 Vaughan 因子均至少 \(X^{8/25}\) 时，两种换序的模数对几何平均素数尺度之比至少为 \(X^{31/300}\) 的量级。在 \(a=13\) 的真实中选点和短物理窗内，两种换序的本原特征投影各保留几乎全部点质量。 | 复验实际地址、两个模数和余数，各重新算得相对下界 \(>0.999999\)。有限本原质量显示直接删大导子会丢项。跨模数或完整窗口的有符号抵消仍待估计。 |
| [#900][900] | 在 #897 的同一范围加二次行列式。二次系数在两相位各有一个简单零，临界中心为 \(14332,1293\bmod5^6\)。在盘外且满足所给深度与精度条件的层，每父类至多两个占用子类。另单列两盘及高深度，合计上界 \((T/g)5^{-\nu/40}/3600\)。 | 两盘、二次赋值和合计计数通过。对原互补范围严格改进 #897；未求值余下候选。 |
| [#901][901] | 依赖 [#878][878] 的移除块、[#892][892] 的互反四次式及 #898 的饱和目标。原坐标场即使添 \(i\) 也只含同一迹支的两根。在共同域中固定两根且特化分母为单位时，简单约化令 gcd 只能为 1 或 \(W_0\)。按素数幂切换根可分块。 | 固定根与混合 CRT 根在已移除 \(73^2,1319^2\) 上分别给平凡、非平凡对照。该方法限制没有找到 \(W_0\) 的因子，也没有判定其分裂或范数。 |
| [#902][902] | 依赖 #900 两盘。中心模 125 为 82、43，两盘均有 \(1+s^2\equiv100\bmod125\)，故确切深度为二。盘内每个绝对斜率跨双符号和六余因子至多一个普通高度目标。完整提升间距与 103 的零标记排除余因子 46、104 的符号碰撞。 | 验了深度、六个原生单元和符号碰撞。每盘每余因子可 CRT 构造不限制高度的实际整数目标。新结论加强深度限制和逐斜率唯一性；两盘的普通高度存在性仍未定。 |

## 保留的证据范围

- **#367** 的真实整数例外率最优上极限保持全窗 \(224885250841757/10^{18}\)、固定模 216 切片 \(227577731963248/10^{18}\)。分母分别是原窗整数数及该固定切片整数数。 [固定 #367][367]
- **#356** 保持 5,000,000 内物理行 \(348499/348511\) 的共同 CRT 父类原覆盖。原联合 5/29、有限翼及 4,788 对全部复验仍由第一、二轮证据支持，指定整数的指数高度仍开放。 **#693** 保持固定 index 76 种子 \(11^7=19487171\) 父点的原 33 行合并账本，模 \(11^{11}\) 首次完整灭绝。合并复验读取固定 #345 账本，其独立全生成仍未完成。 [第一轮冻结索引][787-initial] · [第二轮回执][787-w2] · [第三轮 #345 范围][787-w3]
- **#765–#774** 各自证据保留在首轮冻结索引。#765、#768、#774 分别是无限原整数三重构造、普通高度的两个早范数、固定图的三重因子窗；#766、#770、#772 保留各自 Pell-29 相位和参数族；#767、#769、#773 保留各自布尔子单元、粗均值与有符号端点范围；#771 保留 index 12 三薄父球的 \(11^{14}\) 计数。这些条目及其原证书口径继续与本轮结果并列。 [第一轮冻结索引][787-initial]
- **j9 计算**继续沿用第十轮已验的 121 个活 p12 首键、指定键 211 张 p13 非空图和 \(s=1\) 单图的 p15 计数。十一张图模 \(11^{16}\) 的全量独立复演仍由主线程进行，本轮状态为待完成。 [#893 当前固定说明][893] · [第十轮固定回执][787-w10]

## 便携复验

在本目录运行 `python3 -B check.py --replay-light`，核对 32 个固定 Git blob、九项运行回执，并独立重跑各轻量脚本。源文件保留原字节，检查器另复算了 30 位精度不等式、六标记密度、两盘模 125 的深度值和有限本原投影。每条运行的退出码、耗时、摘要见 [回执](receipts/light-runs.json)，依赖见 [源映射](source-map.json)，范围与最优状态见 [清单](manifest.json)。

[894]: https://github.com/Samsen879/a303656/blob/8a8888ec71cd0f214ae0f5cfb2344b912f42c66d/analysis/boolean_native_signed_prime_pair_type_i/README.md
[895]: https://github.com/Samsen879/a303656/blob/06cf7060a830eea2a23fac1c1b0f6f760f9ee15d/analysis/pell250_literal_padic_log_precision_boundary/README.md
[896]: https://github.com/Samsen879/a303656/blob/fc7819f2e0442924d230fb2b59d4244bd425a98d/analysis/pell250_literal_short_order_depth_transfer/README.md
[897]: https://github.com/Samsen879/a303656/blob/3f7a185308068fe48dea03caa0b397053b6be322/analysis/marked_triple_all_depth_cubic_determinant_thinning/README.md
[898]: https://github.com/Samsen879/a303656/blob/da9d296b546585e3e4d2d7d13be847903835628c/analysis/pell250_literal_joint_order_and_saturated_veto/README.md
[899]: https://github.com/Samsen879/a303656/blob/138352bb4b9e6657b31b5c4b3bd166256d0873ec/analysis/boolean_native_type_ii_primitive_barrier/README.md
[900]: https://github.com/Samsen879/a303656/blob/995ffbc161ff824e91e8e18701eeea05d5a52119/analysis/marked_triple_quadratic_critical_disk_thinning/README.md
[901]: https://github.com/Samsen879/a303656/blob/474b812063d02031cdd8c739d0b51f5aa06903fa/analysis/pell250_uniform_quartic_root_comparison_barrier/README.md
[902]: https://github.com/Samsen879/a303656/blob/46a970c949327c1e1900a1e2fa76de0a86630e37/analysis/native-critical-disk-depth-two/README.md
[367]: https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md
[553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md
[878]: https://github.com/Samsen879/a303656/blob/7b3b8f0af4850465b6cb435eadffae7f569bbd39/analysis/pell250_plus2_coprime_donor_blocks/README.md
[888]: https://github.com/Samsen879/a303656/blob/a6598e1ea7423d9ca8635788180f9a57d489174b/analysis/marked_triple_large_k_native_sign_branches/README.md
[889]: https://github.com/Samsen879/a303656/blob/0cf57daad66cd3ca4cefc3d98b1ef9c2213a04bd/analysis/pell250_literal_residual_pell_order_gap/README.md
[890]: https://github.com/Samsen879/a303656/blob/8af57b3906a25a30cb146d427bd3b9b5e20cd43c/analysis/boolean_native_prime_pair_aggregate_local_limit/README.md
[891]: https://github.com/Samsen879/a303656/blob/3677b2a679c52357f8646ee5897eb9a058755a6e/analysis/pell250_literal_prime_power_order_mass/README.md
[892]: https://github.com/Samsen879/a303656/blob/bbcb52627a245fa386b1a59b2a0978486e60a7a2/analysis/pell250_literal_padic_depth_distance/README.md
[893]: https://github.com/Samsen879/a303656/blob/27a293fbf6c93156a04ee8bd463256dd2e6d6041/analysis/index14_j9_first_key_census_and_new_chart/README.md
[787]: https://github.com/Samsen879/a303656/blob/20fe735e5e51a809a7b023f5f1640a75725f40fe/analysis/research-index/FOLLOWUP.md
[787-initial]: https://github.com/Samsen879/a303656/blob/20fe735e5e51a809a7b023f5f1640a75725f40fe/analysis/research-index/README.md
[787-w2]: https://github.com/Samsen879/a303656/blob/20fe735e5e51a809a7b023f5f1640a75725f40fe/analysis/research-index/wave-02/README.md
[787-w3]: https://github.com/Samsen879/a303656/blob/20fe735e5e51a809a7b023f5f1640a75725f40fe/analysis/research-index/wave-03/README.md
[787-w10]: https://github.com/Samsen879/a303656/blob/20fe735e5e51a809a7b023f5f1640a75725f40fe/analysis/research-index/wave-10/README.md
