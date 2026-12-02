# #787 定理索引附录 · 第十二轮

锚定 #787 草稿头 `b851a0d438b5f301a3936d5f7771b3be7c4ce655`，固定 FOLLOWUP blob `8190de0c0cf863c0e2fc40082e29ff06dcde50e8`。#903–#912 按 PR 编号核对了题名、固定头、路径和文件 blob，查验时均为开放且未合并的草稿。 [固定基线][787]

## #911 · 十一张同祖先图在模 11^16 的完整计数

固定 index 14、\(j=9\)、twist 1、\(x_0=1\)、标签 \((1740,1722,1688,1362)\)、\(\alpha=(1,47,9,0)\)、首键 \((8,10,3,0,5)\)、中心 \((41,32,3,0,5)\)。在 #893 给出的 211 张非空 p13 图中，本结果覆盖同一祖先下的 **11 张**，由 \(s\in\mathbb F_{11}\) 标记，原点首两项为 \((9s^2+4s+2,s)\)。另外 200 张的 p16 覆盖仍未完成。#880 对 \(s=0\) 图在 p20 的否决与本层存活一致。 [#911][911] · [#893][893] · [#880][880]

逐图 121 个低层块中，21 个块活到下一层。每个非交点块有 \(11^{39}\) 个原坐标根，交点块有 \(11^{40}\) 个。每图 \(31\cdot11^{39}\) 个，十一图共 **14030369226134545059825700370818045344410431** 个。例外 \(s=4\) 必须换标签，旧标签 \((0,0)\) 的两块实际原第 28 行进位分别为 0、6。共享剪切提供斜率复用，块常数仍须逐块读取。

