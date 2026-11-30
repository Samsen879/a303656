# #787 定理索引附录 · 第十轮

基线是 #787 草稿头 `a52b72e2e64023539e5f7c788cc85a093015cc7a`，固定 FOLLOWUP blob `6f5c3e152a8e43d133eb304da94e2b9831d8d3fb`。#888–#893 均按 PR 编号核对题名、固定头和路径，查验时为开放且未合并的草稿。 [固定基线][787]

## #893 · 固定 j9 父球的覆盖与同祖先新图

**模 \(11^{12}\) 的 1331 个候选首键中有 121 个活键。指定首键 \((8,10,3,0,5)\) 在模 \(11^{13}\) 恰有 211 张非空源图。#880 只闭合其中的 \(s=0\) 图。另一个同祖先 \(s=1\) 图在模 \(11^{15}\) 有 \(21\cdot11^{37}\) 个原坐标根。** 这里固定 index 14、\(j=9\)、twist 1、\(x_0=1\)、标签 \((1740,1722,1688,1362)\)、\(\alpha=(1,47,9,0)\)。 [#893][893] · [#880][880]

| 层及范围 | 精确覆盖 |
|---|---|
| p12，完整指定 j9 父球 | 11 键各 \(11^{33}\)，99 键各 \(11^{30}\)，11 键各 \(21\cdot11^{33}\)，1210 键为空。原坐标根合计 5622214860437469324446965128278436001。 |
| p13，仅指定首键 | 1210 张二次候选图中 209 张活，11 张四次候选图中 2 张活。按每图仿射块数 121、11、1331 分为 176、33、2 张，总根数 \(231\cdot11^{33}\)。闭图以外 210 张在 p13 占 \(230\cdot11^{33}\)。 |
| p14、p15，仅新 \(s=1\) 图 | p14 为 \(11^{36}\)。p15 原第 28 行新位为 \((a+b+8)(a+4b)\)，两线在 \((4,10)\) 相交，合计 21 个活块。每块 \(11^{14}\) 个场解乘 \(11^{23}\) 的原坐标尾位权。 |

