# #787 定理索引附录 · 第七轮

本轮以 #787 草稿头 `4f48bc4494f9e136947b391d90ab378ceea53410` 为锚。#856–#867 均已按 GitHub PR 编号核对题名、固定头和变更路径。查验时均是开放且未合并的草稿，共同报告的 main base 为 `21ca85cc4eb2058ea165ceedabeb60425532a54d`。[基线说明][787]

| 成果链 | 本轮可用结果 | 仍待解决 |
|---|---|---|
| [#857][857]、[#862][862]、[#863][863] | 基本负 Pell 单位判据、两类无限排除族、保留六读数的同余迁移 | 其他残余范数、真实极点方向与普通高度目标 |
| [#858][858]、[#859][859]、[#866][866] | 实际窗口正高度项、统一截尾，以及一个正计数子带的严格核改进 | 中心化有界余项的符号、原商互素恢复、全局 \(\pi/2\) 改进 |
| [#860][860]、[#861][861]、[#864][864]、[#867][867] | 原 +2 的奇赋值否决、有限可移动壳逃逸、锁定方向筛和四形式等价判据 | 保护轨道上的整数 +2 见证、全部锁定阶与实际整数覆盖 |
| [#856][856]、[#865][865] | 额外平方条件下的移动覆盖界。另有不限制高度的显式深度一构造及配对失败控制。 | 一般移动覆盖的保护点、深度一的大斜率普通高度情形 |

## 基本负 Pell 单位与保六读数迁移

- **#857 基本单位判据。** 若 \(x^2-D5^{2t}=-1\) 且 \(D\) 为奇正非平方，任何 \(x>0\) 解都来自 \(\mathbb Z[\sqrt D]\) 的基本负范数单位。实际极点式 \(1+s^2=5^mB\) 因而按深度奇偶只须看 \(D=B,5B\)，每种奇偶至多一个 \(|s|\) 和一个深度。基本系数必须是 5 的幂。双近平方族 \(B-1,5B-1\) 均为平方时，正深度只可能为一。原窗 \(0.35\lambda<|s|<0.51\lambda\) 落在相邻 Pell 值之间，分界指数为 2054759297846869940908，因此该族在六余因子的普通高度均被排除。\(B=20737,s=322\) 是窗外深度一算术控制。 [#857 固定证明][857]
- **#862 一个能通过原六读数的排除族。** 正解的根式系数 \(y<4D-3\) 即可认证基本性，因为基本单位的立方系数至少为 \(4D-3\)。取 \(c_j+13a_j\sqrt5=(408+182\sqrt5)(9+4\sqrt5)^{70j}\)，\(B_j=a_j^2+1\) 的基本系数为 \((1,13)\)，两种奇偶都排除所有正深度。\(j\equiv57\bmod12480\) 的子族却在形式深度 146496、因子 \(2\cdot5^\nu\) 通过六个原商投影。按模 \(64,27,103,127,131,151\)，\(A=1+s^2\) 的投影是 \((5,26,59,75,47,75)\)，归一化目标读数是 \((16,2,0,73,0,0)\)。 [#862 固定证明][862]
- **#863 同余迁移。** 固定 \(a\bmod M\)，一个系数 \(b\) 的正整数种子即可通过 \((9+4\sqrt5)^{Jj}\) 迁移，其中 \(J\) 是模 \(Mb\) 的单位阶。\(a\) 增长后 \(b\) 遂满足基本系数短界。在 \(5(a^2+1)\) 全为非平方的余类，种子的存在等价于 \(b\) 在该类某处为基本系数，并保证无穷多次发生。原标记种子的奇次幂提供无穷多个含 13 的系数 \(b_h\)，且可引入任意给定有限素数集之外的新因子。迁移保留 \(B\equiv201369819077\bmod L\)，其中 \(L\) 是六读数模数乘积，故保留同一 CRT 投影。正深度整数方向仍被 Pell 排除。 [#863 固定证明][863]

## 实际 Boolean 窗、高矩及移动素数子带

- **#858 正高度项。** 在 \(X<n\le2X,\ n\equiv4\bmod216\)，用原高块 \(X^{1/2}<t\le X^{3/4}\)、低块 \(s\le X^{1/4}\)、空掩码和两轴 \(\sqrt{\log X}/M_X\) 归一化。设 \(L=\log X\) 并先固定 \(Q=432\cdot5\cdot49\) 的倍数 \(R\) 和 \(B>0\)。以实际格点数为权将每条模 \(R\) 纤维按 \(\lceil L^B\rceil\) 个等长物理窗再投影。新旧投影之差 \(D_X\) 的混合项乘 \(L^2\) 后趋于正值，其高度方差是 \(1-2(\log2)^2\)，另乘 \(I_HI_L/(4J_HJ_L)\) 和固定纤维剖面的混合均值。\(R=Q\) 的一个纤维给出的严格有理下界为 \(\kappa_H\kappa_L\cdot1221615631/108673245000000\)，其中 \(\kappa_H=5KJ_H/21,\ \kappa_L=KJ_L/21\)。高度投影内除去显式曲线后的混合积为 \(O(L^{-4})\)，全正交余项仍未定号。 [#858 固定证明][858]
- **#859 截尾。** 对实际单元 \(C=I\cap\{n\equiv a\bmod R\}\) 的 \(N\ge1\) 个格点，\(432\mid R\)，固定 \(r\ge3\) 的条件矩至多为常数乘 \((L/\log(2N))^{r/2}\prod_{p\mid R,\ p>2r,\ p\equiv3(4)}(1+c_r/p)\)。固定 \(R\) 且全部非空单元 \(N\ge X^\theta\) 时，可任由物理分区数增长，也可按实际两轴值选异常集 \(E\)。中心化混合尾由 \(\Pr(E)^{1-2/r}\) 控制，阈值 \(T\ge1\) 截断并再中心化的误差为 \(O(T^{2-r})\)。取 \(T=L^\eta\) 并选足够大的固定 \(r\)，可达到任意固定的反对数幂误差。剩下的是有界部分的同目标有符号相关。 [#859 固定证明][859]
- **#866 正计数的子带上界。** 维持同一个共享相位归一化，固定子矩形内取固定素数核 \(K_{\rm fix}=\pi/(2(1-\alpha-\beta))\) 与移动高轴素数核 \(K_{\rm mov}=3\pi\sqrt2\,\alpha/[4\sqrt{1-\alpha}(\alpha-\beta)^{3/2}]\) 的最小值。相应的正质量上极限以 \(C_{\rm sh}/4\) 乘该最小核积分为界。于 \((0.69,0.70]\times(0.19,0.20]\)，核比平方至多 \(2160/2401<0.95^2\)。原生控制 \(X=1728000,n=2506036\) 有 \(p=21433,q=17\)。反向移动低轴的非例外单个商纤维至多一个候选。在标准绝对余项预算下，最优双尺度矩形筛的常数是联合筛的 \(\sqrt3\) 倍。这些结论用于原正计数，施加 \(g=1\) 仍给正计数上界。减去同余与高度后的中心化积仍须另估。 [#866 固定证明][866]

## 保护 Pell-250 的原 +2 范数

- **#860 命中。** 原轨道 trace \(X=\gamma+\gamma^{-1}\) 给 \(f(X)=X^2+356X+3284=2000(t+2)\)。将阶 37 的 trace 多项式模 \(f\) 降为线性后取代数范数，得到惯性素数 14207，并验其在实际保护余类的阶及提升。\(k\equiv58\bmod1051318\) 的原整数 \(t+2\) 赋值恰为一。与旧 \(1319\) 偶赋值类 CRT 合并，得到 \(k\equiv887172806406562\bmod1205338714243682\)，同时 \(v_{1319}=2,\ v_{14207}=1\)。 [#860 固定证明][860]
- **#861 逃逸。** 对任意有限个可移动素数阶 \(\ell>5\)，在步长 \(D\) 与各 \(\ell\) 互素的子轨道上，令指数 \(m\) 被不超过 \(|\operatorname{Res}(f,\Theta_\ell)|+1\) 的最大 \(\ell\) 幂整除，便可不分解结果式而同时绕过这些整壳。CRT 得正密度子轨道。全阶 37 壳的控制用 \(37^{40}\)，同时保留 \(v_{1319}(t+2)=2\)。无穷阶只给 profinite 逃逸点，整数逃逸与整数范数存在仍未判定。 [#861 固定证明][861]
- **#864 锁定筛。** 当 \(\ell\mid M,\ell\nmid R\)，对候选惯性 \(p\) 写 \(p-(10/p)=\ell^a C\)。若可命中阶 \(\ell\)，唯一候选方向是 \((g^C)^{RC^{-1}\bmod\ell}\)，可不作离散对数先测阶和 \(f\) 的 trace 值。阶 13、17、29 的结果式全分解已验，每个惯性因子均被群大小或锁定方向否决。47、53 仅核验指定因子 283、211，trace 残值分别为 108、24。 [#864 固定证明][864]
- **#867 精确充要判据。** 任一保护 \(N=t+2\)，两平方等价于有一个判别式 \(-71\) 的二元整型表示 \((a,b,c)=(1,1,18),(2,1,9),(3,1,6),(4,3,5)\)，或相应平方测试 \(4aN-71y^2=s^2,\ s\equiv by\bmod2a\)。表示给定后，用模逆与 Gaussian gcd 恢复坐标，无须分解 \(N\)。\(Y=20001\) 的非保护控制恢复 \((7750061,-34931259)\)，而旧移动覆盖仍在 11 处失败。保护指数上的四形式见证尚未找到。 [#867 固定证明][867]

## 两个独立适用范围

- **#856 的额外 Pythagorean 条件。** 在 #851 移动 +2 图上另取 \(a/Y=m/n\in(0,2)\)，并要求 \(4-(m/n)^2\) 为有理平方。则必要条件 \(Y^2\le7422n^4\)，固定 \(Y\) 的受限覆盖为 genus three。\(Y=15,m/n=8/5\) 是非保护图上正控，\(Y=20001\) 是图外原整数范数控制。该分母界只约束这一覆盖子族。 [#856 固定证明][856]
- **#865 的显式深度一实例。** 指定 \(s=26669166643202,p=2\cdot5^\nu\) 和实际 CRT/Hensel 提升类，构造共同目标 \(n>H\) 及全部六读数，配对的另一个提升保留有限地址却令规范范数有分母 5。#831 已覆盖不限制高度的存在性。#865 给出显式地址与失败控制，并在该原图排除全部 \(|s|<2^{100}\) 的普通高度配置，任意深度及余因子均适用。 [#865 固定证明][865] · [#831 固定前驱][831]

## 复验与最优范围

- 在本目录执行 `python3 -B check.py --replay-light`，核对 35 个固定 Git blob、12 个脚本回执并重跑其小型控制。首次实跑的退出码、耗时及 SHA-256 见 [回执](receipts/light-runs.json)。控制覆盖有理常数、原商标记、CRT 命中与整壳逃逸、锁定阶全分解、正子带和高斯坐标恢复。本轮的 Pell 新脚本核对各自标明的继承门，完整 47 门复验沿用 wave-06 中 #848 的独立回执。脚本执行范围与 README 的解析证明范围在 [清单](manifest.json) 中区分。 [固定源和依赖](source-map.json)
- #851、#855 当前固定 README 已将 47 负门前驱改为 #848。源映射同时记录 wave-06 的旧头与本轮核对的新头。
- #367 的真实整数例外比例上极限仍为全窗 \(224885250841757/10^{18}\) 和任一固定 mod-216 切片 \(227577731963248/10^{18}\)。分母分别是 \(X<n\le2X\) 中的全部整数与该切片的整数。p19 独立复验仍在进行，本轮没有认证条目。 [#367 固定结果][367]

[787]: https://github.com/Samsen879/a303656/blob/4f48bc4494f9e136947b391d90ab378ceea53410/analysis/research-index/FOLLOWUP.md
[856]: https://github.com/Samsen879/a303656/blob/010194d3ffeb20a7b4430a16474dbda223efcf73/analysis/pell250_moving_pythagorean_height_bound/README.md
[857]: https://github.com/Samsen879/a303656/blob/c60d3db62485bfdba3bd4e3318e48c80e66699a6/analysis/marked_triple_fundamental_pell_power5/README.md
[858]: https://github.com/Samsen879/a303656/blob/cafbd408233728472639549d4a535f2df5195e2b/analysis/boolean_native_physical_height_projection/README.md
[859]: https://github.com/Samsen879/a303656/blob/3672b1cb8cd42e3cb8d54498b8d919a271af685e/analysis/boolean_native_uniform_moment_truncation/README.md
[860]: https://github.com/Samsen879/a303656/blob/7d9ec264b377e9c59832680a9bc0186219d170be/analysis/pell250_plus2_cyclotomic_raw_veto/README.md
[861]: https://github.com/Samsen879/a303656/blob/622e2543e0b458ac5e4f38237d9367f86f235b39/analysis/pell250_finite_cyclotomic_shell_escape/README.md
[862]: https://github.com/Samsen879/a303656/blob/818067b40ae7c2b49156de0cdf4346430b6eb700/analysis/marked_triple_residual_fundamental_coefficient_13/README.md
[863]: https://github.com/Samsen879/a303656/blob/cc3ad3023a3e430474d0d70dec9d25640fa124e6/analysis/marked_triple_congruence_preserving_pell_transfer/README.md
[864]: https://github.com/Samsen879/a303656/blob/169ec42b15574d8a1dc7cc656f269074cd90aa4b/analysis/pell250_locked_trace_orientation/README.md
[865]: https://github.com/Samsen879/a303656/blob/fb48f21bc7c41176a4779379b2948915cce89a89/analysis/marked_triple_depth_one_explicit_lift/README.md
[866]: https://github.com/Samsen879/a303656/blob/83609bd97a8afa21b5a1a7794db190fd93a53be9/analysis/boolean_moving_prime_shortline_kernel/README.md
[867]: https://github.com/Samsen879/a303656/blob/dfc40a53f99b1f3bc5c2375abb58dc06133371a7/analysis/pell250_raw_plus2_binary_form_vouchers/README.md
[213]: https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/README.md
[367]: https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md
[553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md
[831]: https://github.com/Samsen879/a303656/blob/bbcf13b18c15484feeefabdc94f13a0f45e3bd4b/analysis/marked-triple-native-pole-depth-rotation/README.md
[848]: https://github.com/Samsen879/a303656/blob/5cf1ba2901850f094cfef3e5430b0e801e44eabc/analysis/pell250_single_affine_cover_selection/README.md
[851]: https://github.com/Samsen879/a303656/blob/b5518494b39c485890a78b6eb71bb9b6fc744ec0/analysis/pell250_moving_cover_genus_one/README.md
[852]: https://github.com/Samsen879/a303656/blob/dbe1a07958b9f40e344bf9b66325c334da916aea/analysis/marked_triple_residual_square_cube_obstruction/README.md
[854]: https://github.com/Samsen879/a303656/blob/6ac125b0732c0fe17ab36686b1de8599833cda6d/analysis/boolean_fixed_inert_projection_series/README.md
[855]: https://github.com/Samsen879/a303656/blob/0a73e11ebcb6cac96455f000c42ab868b384b92a/analysis/pell250_moving_plus2_local_image_1319/README.md

## 发布端随后复验与链接

- [#868](https://github.com/Samsen879/a303656/pull/868) 将深度一原高度窗化为双向 CRT 唯一性；[#871](https://github.com/Samsen879/a303656/pull/871) 的实跑六读数表进一步强制 `|k|≥261992500`，并排除 `|s|≥sqrt(H/G)/10^8`，限于原深度一图，仍无普通高度见证。
- [#869](https://github.com/Samsen879/a303656/pull/869) 给出规定坐标 gcd 的四形式证书与奇核心平方根的双向转换；指定保护类迫使任意证书含已知公因数，余下奇核心根仍未知。
- [#870](https://github.com/Samsen879/a303656/pull/870) 证明低轴换序的实际两端点在多数高素数上可一并分离，精确实跑对照两条商地址。并未推出带真实布尔权的有符号抵消。

上面四项为发布端单独的精确复验，不计入此轮 12 项轻量控制。