发布端独立完整密集回放退出 0，覆盖 \(11\times121=1331\) 个低层块和 231 个活块。稠密账本摘要为 `d14dfd2a569ff2ee047c237dac1a371cdc7cf1c8c0d3a861cd49655485ca1083`，冻结 stdout SHA-256 为 `7c80e57f898e1e3199f2cd61f475bf31f63821622d418aa1084bb4a04977416c`。稀疏账本使用另一种序列化，摘要见 [清单](manifest.json)。本轮从 11 条冻结图记录重建稠密账本摘要，独立重算各交点、活块数和总根数，并执行原坐标卷积脚本。两个正控的 33 行通过 \(11^{16}\)；负控通过 \(11^{15}\)，下一位为 `{14:5,15:10,28:2}`，32 个原坐标顶位方向均保持第 28 行的拒绝位。全量密集执行沿用发布端证据。\(11^{17}\) 仍未计作发稿或全量复验。 [#911 固定终端回执][911-log] · [#833][833] · [#823][823] · [#771][771]

## 新结果与独立复验

| PR | 可用结论与依赖 | 本轮证据及最优状态 |
|---|---|---|
| [#903][903] | 沿 [#878][878]、[#898][898]、[#901][901] 的字面 Pell 余因子。九个实际高斯见证的单位／共轭比较以及七对常数标量等归一比较均在 \(W_0\) 上只给单位。任意有理旋转的射影碰撞可编码已指定的饱和块。 | 用 SymPy 独立跑过 81 个轨道乘积、14 个等归一比较和移除块对照。1319 的全移除块为 \(1319^2\)。\(W_0\) 的饱和否决及两平方性仍未定。 |
| [#904][904] | 以 [#900][900]、[#902][902] 的临界盘和深度二为输入，把斜率与商保持在同一非 5 单元。子类 \(s=s_0+5^a t\) 的仿射精度是 \(\min(\nu-4,2a+b)\)，同单元 CRT 后以 floor sum 精确计盒。盒命中后须查实区间中全部全精度代表。 | 较小真实 \(3,5\) 夹具每符号区间各查 19 个候选。负斜率得到 \((s,k,n)=(-32,-142500,302288487620)\)，另一侧为空，与穷举一致。原生盘精度尚不足直接剪细盒，推进到够细子盒的覆盖成本仍未解。 |
| [#905][905] | 沿 [#553][553]、[#894][894]、[#899][899]。实际硬带以 \(D=md/g\) 分组，保留 \(b(m)b(a)\)、真实 \(B(e)B(e+cj)\)、\(g=1\) 和原窗口。平方后可去对角、同素数和短间隔项，留下四个不同素数的长间隔项，且 \(108\mid j\)。所需 \(o((\log X)^{-11/2})\) 平均仍待证明。 | 两组正反号原坐标地址通过，均在原硬带。保留同一实际权的恒等式不推出这两组权值相等或相消。先完备再逐频取绝对值的预算在指定分组带内比零频体积至少大 \(X^{11/300}\) 的量级；真实 Type II 符号与全局界未变。 |
| [#906][906] | 对原 rank 7 三个三平方见证构造全有理 2-扭点曲线。四个半点的平移比较不能分出所需块。五阶检验在小对照可命中。 | 原字面 \(C\) 与三个见证核对通过；小对照在同一 31 残值分别得到赋值一、二。原 \(C\) 的五阶 gcd 均为 1，状态 **UNKNOWN**。 |
| [#907][907] | 沿 #904 和 [#900][900]、[#902][902]。在真实 \(r=104,s>0,k>0\) 六标记单元，对每个 prefix 取单个横纵实盒，即使用紧 hull，二次 jet 的所有 prefix 到 \(\lfloor\nu/5\rfloor\) 仍活；仿射 jet 的非中央子类到 \(\lfloor13\nu/50\rfloor\) 仍活。 | 实际单元、实端点括号、jet 精度和 #904 小见证通过。两斜率带拉宽同盒，保持斜率依赖的商窗或拆实带可绕开这一特定证法障碍。原生整数存活仍未证。 |
| [#908][908] | 延续 #905 的相同原地址和真实 \(B(e)B(e+cj)\)。在共同矩形、可分权及非负 \(D\) 包络下，先作有符号真实标签和再逐频取绝对值，低频 Gram 仍使预算相对零频至少大 \(X^{11/300}/(\log X)^4\) 的量级。四素数版本另需所述低积端点条件。 | 复验同两条有限地址和小模 CRT Gram 对角。该下界的顺序与权条件不覆盖任意带符号 Möbius \(D\) 权或耦合标签支撑，完整有符号 Type II 仍未结清。 |
| [#909][909] | 接 #906 的原 rank 7。CM 二项式命中惯性素数，两尺度尾修正对给定素数及其全幂读取精确奇偶。 | 小控和字面余因子身份通过，巨大原系数未求值。原 \(C\) 仍 **UNKNOWN**。 |
| [#910][910] | 接 #909。一个精确未饱和 gcd \(G=\gcd(n,\binom{2k}{k})\)、\(k=3(n-1)/4\)，给 \(R=n/\gcd(n,G^2)\)。\(R>1\) 足以否决两平方；\(R=1\) 仍容许奇惯性赋值。 | 400 个受限小控和匹配假阴性通过。原 rank 7 的巨大 gcd 未计算，状态 **UNKNOWN**。 |
| [#912][912] | 沿 #904 仿射筛和 #907 hull 障碍。在两原生盘的 \(|V|\ge10g\) 部分，斜率相依商带在原盘精度与同一标记单元相交，每斜率至多一个纵候选，由两条 floor sum 计数。命中还需全精度提升、实商和范数检查。 | 另一真实 \(3,5\) 夹具分别查 65、78 个叶子，与穷举一致，唯一小控为 \((18,-17,2596834)\)。这是指定扇区的覆盖成本与逐斜率重数界；原生 floor-sum 命中量、\(|V|<10g\) 部分和普通高度存在性均未决。 |

## 保留的原证据与便携入口

- **#367** 的最优上极限仍是全窗 \(224885250841757/10^{18}\) 和各固定模 216 切片 \(227577731963248/10^{18}\)。分母分别是原窗及相应切片的整数数。 [固定 #367][367]
- **#356** 的有限共同 CRT 父类保持 \(348499/348511\) 物理行、原联合 5/29 和有限翼；原 4788 对回放沿用第一、二轮。**#693** 保持固定 index 76 的 \(19487171\) 个父点、模 \(11^{11}\) 首次完全灭绝的合并验证；独立回放消费固定 #345 账本，独立全生成仍未完成。**#765–#774** 每条原结论与原证书范围保留在首轮索引，本轮作为并列补录。 [首轮固定索引][787-initial] · [第二轮][787-w2] · [第三轮][787-w3]

在本目录运行 `python3 -B check.py` 校验 41 个固定 Git blob、回执、十一图账本摘要和三个原坐标摘要。运行 `python3 -B check.py --replay-light` 再执行十个轻量检查；#903 需要 SymPy，本轮为 1.14.0，约 39 秒。可用 `--stack "$FIXED_771_STACK"` 另核对冻结算术栈。退出码、耗时和输出摘要见 [运行回执](receipts/light-runs.json)，证据边见 [源映射](source-map.json)，最优和未决范围见 [清单](manifest.json)。

[367]: https://github.com/Samsen879/a303656/blob/71d8af2349acfc9cd77a1e15d98aafa6a711441b/analysis/.r12_weighted_integration/README.md
[553]: https://github.com/Samsen879/a303656/blob/d0fe6d7d58254808cf6b1e792a6a8f70dfb93614/analysis/native-boolean-pair-sieve-pi-gap/README.md
[771]: https://github.com/Samsen879/a303656/blob/b5297aa0d37c536c679196bbed794c2ffc8abc77/analysis/r12-native-index12-thin-fourteenth-lifts/README.md
[878]: https://github.com/Samsen879/a303656/blob/7b3b8f0af4850465b6cb435eadffae7f569bbd39/analysis/pell250_plus2_coprime_donor_blocks/README.md
[880]: https://github.com/Samsen879/a303656/blob/3cd98bb4cc34bd398eca08dc7a2bb2c45fae8fca/analysis/index14_j9_p20_fixed_chart_extinction/README.md
[893]: https://github.com/Samsen879/a303656/blob/27a293fbf6c93156a04ee8bd463256dd2e6d6041/analysis/index14_j9_first_key_census_and_new_chart/README.md
[894]: https://github.com/Samsen879/a303656/blob/8a8888ec71cd0f214ae0f5cfb2344b912f42c66d/analysis/boolean_native_signed_prime_pair_type_i/README.md
[898]: https://github.com/Samsen879/a303656/blob/da9d296b546585e3e4d2d7d13be847903835628c/analysis/pell250_literal_joint_order_and_saturated_veto/README.md
[899]: https://github.com/Samsen879/a303656/blob/138352bb4b9e6657b31b5c4b3bd166256d0873ec/analysis/boolean_native_type_ii_primitive_barrier/README.md
[900]: https://github.com/Samsen879/a303656/blob/995ffbc161ff824e91e8e18701eeea05d5a52119/analysis/marked_triple_quadratic_critical_disk_thinning/README.md
[901]: https://github.com/Samsen879/a303656/blob/474b812063d02031cdd8c739d0b51f5aa06903fa/analysis/pell250_uniform_quartic_root_comparison_barrier/README.md
[902]: https://github.com/Samsen879/a303656/blob/46a970c949327c1e1900a1e2fa76de0a86630e37/analysis/native-critical-disk-depth-two/README.md
[903]: https://github.com/Samsen879/a303656/blob/c26935a4e08e1b4277bad361adec26fea5420cb6/analysis/pell-literal-gaussian-comparison-rotations/README.md
[904]: https://github.com/Samsen879/a303656/blob/b104f90079583f5938be54cfdcc466180ce4da17/analysis/native-critical-affine-floor-filter/README.md
[905]: https://github.com/Samsen879/a303656/blob/8cacc0a12caa83314eb35ae5bfcd79ba35edf794/analysis/native-typeii-long-gap-completion/README.md
[906]: https://github.com/Samsen879/a303656/blob/a726ad665964d1213534760e7a7522348d7bc96a/analysis/rank7-marked-elliptic-halves/README.md
[907]: https://github.com/Samsen879/a303656/blob/95ec7565071fc5f943635bac28df426e8a580498/analysis/native-critical-prefix-hull-barrier/README.md
[908]: https://github.com/Samsen879/a303656/blob/dd2573a33a30138724ac09d7a2464956559a0cd4/analysis/native-label-gram-completion-obstruction/README.md
[909]: https://github.com/Samsen879/a303656/blob/21035ffc0cdfdf8ac6bc3f8a86c17a7b8e89ef3b/analysis/rank7-cm-binomial-tail/README.md
[910]: https://github.com/Samsen879/a303656/blob/a2d452f12f959b5911b5c52aa5fa4b0de6119160/analysis/rank7-prime-blind-unsaturated-cm-gcd/README.md
[911]: https://github.com/Samsen879/a303656/blob/549e015bfe61841ce75a34c28cef4d4053707cd0/analysis/index14-j9-eleven-chart-p16/README.md
[912]: https://github.com/Samsen879/a303656/blob/d9f0771e2860a6e33eee47b928a7a8706519fb07/analysis/native-critical-quotient-ribbon/README.md
[823]: https://github.com/Samsen879/a303656/blob/7896126c753d181471896daba44da1cdc436b488/analysis/index14-j9-p15-two-surviving-lines/replay9_p15.py
[833]: https://github.com/Samsen879/a303656/blob/31c36260cb30fd91de4d8035531cba12510c4f3d/analysis/index14-j9-p16-two-line-slope/replay9_p16.py
[787]: https://github.com/Samsen879/a303656/blob/b851a0d438b5f301a3936d5f7771b3be7c4ce655/analysis/research-index/FOLLOWUP.md
[787-initial]: https://github.com/Samsen879/a303656/blob/b851a0d438b5f301a3936d5f7771b3be7c4ce655/analysis/research-index/README.md
[787-w2]: https://github.com/Samsen879/a303656/blob/b851a0d438b5f301a3936d5f7771b3be7c4ce655/analysis/research-index/wave-02/README.md
[787-w3]: https://github.com/Samsen879/a303656/blob/b851a0d438b5f301a3936d5f7771b3be7c4ce655/analysis/research-index/wave-03/README.md
[911-log]: https://github.com/Samsen879/a303656/blob/549e015bfe61841ce75a34c28cef4d4053707cd0/analysis/index14-j9-eleven-chart-p16/family16_j9.out
