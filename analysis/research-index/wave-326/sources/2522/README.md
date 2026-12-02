# Actual odd-part rank in the retained-period refund

This is a same-onset refinement of #2519, with exact ancestor pins 89619c6ec9d5c84193bcf66fdb7f328b1ce90a54 (#2519) and the inherited frozen sources. Both limiting constants apply to the original whole-window statistic, for every real X ≥ 2^(2^30), with denominator floor(2X)−floor(X). They do not give a pointwise assertion.

The accompanying drivers are exact plain-text copies. Replay from the directory containing the three named drivers, using the inherited frozen theorem-index root containing wave-309 and its pins:

    python3 -I -B replay_L20_ranked.py replay_L20_prefix.py replay_L20.py /path/to/research-index

The ranked script's source and the mathematical derivation below are separate from the previous unmodified payment machinery.

## Derivation

**同一起点 \(X\ge2^{2^{30}}\) 的物理矩候选上界降至 \(16.2739005249764162\%\)。** 这次用 14 枚小素数认证奇部的两素数、三素数贡献，并在各轴剥去自身底数的整素幂。两套整窗标尺均通过全重放。相较上一轮二进分层，物理上界再降 **0.293582 个百分点**，待根线程独立审计。

| 付款或上界分子 | 上一轮二进分层 | 本轮奇部与实际周期分层 |
|---|---:|---:|
| 前缀平方付款 | `72991825355557408` | `70056003080970959` |
| 安全矩最终分子 | `165706945246989643` | `162771122972403193` |
| 物理矩最终分子 | `165674827524350612` | **`162739005249764162`** |

分子与付款均以 \(10^{18}\) 为刻度。新驱动只更换前缀退款系数。完整 \(Q,Q_I\)、25,820 位 AP 余量、\(P=Z\) 的 signed 终段、全尾付款和低段扫描均沿用冻结输入。每个标签的实际重数和两端 \(X-\sigma,2X-\sigma\) 保留，分母仍是 \(\lfloor2X\rfloor-\lfloor X\rfloor\)。

### 两素数、三素数的可证累计质量

固定 \(\mathcal P=\{3,5,7,\ldots,47\}\) 中的 14 个奇素数。对 \(d\mid q_Z,\ d>Z\)，按二进类 \(j\)、\(t=\min(2,\#\{p\in\mathcal P:p\mid d\})\) 以及 \(g=1_{b\mid d}\) 分组，\(b\) 是当前底数轴。对 \(t=1\) 的偶导子扣掉奇部仅为一个面板素幂的行；对 \(t=2\) 扣掉奇部恰为两个面板素幂的行。扣除集合逐项验证素幂都不超过 \(Z\)，因此它正是所指定的真实保留例外集合。余下 \(t=1\) 至少有两个不同奇素数，余下 \(t=2\) 至少有三个。

按 \(t=0,1,2\) 排列，循环阶的上界为 \(k_b(d)\le d/s\)，其中：

| 二进类 | \(g=0\) 时的 \(s\) |
|---|---|
| \(d\) 奇 | \(2,2,4\) |
| \(v_2(d)=2\) | \(4,8,16\) |
| \(v_2(d)\ge3\) | \(8,16,32\) |

奇素幂的局部群指数均为偶数，LCM 每合并一个新奇素因子至少省一个因子 2。偶类另用 \(\lambda(4)=2\) 与 \(\lambda(2^e)=2^{e-2}\)。当 \(g=1\)，计算 \(k_b(d)=\operatorname{ord}_{d/b^{v_b(d)}}b\) 时，剥去 \(b^{v_b(d)}\) 至少省一个 \(b\)，局部偶阶合并少省一个 2，故表中的 \(s\) 可再乘 \(b/2\)。

两个原生反控表明必须扣例外。\(7^9\cdot11\) 的两轴真实阶都是 \(172944030>d/4\)，\(4\cdot7^9\) 的两轴真实阶都是 \(34588806>d/8\)。加入面板外因子后，\(7^8\cdot11\cdot53\) 的两轴阶都是 \(642363540<d/4\)。驱动还核对了 \(3^{16}\cdot7\cdot53\) 的 3 轴以及 \(5^{11}\cdot7\cdot53\) 的 5 轴。剥去各自底数幂后，实际阶均为 156。

累计质量按 \((j,g,t)\) 分别认证。对任一奇的面板子集积 \(P\)，整调和差与奇数调和差的分布误差，在区间 \((y,Ky]\) 上均不超过 \(1/y\)。这是对 \(\lfloor x\rfloor\) 或奇数计数函数做部分求和。于是每个 \(P\mid d\) 项的误差乘 \(1/P\) 后，至多为该二进类的 \(1/Z,4/Z,4/Z\)。对面板使用精确容斥，乘各分组指示函数的系数绝对和，即得到代码中的 \(e_j\,\texttt{norms}/Z\)。

对 \(q_Z\) 的遗漏再按最小违规素幂扣除。面板外奇素数保留乘子 \(k\) 的 \((j,g,t)\) 类，因此只扣该类的 reciprocal 和。面板内素幂逐一用其真实首个违规幂支付。素数 2 仍只在 \(v_2\ge3\) 类支付。最后扣前述有限面板例外。至 \(8Z\) 的合计认证质量仍超过 \(2.9076\)，大于早先 \(27/10\)。

对每组以 \(KZ\) 为累计右端，以 \(KZ/s\) 为实际周期上包。右端退款随 \(K\) 递减，故累计质量下界经 Abel 求和可安全计价。起点固定的两轴 \((M_b,T_b)\) 为：

| 底数轴 | 累计认证质量 \(M_b\) | 右端计价和 \(T_b\) |
|---|---:|---:|
| 3 | `3688536843463/500000000000` | `718793376172725248/244140625` |
| 5 | `3522272822259/500000000000` | `2527639970168500224/1220703125` |

仍用原公式 \(2(M_b/A_b-T_b/(4A_b^2))\) 扣循环付款。这里 \(A_b\) 是实际长度的原线性下界。截点按左端固定，故对所有更大实数 \(X\) 仍有效。两个轴的瞬态和三半卷积项均保留。See theorem index #787, wave 308, sources/proofs/PREFIX_L2_REFINEMENT.md.

