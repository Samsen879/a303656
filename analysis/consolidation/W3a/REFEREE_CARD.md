=== REFEREE CARD ===

Premises refereed (with their share of the final bound):

**冻结 W3a 的裁定是 ACCEPT WITH CORRECTIONS。** #327、#2056 的实际整数窗口 **limsup** 界成立。#2091 的两条**全窗有效界**在各自的 head、模数和起点上成立。两处文献常因子、一处指数等号及下列归一化措辞需要纠正。按 R1–R9 核过的替换，冻结的 ppm 分子和起点均无须改动。A303656 的逐整数猜想仍开放；本卡是 AI 审查，冻结解析链尚无人类审稿。[冻结规程 L15–27](https://github.com/Samsen879/a303656/blob/0edeb6280e93a646435948b27e6ac60c786fc49a/analysis/consolidation/_seed/prompts/W3_ppm_premises_referee.txt#L15-L27) · [冻结 K05 清单 L3–30](https://github.com/Samsen879/a303656/blob/ed00eaa716c576f4b834d33aba66968f378f70da/analysis/consolidation/K05/W3_packet.md#L3-L30)

令 \(\mathcal E\) 为无所求非负整数表示的整数集。\(e(X)\) 的分子是 \(\#(\mathcal E\cap(X,2X])\)，分母是 \(N_X=\lfloor2X\rfloor-\lfloor X\rfloor\)。固定 \(r\bmod216\) 时，分子再限制于该格，分母是
\[
N_r=\left\lfloor\frac{2X-r}{216}\right\rfloor-
    \left\lfloor\frac{X-r}{216}\right\rfloor .
\]
故 \(e(X)=\sum_r(N_r/N_X)e_r(X)\)。实际有限窗用此权重，渐近极限中格权趋于 \(1/216\)。每格的 \(M=3\,220\,063\) 是模型中的物理地址数。

| 冻结结论 | 审过的范围 | 上界，ppm |
|---|---|---:|
| #166 | 36 个固定相位逐一成立的局部 terminal-zero 概率，X5 网格上界 | \(\le 664.964\) |
| #238 | 实际全窗 limsup；任一固定格 limsup 的统一上界 | \(\le 227.803047565269\)；\(\le 230.534015944024\) |
| #327 | 实际全窗 limsup；任一固定格 limsup 的统一上界 | \(\le 226.436847965759\)；\(\le 229.147939726336\) |
| #2056，all-43 | 实际全窗 limsup；每个固定偶格、每个固定奇格的 limsup | \(<224.201827084073\)；\(<225.001625411569\)；\(<226.886806759915\) |
| #2091，joint 43/127 | **每个实数** \(X\ge 2^{2^{117}}\) 的实际全窗 \(e(X)\) | **\(<224.202311948323\)** |
| #2091，all-43 | **每个实数** \(X\ge 2^{2^{118}}\) 的实际全窗 \(e(X)\) | **\(<224.202356135645\)** |

#2056 的最坏偶格是 \(118\)，最坏奇格是 \(71,179\)。#327 和 #2056 均未给其渐近分数的有限 onset。#2091 的 \(117,118\) 只给全窗。冻结旧证 #2057 给出的逐格有效对照是：每一固定偶格从 \(2^{2^{196}}\) 起严格低于 \(225.001963952546\) ppm，每一固定奇格从 \(2^{2^{192}}\) 起严格低于 \(226.887155599480\) ppm。它们各有自己的正阈值和误差支付。[#327 L15–24](https://github.com/Samsen879/a303656/blob/1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b/analysis/r12_fully_fresh_second_moment/README.md#L15-L24) · [#2056 逐格结算](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/all43-proof.md#L151-L164) · [#2057 旧有效门](https://github.com/Samsen879/a303656/blob/44316a4502ed45df8908caa74749ac0c0664dcf1/analysis/analysis/pro_effective_window_174/FINITE_WINDOW_THEOREM.md#L271-L297) · [#2091 原命题](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/README.md#L3)

**份额口径。** 每个加法项用其带符号的精确概率贡献除以**本行发表上界**。表内给出使该前提净份额绝对值最大的冻结主行，并保留符号。“门”表示该前提控制相应结论、没有独立加法份额。只有同一发表行的不同加法项连同舍入余量才能相加。具体地，#2056 全窗的大阶正积分、小阶、负下端点、有限部分依次贡献 \(+130.102933694461,+108.308121445187,-21.961424081074,+9.071934084877\) ppm。Mertens 已覆盖前三项。#327 先单列截距 \(g(0)=E\)，再分摊余量。#2056 的五个扣量相关前提指向同一笔退款。#166 的 \(97.918385879233\%\) 以局部的 \(664.964\) ppm 为分母。下表的 `117` 指 #2091 的 117 行。[K05 分摊定义](https://github.com/Samsen879/a303656/blob/ed00eaa716c576f4b834d33aba66968f378f70da/analysis/consolidation/K05/W3_packet.md#L19-L30)

Verdict per premise (one line each):

| 冻结前提 | 净份额或适用门 | 裁定及成立条件 |
|---|---|---|
| `shared_model` | 全链门 | **ACCEPT**。各行共用两根 Haar 指数，素数 target 坐标独立。#166 的 inert、split 行分别读模 \(p,p^2\)。 |
| `actual_l2` | #238 至 #2056 渐近门 | **ACCEPT WITH CORRECTIONS**。#197 的实际二阶矩与 #208 的完整 Fourier 能量对应同一个 \(L\)。接受已刊 Chamizo Thm 1.1，热权勘误及其下一级出处保留如下。 |
| `split_zero_transfer` | 同一渐近门 | **ACCEPT**。每次删有限个 split 坐标，有限正乘积给补坐标可测性。给定 nonsplit 坐标后才用条件独立。闭集 \(\{0\}\) 的 Portmanteau 给单向 limsup。 |
| `linear_166` | #166 局部门 | **ACCEPT**。条件方差上界为 \(S_Y C_Y\)。从 35803 的有限逆矩经 conditional Jensen 回到 \(Y=35801\)，保留 \(10769/9040\)。 |
| `phase_gate` | #238 及后继门 | **ACCEPT**。固定低格和共同五行 target 后，在合格相位中选唯一赢家，保留原平局规则。 |
| `inverse_238` | #238、#327 门 | **ACCEPT**。普通行及 four pencils 对每个旧后验成立，先选种子相位，再用其条件逆矩 \(K\)。 |
| `cantelli_238` | #238 门 | **ACCEPT**。先按历史用 Cantelli，再用 \(x/(1+x)\) 的凹性得 \(q_r\)，最后平均各格。 |
| `fresh_tail` | #327 及后继门 | **ACCEPT**。两轴新阶分别与本轴完整旧阶 LCM 互素时，对**每个固定旧纤维**有 \(w_t=S\nu(t)\)。\(S=0\) 为吸收态。 |
| `secant_327` | #327 门 | **ACCEPT**。用 \(C_0=273/10^6\) 还原旧 odds。递增凸函数 \(g\) 在原最坏格上界与零之间取弦，用弦控制格均值，截距 \(E\) 计一次。 |
| `terminal_envelope` | #1529 及后继门 | **ACCEPT**。同一种子的 \(m,a,\beta/(Am)\) 进入两点包络，\(S_Y/m\le7/4\)。先评分再作物理地址平均。 |
| `k7_379` | 同一包络门 | **ACCEPT**。271、379 的已付因子各移出一次；2971 的共享位反控要求它留在续段。 |
| `capacity` | 同一包络门 | **ACCEPT**。单行、成对碰撞均在完整共同指数盒上取值，保留行间依赖。 |
| `window_validity` | #2091 两窗门 | **ACCEPT WITH CORRECTIONS**。两个实前缀、双侧 \(D_{32}\) 余项、同一 \(Q\) 的 shaped-lattice bound 和真实分母缺一不可。旧切片的 Haar 范数须带格指标。 |
| `window_soft` | #2091 两窗门 | **ACCEPT**。同一种子的 Hermite gap 在 \(z\le(23/4)\beta\) 吸收正阈值费用。七行 \(R\) 的支撑下界仅用于 \(R\)。 |
| `166_inert_tail` | #166 局部 \(+97.918385879233\%\) | **ACCEPT**。在 \(P=2^j10^7\) 取整数 \(\lfloor\sqrt{7P/22}\rfloor\)，用 \((\log p)/p\) 递减，再对全部 \(j\ge0\) 求和，得到锐化版 \(205/(24\cdot3162)\)。 |
| `238_mertens` | #327 全窗 \(+96.543469149285\%\) | **ACCEPT**。\(p>T=10^7\) 按 \(p\) 前乘积计，保留 \(r_T\xi_Y/3\) 和 \((T/(T-1))^2\)。同一系数覆盖大小阶。 |
| `238_small_order` | #327 全窗 \(+48.308891681736\%\) | **ACCEPT**。奇阶权为 \(\min(1,3833^2/d^2)\)。Möbius 积分从 3833 起，满足原界 \(x\ge1000\)。 |
| `238_large_order` | #327 全窗 \(+48.234577467549\%\) | **ACCEPT**。Brun–Titchmarsh 保留 \(p\equiv3\bmod4\)。净额含负下端点，\(\pi(10^7;4,3)=332398\) 包含 3。 |
| `326_fiber` | #327 全窗 \(-0.438860089209\%\) | **ACCEPT**。从 #238 的已上取整系数扣便宜替换差，再扣去重后 66 行的追加差。 |
| `166_split_tail` | #166 局部 \(+0.003987274885\%\) | **ACCEPT**。\(p>10^7\) 的 split-square 尾付 \(11/(10H)\)，共用同一外乘数。 |
| `1592_cube` | #1592 全窗 \(+0.001366586954\%\) | **ACCEPT**，限继承冻结 cube-root 解析预算后的结算。其 \(s=1280\) 门独立；R9 核了数值接口与终值。 |
| `2060_joint` | 117，\(-0.000238186982\%\) | **ACCEPT**。同一 \(u\bmod63,v\bmod7\) 上保留 \(43,127\) 命中交集，按 bucket 大小加权。每态取两个可扣下界的较大者一次。 |
| `2091_near_packing` | 117，\(+0.000227236743\%\) | **ACCEPT**。选中 marks 已进入本行 \(Q\)。遗漏近段按完整 mixed cofactor 从 \(T\) 积分，付 \(517/Z^{2/3}\)。 |
| `2091_far_packing` | 117，\(+0.000137516353\%\) | **ACCEPT**。在 \(Y=512Z\) 验 \(Y\ge3^{76},\log Y\ge82\)，才用 \(113/(20Y^{4/7})\)。 |
| `2056_convex` | #2056 全窗 \(-0.000089301282\%\) | **ACCEPT WITH CORRECTIONS**。截断 slack 在 \(x=b\) 为 \(C^1\)，严格正的二阶导公式用于 \(x>b\)。conditional Jensen 的扣量成立。 |
| `2056_channel` | 同一笔 \(-0.000089301282\%\) | **ACCEPT**。保留共同 \(u\)，由 \(\gcd(5,7)=1\) 提升 \(v\)。43 个等权 target 满足 \(\sum_tH_t=7k\)。 |
| `2056_slope` | 同一笔 \(-0.000089301282\%\) | **ACCEPT**。在同一可行域用 \(k\ge1095\) 的导数下界，乘 \(K_7\) 后把扣量向下取整。 |
| `2091_prefix_period` | 117，\(+0.000000391858\%\) | **ACCEPT**。前缀与对角分别付费，整周期误差 \(\Phi\) 进入平方项及 signed 项的平方根，后者支付绝对上界。 |
| `2091_deep` | 117，\(+0.000000002868\%\) | **ACCEPT**。旧素数遗漏高幂付 \(5/W\)，新增 \(p>Z\) 仅入模一次，其高幂另付 \(5/(4Z)\)。 |
| `2091_split_euler` | 117，正且 \(<10^{-12}\%\) | **ACCEPT WITH CORRECTIONS**。Rosser–Schoenfeld 取倒数时须用正确修正因子。冻结余量仍给 \(C_{\rm sp}\le23/2\)。 |
| `2091_overflow` | 117，正且 \(<10^{-12}\%\) | **ACCEPT**。2、3 的 overflow 单列 \(3936/(25Z)\)，同除 \(\pi^2\)，不再乘 24。 |
| `238_hist` | #327 全窗 \(+4.046373210083\%\) | **ACCEPT**。114 组资格对应 216 格；在每个共同地址先最大化存活数，再平均倒数。 |
| `166_panel` | #166 局部 \(+2.077604703176\%\) | **ACCEPT**。3,802 行逆矩证书与 660,776 行有限尾扫描各付其项。35803 是逆矩末行，也是有限尾首行。 |
| `327_ledger` | #327 全窗 \(-0.150982270160\%\) | **ACCEPT**。38,137 个 fully fresh 行只删原线性账 \(D\)，另计乘性增量和 \(E\)；\(p>10^7\) 的原尾保留。 |
| `2056_certificate` | 同一笔 \(-0.000089301282\%\) | **ACCEPT WITH CORRECTIONS**。数学门由同规格全枚举核过。历史独立程序及其 68 项哈希的身份仍未核实。 |
| `2056_count` | 同一笔 \(-0.000089301282\%\) | **ACCEPT**。按**赢家相位 \(c+d\)** 的奇偶分别扣 149656799、253371525 ticks，每地址一次；最后以 \(\lfloor\cdot\rfloor+1\) 保留严格号。 |
| `1529_projection` | 两种物理 head 的门 | **ACCEPT**。恢复右类重数 \(11\cdot71\)，各格恰有 \(M\) 个地址，沿用实际赢家。 |
| `1529_scores` | 同一评分门 | **ACCEPT**。原 binary64 向外包络后上取至 \(10^{-15}\)。R6/R9 的整数比较覆盖 1,337,344 个签名；原自带 exact controls 为 108 个。 |
| `1592_frozen` | 同一基线表门 | **ACCEPT**。216 行评分表逐字节相同，后继只继承该表。 |
| `2091_assembly` | #2091 两窗门 | **ACCEPT**。每支各用自己的 head、\(Q\) 和误差，两项精确费用合并上取整一次，再加两个 normalization ticks。 |

Most dangerous step:

**#1548 的双侧显式移位界经 \(D_{32}\) 替换，能否接入 #2057 同一参考模数 \(Q\) 上的实际平方误差。** 所需量词是每一实数 \(Y_0\ge1\)、每一 \(0\le x\le Y_0\)、每一整数 \(1\le h\le Y_0\)。内矩形取不同数值的标签 \(s_1<s_2\)，在同一 \(Y_0=2X\) 上分别代入 \(x=2X-s_2,X-s_2\) 和 \(h=s_2-s_1\)，两端都付绝对误差。相等数值的有序标签对另付对角，\(r_2(0)=1\)。归一化后移位项是 \(10^{30}D_{32}X^{-1/32}\)。实际指数分布与 eventual cycles 必须在**本行同一个整模 \(Q\)** 上比较，使三个主项合为 \(\|J-H\|^2\)；端点另付 \(1000(Q/\sqrt X+Q^2/X)\)。若拿掉这一跳，两条 #2091 onset 都失去当前证明。[#1548 L38–56](https://github.com/Samsen879/a303656/blob/635fd6d6e473fec8aa9da730e89c61599eefafb4/analysis/actual-gaussian-shift-effective-raw-moment/README.md#L38-L56) · [#2057 式 (7)](https://github.com/Samsen879/a303656/blob/44316a4502ed45df8908caa74749ac0c0664dcf1/analysis/analysis/pro_effective_window_174/FINITE_WINDOW_THEOREM.md#L195-L216)

渐近支有单独的同模要求。#208 以对 \(q\le(\log X)^{1/8}\) 一致的类均值估计，配合完整同余能量恰等于 \(L/\pi^2\)，才可取指定的 \(Q(X)=\operatorname{lcm}(1,\ldots,\max(1,\lfloor\sqrt{\log\log X}\rfloor))\)。#212 在同一 \(Q(X)\) 上用实际余类总变差与 Haar \(L^2\) 极限得到弱收敛。固定格时最终 \(216\mid Q(X)\)，格内均方误差至多放大 \(216+o(1)\) 倍。**REJECT** 从“每个固定 \(q\)”直接换成任意增长模数，或从闭零集的单向不等式推出反向、等号或有限 onset。#327、#2056 的渐近桥不使用 \(D_{32}\)。[#208 L11–30](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md#L11-L30) · [#212 L31–41](https://github.com/Samsen879/a303656/blob/6a01fb2ce2c46d39b12b2eb279e257fb0a5cea60/analysis/r10_actual_sun_exception_density/README.md#L31-L41)

Corrected statements and effect on the published bounds (if any):

- **两处文献常因子。** Chamizo 1999，Prop. 2.3，小球单位质量的分母应为 \(4\pi\sinh^2(\Delta/2)\)。印刷的 \(2\pi\) 使常函数质量等于 2。#1548 自取的核在面积元 \(4\pi\,dv\) 下积分为 1。Chamizo 2022，Lemma 3.1 证明首段，在 \(T\le |t_j|<2T\) 上逐项能推出的是 \(e^{-4}\mathcal S\le\) 平滑的非负全谱和，印刷为 \(e^4\mathcal S\)。后续式 (3.3) 的隐含常数吸收此修正，#197 的渐近幂次有效。#1548 自证显式低谱质量。两处修正均不改变表列数值。[1999 原文 pp. 241–242](https://www.jstage.jst.go.jp/article/jmath1948/51/1/51_1_237/_pdf/-char/ja#page=5) · [2022 原文，Lemma 3.1](https://link.springer.com/article/10.1007/s00009-021-01959-3)
- **指数等号。** \(D_{32}=2^{20\cdot2^{32}}\)，保留 \(\delta=Y_0^{-1/16}\)。平滑误差的指数 \(1+1/32-1/16=\mathbf{31/32}\)，在允许值处**取等**；非恒定谱项的指数为 \(53/64<31/32\)。原证明只需上界 \(\le31/32\)，严格余量来自显式乘数及终端网格。#1548 的 625 方盒界按矩阵四个整数条目计；和差除二后的坐标可为半整数。**REJECT** 从 Chamizo 的 \(\ll_\epsilon\) 读出 \(10^{30}D_{32}\)，或保留 \(D_{256}\) 声称通过两处 onset 的指数检查。[#1548 L38–56](https://github.com/Samsen879/a303656/blob/635fd6d6e473fec8aa9da730e89c61599eefafb4/analysis/actual-gaussian-shift-effective-raw-moment/README.md#L38-L56) · [#2057 L203–212](https://github.com/Samsen879/a303656/blob/44316a4502ed45df8908caa74749ac0c0664dcf1/analysis/analysis/pro_effective_window_174/FINITE_WINDOW_THEOREM.md#L203-L212)
- **Mertens 与 fresh 的扣账。** Rosser–Schoenfeld Thm 7 (3.25)，\(x\ge285\)，取倒数给 \(1/(1-v)\)，其中 \(v=1/(2\log^2x)\)。直接给 \(1+v\) 的是 Thm 8 (3.29)，\(x\ge286\)。#2091 所需的较松 \(9/5\) 仍成立。#166 的 dyadic 素数数目用 Cor. 3 (3.9)，\(x>1\)；其 \(\log(10^7)>16\) 有独立有理比较。#238 共用尾系数先上取为 \(272962975397210/10^{18}\)，此数用于扣账，生成 \(q_r\) 的分母参数仍是 \(273/10^6\)。#327 的 \(D,E\) 分别是 \(759407019371064967/10^{24}\)、\(291803558458345998/10^{24}\)。**REJECT** 把 fully fresh 的乘性替换扩张到一般共享阶行：在 \(p=45127\)，实际种子后验碰撞能量比先验大 \(517/1678357584\)。[Rosser–Schoenfeld 原刊](https://doi.org/10.1215/ijm/1255631807) · [#327 原账及反控 L15–28](https://github.com/Samsen879/a303656/blob/1fb41d9aaa02ae0846f49dac903a61c83c8bdd8b/analysis/r12_fully_fresh_second_moment/README.md#L15-L28)
- **正阈值与严格舍入。** 两条 #2091 支线各用系数 24。\(t=80/2^{24}\)、\(C_{\rm sp}\le23/2\) 给出所需的 \(25875/16777216<(23/4)\beta\)；这里必须用 #2077 的 Hermite gap，旧 \(\beta/4\) 门不足。旧文中除以 216 的平方范数应读作**带格指标的全 Haar 范数**。#2091 两条全窗式均无此除数。下表单位为概率 \(10^{-18}\) 的 tick；“分别上取”仅供核对。两支源 head 的全窗分子分别为 \(155939673538953189365634\)、\(155939905711976783304908\)，同除 \(695533608\cdot10^{18}\)。[#2077 阈值 L46–56](https://github.com/Samsen879/a303656/blob/5f185f872d60bcf0a21708edd9cb3858251b1278/analysis/quadratic-hermite-gap-effective-window-135/README.md#L46-L56) · [#2091 终端 verifier L111–119](https://github.com/Samsen879/a303656/blob/997ba505b28b4379bc48152b0cb01557d4a26d4d/analysis/selected-marked-primes-reference-effective-window-117/verify.py#L111-L119)

| \(s\) | 本支严格 head | 平方、signed 分别上取 | 两项合并上取 | 再加两个归一化 ticks 后的分子 | 合并舍入余量，tick |
|---:|---:|---:|---:|---:|---:|
| 117 | 224201493278458 | 817791309，878555 | 818669863 | **224202311948323** | \(0.000778413,0.000778414)\) |
| 118 | 224201827084073 | 528430338，621233 | 529051570 | **224202356135645** | \([0.690948928,0.690948929)\) |