两图共用未约化中心 \((41,32,3,0,5)\) 和同一祖先截面。族原点为 \(q_0=(9s^2+4s+2,s,0,\ldots,0)\)，头两项模 11。新图原点是 \((4,1,0,\ldots,0)\)。旧图的 \((a,b)=(0,0)\) 在原第 28 行进位为 2，新图在该点为 0，邻图的进位须逐图重读。新图的模 \(11^{16}\) 提升、其余图的高层和另外 120 个活键的 p13 分类仍未完成。 [#893 固定证明][893]

| 账本 | SHA-256 |
|---|---|
| 全首键 p12 | `d3ae1b9b31104c8c0352d89cfc3ebb03333825e4914f8187ad9533fd9cd92cc2` |
| 指定键 p13，密集记录 | `2cf2daf1deac7311b6e12c5338153189d2bc80c9d8e02e751fba2de8bd0293c7` |
| 指定键 p13，带完整祖先路径的稀疏记录 | `a3b9e4c0b86a10d17bd00eab1a69ad85239daa98fe54fb7923bcdd843bb5be9d` |
| 新图 p15 完整系数 | `a11be14648db1ffe5142e97102b6f7a44673d7f1dd53a16f48f08abafea861c4` |

主线程已独立回放两组完整账本和原坐标控制。本轮沿用其全量证据，核对固定的公开回执，从计数公式重建 p12 摘要，从两线公式重建 p15 场标签摘要，并重跑了 p15 的两组独立有理卷积。正控 33 行模 \(11^{15}\) 均为零，秩为 27／27。负控 33 行通过 \(11^{14}\)，下一位为 `{14:8,15:7,28:3}`，秩为 27／28。本轮另由 32 个原坐标顶位方向直接复算两组秩。完整冻结入口为 `python3 -u -B sources/893/cover12.py "$FIXED_771_STACK"` 和 `python3 -u -B sources/893/next_chart.py sources/823/replay9_p15.py "$FIXED_771_STACK" --cert`，以已组装的 #771 目录为输入。 [公开回执][893-log] · [#771 算术栈][771] · [#823 固定前驱][823]

## 其他范围变化

- **#888，普通高度的互补符号支。** 在 \(|k|>g^3/(1000T^2)\) 用确切商写出两支；负斜率支恒 \(k<0\)，余因子 104 的 \(kT/g^2\) 禁区是闭区间 \([-14213,-13201]\)。正斜率支有 \(\operatorname{sgn}k=\operatorname{sgn}(V-V_0)\) 且 \(|V-V_0|>g^2/(20000rT)\)，其中 \(V_0=(\delta-p^2)/(2p)\)。三个惯性零标记仍约束 \(V\in(103\cdot131\cdot151)/5^m\cdot\mathbb Z\)。结合 #886 的小 \(k\) 范围，得到全普通图的初等深度界 \(m<3C/8\)。已有 #837 的数值界 \(m\le7372321460575019494959\) 更强。本轮复验两个小型原标签符号和旋转控制。 [#888][888] · [#886][886] · [#837][837]
- **#889、#891、#892，字面剩余 \(W_0\) 的阶与重数。** #889 在 #878 的 \(b=0\) 对 4160 个消元式逐一验 gcd，对任意实际 \(p\mid W_0\) 得 \(\min_{1\le j\le64}\|jE\|_d\ge65\)，故 \(d\ge4225\)、\(\operatorname{ord}_p(\epsilon^E)>64\)。#891 把消元式预算扩到整素数幂，\(V(B)\) 为阶不超过 \(B\) 的各素数最大功率所成乘积时，\(\log_2 V((s+1)^2-1)\le s(s+1)(18s+4)\)。某个实际全素数幂的阶因此大于 \(10^{112}\)，该素数幂大于 \(\tfrac34\,10^{112}\)。#892 给每个实际因子 \(v_p(W_0)=r_p+v_p(E-\kappa_p)\) 和全阶 \(d p^{\max(0,v_p(E-\kappa_p))}\)，将模 \(p\) 已有的大阶与深度提升分开。已移除的 73、1319、4909 的原范数赋值为 2、2、1。没有识别新的 \(W_0\) 因子，分裂类型及原两平方性仍未定。 [#889][889] · [#891][891] · [#892][892]
- **#890，固定局部模型与真同时素性。** 在原短线窗、原硬权、\(b(m)b(a)\) 和 \(g=1\) 下，对有固定裕量的四指数盒，实际惯性双素数校正的聚合上界是参考积分乘核损失 \(8\alpha\rho/(\rho-\mu)^2\)，参考前因子为 \(C_{\rm sh}/16\)。固定模的负号换元 \((\ell,r)\mapsto(-\ell,-r)\) 保持局部加权解数。仅把 \(p,r\) 素性替换为固定模单位密度时，惯性校正和分裂伴随的差为 \(o(1)\)，仍保留实际窗口及真实 \(q,\ell\)。两类各有真实 \(a=1\) 对照。真实同时素性相对模型的误差和 \(T_+-T_-\) 的符号仍未定。 [#890][890] · [#885][885] · [#553][553]

## 离线复验与已有记录

在本目录运行 `python3 -B check.py --replay-light` 可核对 28 个固定 Git blob、独立小型算术和六项轻量复验。可选 `--stack "$FIXED_771_STACK"` 校验完整冻结算术栈。首次实跑的退出码、耗时和 SHA-256 见 [回执](receipts/light-runs.json)，固定头、路径、证据依赖见 [源映射](source-map.json)，范围见 [清单](manifest.json)。本轮未额外重跑继承的 47 门全集，#889/#891/#892 本轮实际执行的是各自固定脚本所含的原门控制。

#367 的真实整数例外比例上极限保持全窗 \(224885250841757/10^{18}\)，任一固定 mod-216 切片 \(227577731963248/10^{18}\)，分母分别为 \(X<n\le2X\) 的全窗整数数和该切片整数数。 [#367][367]

[787]: https://github.com/Samsen879/a303656/blob/a52b72e2e64023539e5f7c788cc85a093015cc7a/analysis/research-index/FOLLOWUP.md
[837]: https://github.com/Samsen879/a303656/blob/d9307ce316052242be3760703aed2b23323404e1/analysis/marked-triple-effective-maximal-pole-depth-exclusion/README.md
[880]: https://github.com/Samsen879/a303656/blob/3cd98bb4cc34bd398eca08dc7a2bb2c45fae8fca/analysis/index14_j9_p20_fixed_chart_extinction/README.md
[886]: https://github.com/Samsen879/a303656/blob/277e43b863b60df3eebdab0b19518c2f58b54fa9/analysis/marked_triple_all_depth_small_k_contraction/README.md
[888]: https://github.com/Samsen879/a303656/blob/a6598e1ea7423d9ca8635788180f9a57d489174b/analysis/marked_triple_large_k_native_sign_branches/README.md
[889]: https://github.com/Samsen879/a303656/blob/0cf57daad66cd3ca4cefc3d98b1ef9c2213a04bd/analysis/pell250_literal_residual_pell_order_gap/README.md
[890]: https://github.com/Samsen879/a303656/blob/8af57b3906a25a30cb146d427bd3b9b5e20cd43c/analysis/boolean_native_prime_pair_aggregate_local_limit/README.md
[891]: https://github.com/Samsen879/a303656/blob/3677b2a679c52357f8646ee5897eb9a058755a6e/analysis/pell250_literal_prime_power_order_mass/README.md
[892]: https://github.com/Samsen879/a303656/blob/bbcb52627a245fa386b1a59b2a0978486e60a7a2/analysis/pell250_literal_padic_depth_distance/README.md
[893]: https://github.com/Samsen879/a303656/blob/27a293fbf6c93156a04ee8bd463256dd2e6d6041/analysis/index14_j9_first_key_census_and_new_chart/README.md
[885]: https://github.com/Samsen879/a303656/blob/35f5067a5d2c1aa53231d096d0fac411ceb226ff/analysis/boolean_native_two_prime_tail_dispersion_boundary/README.md
[553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md
[367]: https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md
[771]: https://github.com/Samsen879/a303656/blob/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts/README.md
[823]: https://github.com/Samsen879/a303656/blob/7896126c753d181471896daba44da1cdc436b488/analysis/index14-j9-p15-two-surviving-lines/replay9_p15.py
[893-log]: https://github.com/Samsen879/a303656/blob/27a293fbf6c93156a04ee8bd463256dd2e6d6041/analysis/index14_j9_first_key_census_and_new_chart/replay-output.txt

## 随后发布端复验

- [#894](https://github.com/Samsen879/a303656/pull/894) 证明原定向实际素数对符号差的 Vaughan 第一型项消去，不是第二型或总差的结论。
- [#895](https://github.com/Samsen879/a303656/pull/895) 给供应了实际余因子后的额外 (p)-adic 精度门槛，[#896](https://github.com/Samsen879/a303656/pull/896) 精确转运指定短阶关系。两者不判定字面余因子的两平方性。
- [#897](https://github.com/Samsen879/a303656/pull/897) 用同一实际商的三次行列式，在互补 (|k|) 范围薄化原普通高度候选。发布端重算六读数投影表和行列式的约化精度对照；原生候选仍未决定。

以上不是本轮记账的六项轻量复验。