Citations not verified:

- **UNJUSTIFIED，限下一级文献追溯。** 未取得 Chamizo 2022 所引 **2020-05-25 LMFDB 快照**，无法逐项复现当日对 \(|t_j|>5\) 的检查。未取得 **Müller 1992，Thm 6.2** 的同版正文，连续谱 \(L^2\) 引用的原始量词仍待核。已读 Chamizo 正式 Thm 1.1，#197 可按已发表定理使用。Kim–Sarnak 的 \(975/4096<1/4\) 本身推不出该数据库截点。#1548 另计完整低谱及连续谱。更早 McKean 版本未逐式核，实际所用二维热核已有 Grigor’yan–Noguchi Thm 1.1 **(1.7)** 的正文与证明。Cantelli 历史扫描的不等号有 OCR 歧义，闭端点另有现代原文支持。[R8 外部出处记录 · [Müller 期刊记录](https://link.springer.com/article/10.1007/BF01303063) · [二维热核原文](https://www.math.uni-bielefeld.de/~grigor/nog.pdf#page=2)
- **UNJUSTIFIED，限历史回执身份。** 未逐件确认 #2056 所称的独立 support/variance 枚举程序及 68 个 staged hashes、#2057 的若干历史分项程序，以及 #1548 所称另一套 896 次偶移位递推程序。数学接口依 R6–R9 的同规格对照接受。#1592 的 cube-root 解析预算保留继承属性，历史 #2077 的 \(s=135\) 行所用系数 16 也未独立裁定。这些缺项不构成对两条 #2091 系数 24 结论的反例。[#2056 历史报告 L17–35](https://github.com/Samsen879/a303656/blob/adbde2cf4290dd8c2b7bee74fcd436da6edc9ccc/analysis/analysis/pro_all43_strict_asymptotic/independent-audit.md#L17-L35) · R7 审查记录

What still needs a second referee:

1. **第一优先**是独立沿 #1548 两个基点的谱测度、上下平滑、偶移位递推和两个实前缀，复核 \(D_{32}\) 到 #2057 式 (7) 的整条同 \(Q\) 接口。它同时承担 \(s=117,118\) 的有限承诺。渐近支则应独立确认 #197 的 \(L\) 与 #208 的同余能量恒等，再读 #212 的条件零事件和固定格分母。
2. **第二优先**是从 #1529 每一实际赢家的 \((m,\ell,V)\)，逐态追到 #2060 的 joint bucket 逆矩扣量，再追到 Hermite 门所用的**同一个 \(a\)**。仅 joint 接口出错时首先受影响的是 117 行；共同的 \(S_r\) 或 \(K_7\) 出错时两条 head 都须复核。#327 的独立较弱界不读取这些后继评分。[#2060 bucket 计算](https://github.com/Samsen879/a303656/blob/33075aeebf44e6392d59cb35d9ada86ae17f3936/analysis/shared-43-127-actual-window-224201493278458/verify.py#L119-L146)

**R9 两份交付物的 SHA-256 记录。** A303656_W3a_R9_audit.zip，2,601,730 字节，既有记录为 `419edbea2a6320e9b8039cb39e84a100d1e14fb525e25839a24d612cc726d33a`。A303656_W3a_R9.md 最终交付为 71,927 字节，未找到与该最终版本相符的既有 SHA-256 记录。封装回执中的 Markdown 摘要对应追加末次复验说明前的 71,398 字节版本，故最终稿摘要留缺。

| 计时项目 | 实际记录 |
|---|---|
| **R10 可观察墙钟** | 2026-12-05 **17:07:00–17:10:39 UTC**，从首次取时至最后一次直接取时为 **3 分 39 秒**。本轮只收束既有审查，未达到 90 分钟目标。 |
| **R10 证书实际用时** | 实际顺序运行原 #2091 目录的 `python3 -I -B verify.py` 和 R9 包根目录的 `python3 -I -B replay.py` 两个入口，实测分别为 **0.093608256 秒**与 **0.160969742 秒**，均退出 0；实际执行次序为 R9 入口在先。前者重现两个有限终值，后者核对 20 个发表上界、31 个加法键、114 个资格集、216 格及两支物理分子。两项实测合计 **0.254577998 秒**。这些回放验证有限输入与有理结算；无限尾、谱估计和 Haar 到真实整数的转移仍依赖上述解析论证。 |
| **R9 既有时间** | 15:08:50–16:38:48 UTC 至交付包末次复验成功，共 **89 分 58 秒**；至 16:39:16 保存核对，共 **90 分 26 秒**。R9 的最短独立终值回放 **0.151729112 秒**，原 #2091 入口 **0.113128187 秒**，17 个原入口的顺序运行组 **364.411032844 秒**。 |
| **净数学审查时长** | 没有独立计时器可把阅读、判断、程序运行和书写分离。R9 与 R10 的净时长均不可核验，不能据墙钟认定 90 分钟净审查。 |

=== END CARD ===
