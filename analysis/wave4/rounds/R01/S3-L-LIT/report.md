# A303656 · Wave 4 R01 S3 · 文献定位报告

**L / Q1–Q8 / LIT　｜　冻结日 2026-12-07**

**[UNRESOLVED]** A303656 以及卷宗 §2.2 的 (N) 均保持未决。Erdős 1980 年提出过同底数、双指数的固定素数集问题。Granville–Pappalardi 给出了异底数差式的二维覆盖。Sun–Zhao 2026 年给出 squarefree 一维模型的真正 iff。三处都能精确指出与 (N) 不同的假设。§3 列出一个采用两个不同素数作底数、五个 inert 素数、五个非零目标的完整覆盖。此对照表明，固定底数为 3、5 在问题中起实质作用。对 Erdős 的同底数原问题，§1 证明至多七个奇素数不足以形成这样的全覆盖。

**阅读约定。** 每个带方括号的标签管辖其下整段、表行或证明。PROVED 用于已核到的正式发表定理、可直接证明的推论，或“作者原文陈述了某定理”这一可核书目事实。对于仅有预印本的结果，另标明出版/审查状态。本次自证的推论属于 S3 候选证据。FINITE COMPUTATION 指附带程序实际重跑的有限命题。小证书只用 Python 标准库。区间位图另需 NumPy。UNVERIFIED 是来源核验标志，与数学进展标签分列。卷宗中的 V、A2、P1 等一律沿用冻结的 AI 审查状态。各节表格与多段证明沿用起首的唯一进展标签。

对计数函数使用自然密度的通常归一化。若 $A(x)=\#(A\cap[1,x])$，正下密度是 $\liminf A(x)/x>0$，在奇数中归一化则把分母换成奇数的个数。本文 $\log_j x$ 表示自然对数迭代 $j$ 次。二进制对数写成 $\log x/\log 2$。

## 1. Q1　一个素数加两个 2 的幂

**[UNRESOLVED]** 截至冻结日，未在核到的原始文献中找到例外奇数具有正下密度、正上密度或确定自然密度的证明。也未找到在非平凡奇数情形用一个固定有限素数集覆盖全部指数对的构造，或一般不可能性定理。关于“是否有覆盖构造”，答案取决于覆盖的是某个增长区间内的一部分指数，还是全部指数。前者确实已经做到了。对全指数覆盖，本报告由 Chen 的一维分类推出至少需要八个不同奇素数，见本节末。

| 标签与出处 | 经原文核对的命题与范围 |
|---|---|
| PROVED · Crocker, *Pacific J. Math.* 36 (1971), 103–107, Theorem I, p.103 | 无穷多个正奇数不能写为 $p+2^a+2^b$。本文开头明订 $a,b>0$，未要求 $a\ne b$。文中利用 $b-a=2^s t$（$t$ 奇）对应的 Fermat 数。处理相等指数需要单独论证。[期刊原文](https://msp.org/pjm/1971/36-1/pjm-v36-n1-p09-p.pdf) |
| PROVED · H. Pan, *Acta Arith.* 148 (2011), 55–61, Th. 1.1, p.56, 证明 §2 | 对例外奇数集 $\mathcal N_*$ 排除更广的 $p^\alpha+2^a+2^b$。存在绝对常数 $C>0$ 使 $\#\mathcal N_*(x)\gg x\exp[-C\log x\,\log_4 x/\log_3 x]$，从而对每个固定 $\epsilon>0$ 有 $\gg_\epsilon x^{1-\epsilon}$。原定理未把 $C$ 或隐常数数值化。证明将 $\alpha\ge2$ 单列，处理余下的两个幂时允许 1。[期刊原文](https://www.impan.pl/shop/publication/transaction/download/product/83300) |
| PROVED · 作者陈述已核 · Yuchen Ding、Yu-Chen Sun、Lilu Zhao，arXiv:2607.05357 (2026)，§1 Th. 1.1 及 §3 | 设 $E_2(x)$ 计不能写为 $p+2^a+2^b$ 的正奇数，$a,b\ge0$。对每个固定 $\eta>0$ 及一切充分大的 $x$，作者给出 $E_2(x)\gg_\eta x\exp[-(4+\eta)\log x\,\log_3 x/\log_2 x]$。§2 Lemma 2.1 的指数非负，§3 包含指数相等情形。版本为作者预印本，未核得独立评审。$x$ 决定所用模数，随机选取剩余类后再对余项使用 Brun–Titchmarsh。原文没有给出固定 $T$ 的全覆盖。[作者原文](https://arxiv.org/abs/2607.05357) |
| PROVED · 原问题出处 · P. Erdős, *A survey of problems in combinatorial number theory*, *Ann. Discrete Math.* 6 (1980), 89–115, §2 p.96，无编号 | 作者问是否存在固定有限素数集和无穷序列，使每个正差 $n_i-2^a-2^b$ 都被集内素数之一整除，并倾向否定。作者接着非常谨慎地猜测几乎所有奇数都有表示。后来的文献也把正比例例外作为问题提出。这些历史表态没有解答密度问题。该句写的是整数序列，紧接着讨论几乎所有奇数。这里依奇数语境陈述非平凡版本，未给原文强加新符号或指数约定。[原始扫描 p.96](https://users.renyi.hu/~p_erdos/1980-03.pdf#page=8) |

**[PROVED] 固定素数问题与密度的方向。** 若有这样的无界正奇数序列，按 $P=\prod_{p\in T}p$ 取一个无界的同余子序列，记其同余类为 $u$。对任意给定 $a,b$ 取其中 $n_i>2^a+2^b$，便有某个 $p\in T$ 使 $p\mid u-2^a-2^b$。于是同一个 $u$ 对所有指数对有效。反之，固定目标覆盖给出一个奇等差数列，模数可取 $\operatorname{lcm}(2,P)$。其中若仍有 $n=p'+2^a+2^b\le x$，则素数 $p'$ 必属于 $T$。这种 $n$ 至多 $|T|(1+\lfloor\log x/\log 2\rfloor)^2$ 个。因此固定全覆盖将推出正下密度。反向蕴涵没有由计数给出。新旧下界除以 $x$ 后都趋于零，这个计算只描述下界自身。

**[PROVED] 指数端点。** 放宽 Crocker 的正指数为非负，对奇数新添的可能是 $p+2$，或 $3+2^k$（$k>0$ 时另一个素数只能是 2）。两组的并是零密度。单就无穷性不能用这一点传递。若已有允许零指数的定量 $x^{1-o(1)}$ 下界，换到正素数幂时，先写 $L=\lfloor\log x/\log2\rfloor$。用 $p^\alpha,\alpha\ge2$ 新增的整数至多 $\sqrt{x}\,L(L+1)^2$，若允许 $\alpha=0$ 再加 $(L+1)^2$。这说明在采用 2026 年下界作输入时，相同数量级也传给素数幂版本。这条推论由本段的计数给出。

**[PROVED] 原始问句的否定。** 在无界正奇数序列的语境下，否定固定素数 obstruction 时须对每个有限 $T$ 找到 $X_T$，使每个奇 $n>X_T$ 都有某个允许的 $(a,b)$，满足 $n>2^a+2^b$ 且 $\gcd(n-2^a-2^b,\prod_{p\in T}p)=1$。这仅是 Erdős 所倾向答案的逻辑形式，差为素数的要求要强得多。若只许正指数却允许偶数目标，$T=\{2\}$ 会平凡地整除每个正差，因而原文前后的奇数语境不可省去。[Erdős 原页](https://users.renyi.hu/~p_erdos/1980-03.pdf#page=8)

**[PROVED] 限制为平方指数时，确实已有完整二维构造。** J.-Z. Xu、Y.-G. Chen，*Period. Math. Hungar.* 93 (2026), 127–130，p.127 原作者摘要。设 $\mathcal V$ 为可写成 $p+2^{a^2}+2^{b^2}$ 的正奇数，$a,b$ 为正整数。若整条正奇等差数列 $\{M h+u:h\ge0\}$ 与 $\mathcal V$ 不交，则 $M\ge510$ 且 $\omega(M)\ge4$。两个界同被 $293\bmod510$ 取到。下界查到期刊原始摘要，未取得该文完整证明。构造可逐项独立核实。目标模 $3,5,17$ 依次是 $2,3,4$。若 $a,b$ 皆偶，两个幂在模 3 下的和为 2，迫使 $p=3$，但模 5 的总和为 $3+1+1\ne3$。奇偶各一时模 5 迫使 $p=5$，而模 17 的总和只能是 $5+2+1$ 或 $5+2-1$。皆奇时模 17 迫使 $p=17$，而模 5 的总和为 $17+2+2\ne3$。放开平方指数后，$293=257+2^5+2^2$ 立刻恢复表示。此例准确说明何种“已知覆盖”能够回答受限问题。[Xu–Chen，期刊原文 p.127](https://link.springer.com/article/10.1007/s10998-026-00717-w)

**[NEGATIVE STRUCTURAL] 对 Q1 本身的有限支集不可能性。** 设 $T$ 为不同奇素数的有限集，$u$ 为任意整数。若对所有正 $a,b$ 都有某个 $p\in T$ 整除 $u-2^a-2^b$，则 $\#T\ge8$。这条由下述已核的一维分类与固定目标条件推出，是本次 S3 的推论。由此也知，公差中至多有七个不同奇素因子的每条正奇等差数列，都有无穷项能写为 $p+2^a+2^b$。证明后述。任意更大支集的情形仍开放。

令 $H_p=\langle2\rangle\subset\mathbb F_p^\times$，本段临时记其阶为 $r_p$。称一行 $a$ 上的 $p$ 活跃，若 $u-2^a\in H_p$。活跃 $p$ 对 $b$ 指定恰一个模 $r_p$ 的类。在每一行上，这些类都必须覆盖 $\mathbb Z$，因为所有正 $b$ 取遍整个联合周期。Y.-G. Chen，arXiv:2312.04120v3，§4 Lemma 4.3 p.18，给出必要的一维结论。设不同奇素数 $p_1,\ldots,p_t$ 的 $r_{p_i}$ 各选一个类能盖 $\mathbb Z$，则 $t\ge6$，$\prod_i p_i\ge5592405$。当 $t=6$，唯一可能的素数集为 $T_0=\{3,5,7,13,17,241\}$。该引理的书面证明和定义已核。下段也给出独立的短程序穷尽 $t\le6$ 的情形。关于一幂等差数列，Chen，*Acta Math. Hungar.* 179 (2026), 196–203，p.196 期刊摘要另明确给出公差 $\ge11184810$ 且至少有七个不同素因子。[引理原文 pp.17–22](https://arxiv.org/pdf/2312.04120v3#page=18) · [2026 年期刊原文 p.196](https://link.springer.com/article/10.1007/s10474-026-01637-4)

假定 $\#T\le7$。若每一行的每个 $p$ 都活跃，则每个 $p$ 均有 $u-H_p=H_p$，因为左侧是与右侧等势的子集。$r_p>1$，故 $H_p$ 中所有元素的和为零，可由乘以 $2$ 后总和不变直接得到。于是 $r_pu=0\bmod p$，且 $p\nmid r_p$，所以 $u=0\bmod p$。但 $a=b$ 时没有任何奇素数能整除 $2^{a+1}$，矛盾。若有某一行少了一个 $p$，其活跃集至多六个，只能恰是 $T_0$。于是 $T_0\subseteq T$，而 $T_0$ 中的每一个素数都必须在**每一行**活跃，否则剩余至多六个，且不可能等于 $T_0$。特别对 $p=7$，必须有 $u-H_7=H_7$，由总和再得 $u=0\bmod7$。这会要求 $-H_7=H_7$，与 $H_7=\{1,2,4\}$ 矛盾。两种情况俱尽。整条等差数列的推论只需对 $M$ 的奇素因子应用刚证的共同避点。取相应正 $a,b$，则 $u-2^a-2^b$ 与 $M$ 互素，因为 $u$ 奇。由 Dirichlet 对互素剩余类的素数定理，有无穷多个正素数等于此模 $M$ 的余数，给出所求数列项。若需互异指数，可把一个指数加上共同周期而保持所有模奇素数的值。在 (N) 上，两个底数不同且限定奇偶类，行上的 orders 也换成 $\operatorname{ord}_p25$。该下界不能直接移植。

**[FINITE COMPUTATION] 如何在无预设最大素数的条件下复核六项分类。** 附件 verify_chen_rows.py 按非降序的 $h=\operatorname{ord}_p2$ 选类。设已选类的周期为 $L$，其中尚有 $s>0$ 点未盖，还可选 $d$ 项，则下一项必满足 $h\le dL/s$，因为其余每项密度最多 $1/h$。令 $g=\gcd(L,h)$，每个未盖点有 $h/g$ 个 lift 到新的周期。模 $h$ 的类 $r$ 恰盖住 $\#\{x\text{ 未盖}:x\equiv r\bmod g\}$ 个 lift。相差 $g$ 的 $r$ 在先前类全体不变的平移 $L\mathbb Z$ 下等价，所以每个 $r\bmod g$ 只试一次。前缀层数 $0,\ldots,5$ 分别访问 $1,4,11,30,61,80$ 个可行待查节点。动态推得的最大下一阶为 32。对每个实际探到的 $h$，试除 $2^h-1$，并检查每个素因子是否真的阶为 $h$，用其个数限制阶的重数。唯一能覆盖的阶列是 $(2,3,4,8,12,24)$，一个类序列是 $(1,0,0,2,2,22)$，模 24 逐点全覆盖。它对应 $T_0$，程序也允许更高阶而在实际搜索中没有到达。此证书给出上述八素数必要条件所需的全部有限输入。

**[PROVED] 固定等差数列上的精确定性二分。** 对正偶数 $M$、奇数 $u$，令 $A(X)$ 计 $n\le X,\ n\equiv u\bmod M$ 中有 $p+2^a+2^b$ 表示的正整数，先取 $a,b\ge1$。若所有 $u-2^a-2^b$ 都与 $M$ 不互素，必有 $p\mid M$，从而 $A(X)\le\omega(M)(1+\lfloor\log X/\log2\rfloor)^2$。此时甚至有整条子数列没有任何表示。写 $2^e\Vert M$，取 $s\ge e$ 使 $2^{s-e}>\omega(M)(s+1)^2$。模 $2^s$ 中延拓 $u\bmod2^e$ 的类有 $2^{s-e}$ 个，所有 $p\mid M$ 及任意两幂的和至多占据 $\omega(M)(s+1)^2$ 个类（大于等于 $s$ 的幂指数只贡献零类）。选剩下的一类并与 $u$ 的奇模部分用 CRT 合并即可。

若存在正 $a_0,b_0$ 使 $\gcd(u-2^{a_0}-2^{b_0},M)=1$，结论则是**正下密度**。令 $M_o=M/2^e$，$h=\operatorname{ord}_{M_o}2$，$M_o=1$ 时取 $h=1$。选 $b\equiv b_0\bmod h,\ b\ge e$，则 $u-2^{a_0}-2^b\bmod M$ 是同一个可逆类。取 $2^b\le X/\log X$、$p\le X(1-2/\log X)$ 且 $p$ 在该类。固定的 $2^{a_0}\le X/\log X$ 对大 $X$ 成立。这些有序选择都给出 $n\le X$，数目渐近于 $X/(\varphi(M)h\log2)$，由固定 modulus 的 prime number theorem 与指数个数相乘得到。Pintz–Ruzsa，*Acta Arith.* 109 (2003), 169–194，§8 (8.2)、Lemma 10 (8.5) p.186，以及 Habsieger–Roblot，*Acta Arith.* 122 (2006), 45–50，§2 Lemma 1 p.46，给出当 $X$ 充分大时，$p_i\le X,\ 1\le b_i\le\lfloor\log X/\log2\rfloor$ 且 $p_1+2^{b_1}=p_2+2^{b_2}$ 的有序四元组不超过 $2(5.3636)X/(\log2)^2$。限制后的重数平方和至多为此数，Cauchy–Schwarz 遂给
$$
\liminf_{X\to\infty}\frac{A(X)}{X}
\ \ge\ \frac{1}{10.7272\,\varphi(M)^2h^2}>0 .
$$
这里按全体整数归一。这个量化下界及其二维应用是本次推论。结合上段的八素数必要条件，可把“至多七个不同奇素因子”的结论从无穷项加强为每条数列上有正下密度。采用非负指数时，在已取得正指数正密度的每条数列中此结论继续成立。按正指数约定，全二维有限 obstruction 的存在也就等价于存在一条完全没有表示的正奇等差数列。全局例外有正下密度是否必有这种数列仍无证明。[Pintz–Ruzsa 期刊原文，p.186](https://www.impan.pl/shop/publication/transaction/download/product/83286#page=18) · [Habsieger–Roblot 期刊原文，§2 Lemma 1](https://www.impan.pl/shop/en/publication/transaction/download/product/82462#page=2) · [固定公差的 PNT，§2 p.2](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2)

## 2. Q2　两平方加至多两个 2 的幂

**[UNRESOLVED]** Platt–Trudgian 的 Question 2 是给出例外密度的良好估计。两幂例外有明确无穷子列，核到的文献没有决定其正下密度、零密度或渐近式。加入一个幂时，可表示者有正下密度，不可表示者下密度至少 $1/2$。本次未找到精确自然密度。 [Platt–Trudgian，§5，Question 1–2](https://arxiv.org/pdf/1610.01672#page=4)

**[PROVED]** D. Platt、T. Trudgian，*Amer. Math. Monthly* 124 (2017), 737–740，Th. 1、Th. 2、Lemmas 2–4（作者版 pp.1–4）。平方是整数平方，指数非负，可省去任何一个幂，重复允许。最小的 $n>1$ 的两幂例外是 $535903$。设 $N_0=1151121374334$，则每个 $2^jN_0$（$j\ge0$）都是例外。Lemma 3 的缩放前提是 $18\mid N_0$ 且种子本身不能表示。因而 $X\ge N_0$ 时例外数至少为 $1+\lfloor\log(X/N_0)/\log2\rfloor$。衍生的这个下界可能远小于实际计数。对一幂，$23\bmod72$ 已全在例外集中。直接验法是 $n\equiv3\bmod4$ 会排除未移及 $2^k,\ k\ge2$。$n-1\equiv22\bmod72$ 的去掉所有 2 因子后的奇部为 $3\bmod4$。$n-2\equiv21\bmod72$ 的 3-adic valuation 为 1。[期刊作者版](https://arxiv.org/pdf/1610.01672)

**[PROVED] 一幂例外下界的证明。** 写 $S=\{x^2+y^2:x,y\in\mathbb Z\}$。Landau 的二平方计数给出 $S(X)=o(X)$（Pan–Zhang §1 亦明确列出所用数量级）。固定 $j\ge0$，取 $C_j=\{2^j(4h+3):h\ge0\}$，密度为 $2^{-j-2}$。$n\in C_j$ 时，$n$ 与每个正的 $n-2^a,\ a\ge j+2$ 的奇部都为 $3\bmod4$，因而至少有一个 $3\bmod4$ 素因子的赋值为奇数，不能是两平方和。等于零也不会发生。其余可表示点包含在 $\bigcup_{a=0}^{j+1}(2^a+S)$ 内，是密度零集。$C_0,\ldots,C_J$ 不相交，令 $J\to\infty$ 得一幂例外下密度 $\ge\sum_{j\ge0}2^{-j-2}=1/2$。Crocker 在非期刊补记末段明述了这个下界。本段给出独立推导。Platt–Trudgian 的“至多两幂”若改成“恰好两幂”，两个表示集合的对称差有零密度，因为一项 $2^a,\ a\ge1$ 可拆成两项 $2^{a-1}$，剩余差异包含于 $S\cup(1+S)$。种子和最小例外仍须依各自约定。[Pan–Zhang 期刊原文 §1](https://www.ams.org/mcom/2011-80-275/S0025-5718-2011-02445-2/S0025-5718-2011-02445-2.pdf) · [Crocker 补记末段](https://www.academia.edu/40835571/Comments_on_On_the_Sum_of_a_Prime_and_Two_Powers_of_Two_and_also_on_On_The_Sum_of_Two_Squares_and_Two_Powers_of_k)

**[PROVED]** H. Pan、W. Zhang，*Math. Comp.* 80 (2011), 1849–1864，§1 Th. 1.1。其集合 $\{p^2+b^2+2^n:p\ \text{素},\ b,n\in\mathbb N\}$ 有正下密度，故允许任意两个整数平方的一幂表示也有正下密度。受限集合的补集较大，其下密度下界无法这样传递。[作者版 pp.1–3](https://arxiv.org/pdf/0812.1259)

**[FINITE COMPUTATION]** 用附带程序重新计算了 $2\le n\le535903$ 的全部可表示位，第一次遗漏为 $535903$。对 $N_0$ 检查含省略、允许重复、不超过 $N_0$ 的全部 898 个无序幂选择。每个非负余数都有 $3\bmod4$ 素数的奇次赋值。具体算法是先建立二平方和位图，再做两次幂平移并。种子则独立做试除找证人。无限缩放由上述 Lemma 3 给出。

**[FINITE COMPUTATION] Burns 的一个数值无法重现。** R. Burns，arXiv:1708.03930 (2017)，pp.9–10 列有两个编号条件。令 $Q=2^7\,3^2\,7^2\,11^2=6830208$，$S_q=\{x^2+y^2\bmod q\}$，要求 $n\bmod128\notin S_{128}$ 且 $n-2^i\bmod Q\notin S_Q$ 对 $0\le i\le6$ 全部成立。原文给出 828139 类。按这两个条件，CRT 位掩码合并及全周期循环位图各自给出 **563375 类**，对应 $563375/6830208$。前者为每个分量统计被排除的小平移再取并，后者直接将 $S_Q$ 的七个平移逐个剔除。程序未尝试猜测原作者的实现。这个精确分歧只涉及所列模数和条件。§2 的 $1/2$ 下界有独立证明。它不涉及 P00 的冻结定理。[原文 pp.9–10](https://arxiv.org/pdf/1708.03930#page=9)

**[PROVED] Burns 复算用的 local criterion。** 对 $q=2^k$，非零模类写成 $2^ju$（$u$ 奇）。若 $k-j\ge2$，可表恰要求 $u\equiv1\bmod4$。若 $k-j=1$ 则可表。为证必要性，两数同奇时把 $(x,y)$ 换成 $((x+y)/2,(x-y)/2)$，其平方和减半。同偶时可除以 4。奇平方为 $1\bmod4$。充分性方面，$u\equiv1\bmod8$ 是 2 的任意幂模数下的奇平方。由模 8 的根起步，一个奇根 $t$ 的修正 $t+2^{r-1}$ 在从 $2^r$ 到 $2^{r+1}$ 时恰翻转第 $r$ 位（$r\ge3$）。$u\equiv5\bmod8$ 则先减 $2^2$。乘 2 的闭性来自 $2(x^2+y^2)=(x+y)^2+(x-y)^2$。零类可表。对 $p\equiv3\bmod4$ 的 $q=p^k$，恰在 $v_p(n)<k$ 为奇数时不可表，因为 $p\mid x^2+y^2$ 强迫 $p\mid x,y$。任意 $p$-adic unit $u$ 模 $p$ 可表，因为平方集与 $u$ 减平方集都有 $(p+1)/2$ 个元素而必交。至少一个坐标非零，其导数可逆，可逐位修正该坐标到模 $p^k$。再乘一个偶次素数幂即覆盖所有其余非零类。对 $p\equiv1\bmod4$，$-1$ 的平方根 $i$ 可提升到任意 $p^k$，用 $(x+iy)(x-iy)=n$ 取两因子 $1,n$ 即表示任意类。CRT 合并这些分量。由此也可看出，奇数部分中只出现一次的 inert 素因子与任意次方的 split 素因子，都不改变模可表性。

**[FINITE COMPUTATION]** 按 Burns pp.9–10 明列的搜索族 $n=2^km$，$k\ge2$，$m=1$ 或仅由指数至少 2 的 $3\bmod4$ 素数构成。$n\le10^7$ 共 1670 个。对每个 $n$ 直接生成二平方和的模补集，精确比较一幂条件留下的有理数比例。唯一最大 modulus 正是作者的 6830208，分子为 563375。$n\le10^6$ 的该族共 584 个，双幂 obstruction 对所有这些 $n$ 都为空。这里分别实现了论文第三条件所印 $i+1\le j\le\operatorname{ord}_m2$ 的端点，以及整数上全部幂的真实条件。后者只需 $i<k$，对 $j>i$ 从 $2^{i+1}\bmod n$ 起实际倍增到首次重复。$i=j$ 可并为单幂。两种实现都返回空。$k<2$ 时首个必要条件的坏集本来就为空。小模数逐对枚举平方作对照，详见 verify_burns_scan.py。上述最大值的唯一性限于指明的搜索族。

**[PROVED]** R. C. Crocker，*On the sum of two squares and two powers of $k$*, *Colloq. Math.* 112 (2008), 235–267，Th. 1（p.236）。对 $k=2$，有无穷多个不同正偶数，不能用两平方加零个、一个或两个 $2$ 的非负整数次幂表示。论文后部对其他同底数 $k$ 分情况讨论。不能把其中属于别的 $k\bmod8$ 的正密度结论搬到 $k=2$。取 $4\mid k$ 作对照。对 $n\equiv7\bmod8$，两个正指数或一个正指数且另一项省去时，差为 $3\bmod4$。若一个指数为 0、另一个至少为 2，差为 $6\bmod8$。其余固定的加数和只给有限个 $S$ 的平移，均为零密度。因此这些 $k$ 的两幂例外下密度至少 $1/8$。此处把指数 0 也计入，避免依赖该论文不同情形间的指数约定。[原文，Th. 1 及篇末总结](https://www.impan.pl/shop/en/publication/transaction/download/product/87281)

**[FINITE COMPUTATION] Platt–Trudgian 的整个已发表区间。** §5 末段报告在 $n\le2^{36}$ 找到 123494 个两幂例外，且均可用三幂。verify_platt_range.py 逐一覆盖 $2\le n\le68\,719\,476\,736$，实际得到 **123494** 个例外，首例 **535903**。按相距 2 计，例外对数为 **0**。所以对每个例外 $n$，$n-2\ge2$ 有两平方加至多两幂的表示，补回 $2^1$ 即给至多三幂表示。当前区间的例外比例是 $123494/68719476735$。这是有限比值，Question 2 问的渐近量仍未知。程序用较小幂平移生成候选，对尚未被覆盖的 824192 个整数，用包含全部合法平移的精确位图复查。例外按升序写成每项 8 字节小端无符号数，其 SHA-256 为 4d590f3dff3a34f10a633a142670b2e7b43696812ab105608195102b156df677。这里独立复算了作者报告的计数与三幂性质。[作者原文 §5 末段](https://arxiv.org/pdf/1610.01672#page=5)

**[FINITE COMPUTATION] 只准 $p\equiv3\bmod4$ 时的一维阶覆盖。** §1 同一穷尽算法再限制 $p\equiv3\bmod4$（此处**包括 3**），准许至多 11 个不同素数，每个取一个模 $\operatorname{ord}_p2$ 类。找不到覆盖。按前缀长 $0,\ldots,9$ 实际访问 $1,6,28,126,527,2134,6189,13312,14668,2784$ 个节点，总数 39775。动态推得的最大候选阶为 40。对阶 $\le32$ 以 $2^h-1$ 分解给出的真实重数为上界；对更高的阶甚至允许无限次重复。这个放宽的模型里仍无覆盖。若覆盖含在其被选中时没有去掉任何未盖点的冗余类，可以删去这个类，所以逐步只试有贡献的剩余类不会遗漏更短的覆盖。完整命令为 <code>python verify_chen_rows.py --inert</code>。下述推论说明这个计算对 Platt–Trudgian 的密度问题有何约束。

**[NEGATIVE STRUCTURAL] 每条公差只含少量 inert 素数平方的等差数列都有正下密度的两幂表示。** 若 $M\ge1$，且至多 11 个不同的 $p\equiv3\bmod4$ 满足 $p^2\mid M$，则每一类 $n\equiv u\bmod M$ 中，可写作两平方加**恰好**两个 2 的非负整数次幂的正整数，相对全体整数有正下密度。因此，若有人用整条等差数列给 Question 2 的例外作证，其公差必须至少被 12 个不同的这种素数的平方整除。特别有 $M\ge(3\cdot7\cdot11\cdot19\cdot23\cdot31\cdot43\cdot47\cdot59\cdot67\cdot71\cdot79)^2=19663795868980373918218107819514161$。这是 S3 的候选推论，所需的有限输入是上段的一维枚举。

证明。取此类中的一个正整数 $n_0=2^j w$，$w$ 奇。令 $B=4M=2^e B_o$，$B_o$ 奇。只须在 $\nu\equiv w\bmod B$ 内构造表示，再取 $n=2^j\nu$；乘 $2^j$ 保持两平方性质，两个指数各增 $j$。若 $w\equiv3\bmod4$，取 $a=1$，否则取 $a=2$。因而 $w-2^a\equiv1\bmod4$。对每个 $p\equiv3\bmod4,\ p^2\mid M$，方程 $2^b\equiv w-2^a\bmod p$ 的解是空集或一个模 $\operatorname{ord}_p2$ 类。由前述无覆盖，能同时避开它们。由周期性，取这样的 $b_0\ge e$，并可取得使 $r=w-2^a-2^{b_0}\ne0$。令 $h=\operatorname{ord}_{B_o}2$（$B_o=1$ 时取 1）。今后只用 $b\ge e,\ b\equiv b_0\bmod h$，从而 $w-2^a-2^b\equiv r\bmod B$。

接着选择一个固定奇数 $D$。对 $p^v\Vert B_o$ 且 $p\equiv1\bmod4$，令 $v_p(D)=\min(v,v_p(r))$。对 $p\equiv3\bmod4$，若 $v=1$ 且 $p\mid r$，令 $v_p(D)=2$，其他一律取零。这样 $D\equiv1\bmod4$ 且是两平方和。设 $g=\gcd(D,B)$、$K=B/g$。逐素数可见 $g\mid r$，$r/g$ 和 $D/g$ 均与 $K$ 互素。这里平方整除 $M$ 的 inert 素数都已在选 $b_0$ 时避开，恰好一次整除又整除 $r$ 的 inert 素数从 $K$ 中完全消去。故 $DP\equiv r\bmod B$ 给素数 $P$ 指定一个可逆模 $K$ 类。因 $4\mid K$ 且 $r\equiv D\equiv1\bmod4$，该类是 $1\bmod4$。每个这样的 $P$ 都使 $DP$ 为两平方和。

最后要证明正**下密度**。取 $P\le X(1-2/\log X)/D$ 且在上述素数类，取 $2^b\le X/\log X$ 且 $b$ 在上述指数类。当 $X$ 充分大，所有 $\nu=DP+2^a+2^b$ 均 $\le X$。固定模数的 PNT 给这些选择数渐近于 $X/(D\varphi(K)h\log2)$。重合时 $D(P_1-P_2)=2^{b_2}-2^{b_1}$。对角线重数至多 $\pi(X)\lfloor\log X/\log2\rfloor$。若 $b_2>b_1\ge2$，差不能被奇数 $D$ 整除则没有解，否则商为正偶数 $H$。Pintz–Ruzsa §2 Lemma 3 (2.11) 对 $P_i\le X$ 的素数对给出 $R(H)<2C_0 C^* f(H) X/(\log X)^2$，其中 $C^*=3.9171$，$f(m)=\prod_{\ell\mid m,\ell>2}(1+1/(\ell-2))$（积取素数）。因 $H\mid2^{b_2}-2^{b_1}$，此项上界可用原幂差对应的 $f$ 代替。于是逐项采用该文 (8.7)–(8.16) 对同一幂差总和的估计，整个重数平方和仍至多 $10.7272X/(\log2)^2$。这一步比较的是 sieve 上界，毋须假设实际素数对数对整除关系单调。Cauchy–Schwarz 给出 $n$ 相对全体整数的下密度至少
$$
\frac{1}{2^j\,10.7272\,D^2\varphi(K)^2 h^2}>0 .
$$
某些数列上仍然可以同时有无穷例外。此结果约束的是用**整条**等差数列证明正密度的构造。[Pintz–Ruzsa，Lemmas 3、10，pp.171、186–188](https://www.impan.pl/shop/publication/transaction/download/product/83286#page=18)

## 3. Q3　两个不同底数的 covering congruences

**[PROVED]** A. Granville、F. Pappalardi，*Two dimensional covering systems and possible prime producing $a^m-b^n$*，arXiv:2601.10296v2 (2026)，§1 p.1、Remark (vi)、§2。作者把不同底数的差在所有 $m,n\in\mathbb Z_{\ge0}$ 上被固定有限素数集整除，作为二维覆盖问题研究。最简例子是 $\gcd(41^m-34^n,105)>1$。若 $m$ 偶，模 3 两项同为 1。若 $n$ 偶，模 5 两项同为 1。两者都奇时模 7 两项同为 $-1$。这是预印本中的例子，上述逐类同余给出独立证明。一般地，对 $p\nmid ab$，两项相等的离散对数满足一个齐次线性同余。反向可先指定所需局部数据，再用 CRT 选择底数。[原文 §§1–2](https://arxiv.org/pdf/2601.10296)

**[PROVED] 固定加号目标的推论。** 沿用这两个底数，实际有
$$
\gcd(47-41^m-34^n,105)>1\qquad(m,n\ge0).
$$
模 3，$41\equiv-1,\ 34\equiv1$，$m$ 偶时和为 2。模 5，$41\equiv1,\ 34\equiv-1$，$n$ 偶时和为 2。模 7，两底数都为 $-1$，双奇时和为 $-2$。而 $47$ 在三个模数下分别是 $2,2,-2$。这样就有同一固定整数目标、两个独立指数及覆盖全平面的实例。此加号改写是本报告推论。这里使用了 3、5，底数可选，而且这两个底数的平方在三个域上均为 1。在卷宗模型中，只有 $p>3,\ p\equiv3\bmod4$ 能入选，$9,25$ 的阶由这些既定素数确定。一般非零目标给出的 $\log(z-3^{c_1}9^u)$ 也没有上述线性同余形式。[构造所依据的原例，p.1](https://arxiv.org/pdf/2601.10296v2#page=1)

**[NEGATIVE STRUCTURAL]** 对无平移的正和，若 $Q$ 奇且 $\gcd(Q,ab)=1$，取 $m,n$ 为 $\varphi(Q)$ 的正倍数，有 $a^m+b^n\equiv2\bmod Q$，故 $\gcd(a^m+b^n,Q)=1$。该简单反例只排除这组条件下目标为零的全指数覆盖。单一 parity class 可以排除这组指数。一个非零目标自有不同的局部方程。特别地，不能借此删除 (N) 的零目标。

**[PROVED]** Z.-W. Sun、M.-H. Le，*Acta Arith.* 99 (2001), 183–190，Th. 2, pp.184–185，证明有无穷多个正奇数不能写成 $c(2^a+2^b)+p^\alpha$，其中 $c$ 为 Fermat 数，$a,b,\alpha\ge0$。P. Yuan，*Acta Arith.* 115 (2004), 23–28，Th. 1.1 p.24，对每个固定正整数 $c$ 证明有无穷多个奇数不能如此表示。两项都是底数 2 的幂。系数 $c$ 可以任取，并不会把第二项变成一个独立变化的底数幂。Yuan 还使用 $S$-unit 方程的有限性。从其无限例外结论不能读出一个固定全覆盖。[Sun–Le 原文](https://www.impan.pl/shop/en/publication/transaction/download/product/83066) · [Yuan 原文](https://www.impan.pl/shop/publication/transaction/download/product/82387)

**[PROVED] 本报告的更强异底数对照。** 可同时保留 (N) 的全部 inert 素数限制、两坐标都为非平凡奇阶、每个目标非零、各行共用目标，甚至让两个底数为乘法独立的素数。取
$$
A=561229,\quad B=3061937,\quad Z=21241,\quad
D=7\cdot19\cdot31\cdot43\cdot67=11878363 .
$$
对每个 $m,n\ge0$，$\gcd(Z-A^m-B^n,D)>1$。以下表是完整证明中唯一需要的模运算，点为 $(m\bmod3,n\bmod3)$。

| $p$ | $A\bmod p$ | $B\bmod p$ | $Z\bmod p$ | 恰好被覆盖的点 |
|---:|---:|---:|---:|---|
| 7 | 4 | 4 | 3 | $(0,2),(2,0)$ |
| 19 | 7 | 11 | 18 | $(1,1),(2,2)$ |
| 31 | 5 | 5 | 6 | $(0,1),(1,0)$ |
| 43 | 36 | 36 | 42 | $(1,2),(2,1)$ |
| 67 | 37 | 37 | 2 | $(0,0)$ |

各底数的表项均满足 $g^2+g+1=0\bmod p$，故 $\operatorname{ord}_p A=\operatorname{ord}_p B=3$。其平方的阶仍为 3。五行不重不漏地覆盖九点。原始全指数平面已覆盖，在任一固定 parity class 中乘 2 后加固定位也是模 3 的双射。$A,B$ 的素性可直接试除到各自平方根，程序亦已核验，所以乘法独立。该例由 CRT 指定前述表中阶 3 的两个像得到，并非所引论文中的数值。其每个域中的子群均为 $\mu_3=\{1,g,g^2\}$。同一元素的两倍形成 $2\mu_3$，不同元素之和为余下元素的负数，形成 $-\mu_3$。两集不交，否则 $(-2)^3=1\bmod p$ 将强制 $p\mid9$。故非零输出有至多两个有序原像。在“两底数模每个所用素数的阶恰为 3”的全平面模型中，四个素数至多覆盖八个点，五个是最少的。此项是 S3 自证的比较实例。其常数底数与卷宗不同。

**[CONDITIONAL] 当加数和自由指数较多时，已有真正的异底数 every-sufficiently-large 定理。** Yafang Kong，*Frontiers in Combinatorics and Number Theory* 2 (2026), 63–74，p.63 摘要所列主结果。假设 generalized Riemann hypothesis。取 $S=\{2,\ldots,50\}$ 中全部非 perfect powers，共 40 个。每个充分大的偶数都等于 $p+q+\sum_{s\in S}s^{\nu_s}$，$p,q$ 为素数，所有 $\nu_s$ 为正整数。所核原始页面给全文摘要，未读取并不需要的证明细节。两个素数和 40 个可调指数都出现在假设/表示式中。[期刊原页](https://www.aimsciences.org/article/doi/10.3934/fcnt.2026013)

## 4. Q4　distortion method 对非 coset 的适用边界

**[PROVED]** Balister、Bollobás、Morris、Sahasrabudhe、Tiba（BBMST），*Erdős covering systems*, *Acta Math. Hungar.* 161 (2020), 540–549，Th. 2.1、Def. 3.1、Lemmas 3.2、4.1、4.2（作者版 pp.2–5）。在 $Q=\prod_{i=1}^n S_i$ 中，hyperplane 的每个坐标为一个点或整集，$F(A)$ 记被固定的坐标集。parallel 的定义是 $F(A)=F(A')$。Th. 2.1 假设全序列中 $|S_i|\ge2$ 且 $\liminf |S_i|/i>3$，结论是存在只依赖该序列的 $C$，任意前 $n$ 个坐标的 hyperplane 覆盖，或含平行的一对，或含 $F(A)\subseteq\{1,\ldots,C\}$ 的成员。[作者版 §§2–4](https://arxiv.org/pdf/2211.01417)

**[PROVED] 任意 prefix-measurable 坏集的版本。** $S_i$ 是非空有限集，$Q_k=\prod_{i\le k}S_i$。取任意 $B_k\subseteq Q_k$ 并往后按 cylinder 提升。$P_0$ 是单点分布。给定 $x\in Q_{k-1}$，令 $\alpha=\alpha_k(x)$ 为新坐标中落入 $B_k$ 的均匀比例。固定 $0<\delta\le1/2$。令条件质量 $b=(\alpha-\delta)_+/(1-\delta)$ 均分在坏点，$1-b$ 均分在好点。$\alpha=0,1$ 时只在非空的那部分分配质量。由此依次定义 $P_k$。每一步保留全部旧边际，并且
$$
P_k(B_k)=\mathbb E_{P_{k-1}} b
\le\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta(1-\delta)}.
$$
当 $\alpha\ge\delta$，这就是 $(\alpha-2\delta)^2\ge0$。当 $\alpha<\delta$ 左端的被积项为零。所以
$$
\sum_{k=1}^n\frac{\mathbb E_{P_{k-1}}\alpha_k^2}{4\delta(1-\delta)}<1
\quad\Longrightarrow\quad Q_n\ne\bigcup_{k=1}^n B_k.
$$
证明的最后一步是在**同一个** $P_n$ 下用 union bound，各 $B_k$ 的质量等于其加入时的质量。对非空坏部分，点质量相对均匀分配放大倍数为 $b/\alpha\le1/(1-\delta)$。对好部分，若 $\alpha\le\delta$ 则为 $1/(1-\alpha)$，否则恰为 $1/(1-\delta)$。这就解释了 $P_k$ 可以依赖已定的 $z_p$。本段从原文机制直接推导一般集合形式。它没有提供任何一个具体曲线族所需的二阶矩估计。[BBMST，Def. 3.1、Lemma 3.2](https://arxiv.org/pdf/2211.01417#page=3)

**[PROVED]** 在 BBMST 原来的无平行 hyperplane 情形，Lemma 4.1 给出
$$
\mathbb E_{P_{k-1}}\alpha_k^2\le |S_k|^{-2}
\prod_{j<k}\left(1+\frac{3}{(1-\delta)|S_j|}\right).
$$
Lemma 4.2 对 $F(A)\subseteq[1,k]$ 的单个 hyperplane 给出 $P_k(A)\le\prod_{j\in F(A)}[(1-\delta)|S_j|]^{-1}$。第一式的证明用到固定坐标支集和不平行性。给定 $c,p,z_p$ 后，卷宗的 $F_p^c(z_p)$ 只保证每行至多一个位置。这个位置可随行变化。仅以“每行至多一个”代替 hyperplane 假设，原证明中的支集计数就没有依据。[BBMST，§4](https://arxiv.org/pdf/2211.01417#page=5)

**[PROVED] 已核预印本的准确范围。** L. Duan、Z. Ge、B. Wang、C. Wang、B. Xue，arXiv:2611.03290v1 (2026)，§1 pp.1–3。Th. 1.1 对有限 nilpotent group $G$ 的左 cosets $a_iH_i$，要求 indices $D_i$ 互异且全为 $D_i\ge M(\varepsilon)$，其中 $\varepsilon>0$。未覆盖比例至少
$$
\tfrac12\exp\!\left(-4\sum_i\mu_\varepsilon(D_i)/D_i\right).
$$
$\mu_\varepsilon$ 为乘性函数，$\mu_\varepsilon(1)=\mu_\varepsilon(2^a)=1$，奇素数 $\ell$ 的任意正次幂取值 $1+\ell^{-1}(\log\ell)^3\exp((\log\log\ell)^\varepsilon-1)$。Cor. 1.2–1.3 给所有维数统一的 affine full-rank lattice 版本。Th. 1.4 的重复指标条件如下。给定函数 $m:\{2,3,\ldots\}\to\mathbb Z_{\ge0}$，设
$$
A_\ell=\sum_{P^+(D)=\ell}\frac{m(D)\tau(D)}D,\qquad
B_\ell=\frac{\log^2(2\ell)}{\ell}\sum_{P^+(D)=\ell}\frac{m(D)^2\tau(D)^2}D .
$$
若 $\sum_{\ell\ {\rm prime}}\min(A_\ell,B_\ell)<\infty$，则存在 $M(m)\ge2$。每个 $D$ 的 coset 数 $\le m(D)$、所有 $D_i\ge M(m)$ 时，未覆盖比例 $\ge2^{-\omega(Q)-1}$，$Q=\operatorname{lcm}_iD_i$。这里 $\tau$ 数正因子，$\omega$ 数不同素因子。阈值依赖全函数 $m$。把活跃 fibre 拆成点所对应的 lattice cosets，在完整指数空间中每个点的 index 都是 $h_3(p)h_5(p)$。同一 fibre 有几多个点便产生几重相同 index，其他素数还能再次产生这一 index。仅仅列出某个有限族的 $m$，没有检验未知的 $M(m)$。Cor. 1.5 把 Th. 1.4 搬到任意维 affine full-rank sublattices。Prop. 6.1 还允许有限群 $G$ 有正规 nilpotent 子群 $K$，且 $[G:K]\le B$ 为给定整数界。同一 summability 条件成立、所有 $D_i\ge M(m,B)$ 时，未覆盖比例至少 $2^{-\omega(Q_K)-1}$，$Q_K=\operatorname{lcm}_i[K:K\cap H_i]\mid Q$。放宽的是群的类别，坏集仍为左 cosets。论文的陈述已核，未核得独立评审。[作者原文](https://arxiv.org/abs/2611.03290)

**[PROVED] 已核预印本的另一种二维覆盖。** J. E. Cremona、P. Koymans，arXiv:2601.03212v3 (2026)，Def. 1.1 pp.1–2，Ths. A、B（5.8、6.8）。其 lattice 是 $\mathbb Z^2$ 的有限指数子群。irredundant 指删除一个成员就不再覆盖，minimal 更要求把任一成员换成其真子晶格也不再覆盖。A 说同一素数 $p$ 的幂为全部 indices 的 irredundant covering 可由平凡覆盖依次 $p$-refinement 得到。B 说在任意 irredundant covering 中，若 indices 的最小公倍数为 $\prod_{i=1}^t p_i^{e_i}$，成员数至少为 $t+1+\sum_i e_i(p_i-1)$。Th. C（7.3–7.5）在同一 homogeneous 模型中分类至多八个成员的 minimal coverings。表 1–3 分别给出大小至多 6 的 55 个、大小恰为 7 的 144 个和大小恰为 8 的 724 个。对象是经过原点的整晶格。GP 差式的离散对数就是一种来源。任意 affine translates、更不用说带非零目标的离散对数曲线，不在该结论的假设内。[作者原文，pp.1–2](https://arxiv.org/pdf/2601.03212)

**[PROVED]** 非 coset 的有限网格确有另一个定理可对照。Bishnoi、Clark、Potukuchi、Schmitt，*Combin. Probab. Comput.* 27 (2018), 310–333，Th. 1.2 p.312。给交换环中满足 Condition (D) 的非空有限 $A_i$（同一坐标内不同元素之差不是零因子），$a_i=|A_i|$，$1\le b_i\le a_i$，非零多项式 $f$ 满足 $\deg_i f\le a_i-b_i$。网格上非零值的点数至少为 $\min\prod_i y_i$，其中 $b_i\le y_i\le a_i$ 为整数且 $\sum_i y_i=\sum_i a_i-\deg f$。例如在同一域上，若若干非零曲线方程的乘积满足每坐标次数比该轴长度小，取 $b_i=1$ 便排除了覆盖。原理是低次数多项式在网格上的非消失。各 $F_p^c$ 分属不同特征。将它们写在一个 exponent grid 上尚无满足上述次数条件的共同多项式表示。多项式环的 residue-class 覆盖研究则是对理想取 coset，须区别于多项式的零集。[期刊作者稿，Th. 1.2](https://community.middlebury.edu/~jschmitt/papers/on_zeros_of_a_polynomial_in_a_finite_grid.pdf) · [Li–Wang–Wang–Yi，§1](https://arxiv.org/abs/2308.05378)

**[UNRESOLVED]** 本次未核得一项能够从 (N) 的固定目标条件出发，对非 coset 曲线直接给出上述 distortion 二阶矩预算的外部定理。即使原始均匀分布下的每条曲线都有非平凡点数界，仍须分析在 $P_{k-1}$ 下，不同曲线在**同一**低层点上同时出现的程度。

## 5. Q5　$x+y=z$ 在相同及不同 multiplicative cosets 中的精确界

**[PROVED]** 记 $G,G'\le\mathbb F_p^\times$ 的阶为 $r,s$，$u,v\ne0$，$N(z)=\#\{(x,y)\in uG\times vG':x+y=z\}$。总有 $N(z)\le\min(r,s)$，因为任意 $x$ 确定至多一个 $y$，反之亦然。$z=0$ 时，$N(0)=|uG\cap(-vG')|$。交集若非空，由其任一点平移回去便是 $G\cap G'$，故准确的两个可能值是 $0,\gcd(r,s)$。等阶 terminal block 交非空时给出整条线。下面凡用非零目标，都明确要求 $z\ne0$。

**[PROVED] 不同阶的无隐常数界。** Corvaja–Zannier，*J. Eur. Math. Soc.* 15 (2013), 1927–1942，Th. 2 p.1929（后有 Cor. 1）。令 $X$ 为特征 $p$ 的域上的 smooth projective absolutely irreducible curve，$U,V$ 为模常数 multiplicatively independent 的有理函数，且 $dU,dV$ 均非零。令 $S$ 为其零极点并集，$\chi=|S|+2g-2$。定理给出 $\sum_{P\notin S}\min\{v_P(1-U),v_P(1-V)\}\le\max\{3(2\deg U\deg V\,\chi)^{1/3},12\deg U\deg V/p\}$，可在代数闭包上使用。对 $X=\mathbb P^1$、$U=(t/u)^r$、$V=((z-t)/v)^s$，有 $S=\{0,z,\infty\}$、$\chi=1$。若 $U^iV^j$ 为常数，在 $0,z$ 分别取赋值即得 $ri=sj=0$。$r,s\mid p-1$ 确保微分非零。每个所求解的 $t=x$ 是公共单根。于是所有 $z\ne0$ 都有
$$
N(z)\le\min\left\{r,s,\ \max\left(3(2rs)^{1/3},\frac{12rs}{p}\right)\right\}.
$$
两项切换的精确条件是 $32r^2s^2\le p^3$ 时第一项较大。若 $r,s$ 非常悬殊，应保留外层的 $\min$。原生整块上指数坐标与各自的乘法轨道逐点双射，故可令 $r=h_3(p),s=h_5(p)$。真正的子群陪集小块也可按该块自己的阶重新代入。[期刊原文，Th. 2](https://ems.press/content/serial-article-files/31918)

| 标签与来源核验 | 范围、常数及读法 |
|---|---|
| UNRESOLVED · García–Voloch 原件 UNVERIFIED | *J. Number Theory* 30 (1988), 345–356。Mattarei p.1 引原 Cor. 1 并列出 Fermat 曲线界。Vyugin–Shkredov 2012 §1 (1) 明列 $\lvert R\rvert <(p-1)/((p-1)^{1/4}+1)$ 且 $\mu\ne0$ 时 $\lvert R\cap(R+\mu)\rvert \le4\lvert R\rvert ^{2/3}$。本次读到了这两处作者原文与 Voloch 的书目，1988 年原 PDF 未能取得。不以它为任何新证明的唯一依据。[作者书目](https://www.math.canterbury.ac.nz/~f.voloch/uc-preprint.html) · [2012 年原文 §1](https://arxiv.org/abs/1102.1172) |
| PROVED · Heath-Brown–Konyagin, *Quart. J. Math.* 51 (2000), §3 Lemma 5，作者稿 p.8 | $h\mid p-1$，$\mu_h$ 为阶 $h$ 子群，$U$ 由 $T\ge1$ 个互异 $\mu_h$-cosets 各取一代表。$h^4T<p^3$ 时，$\sum_{w\in U}\lvert \mu_h\cap(\mu_h+w)\rvert \ll(hT)^{2/3}$。这是同一子群的多平移总界。原式未给数值隐常数。[作者稿 §3](https://doi.org/10.1093/qjmath/51.2.221) |
| PROVED · I. V. Vyugin、I. D. Shkredov, *Sb. Math.* 203 (2012), 844–863，Cor. 1.2，pp.845–846 | $R\le\mathbb F_p^\times$，$k\ge1$，$\mu_i$ 两两不同且非零。若 $32k\,2^{20k(\log(k+1)/\log2)}\le r=\lvert R\rvert $ 且 $p\ge4kr(r^{1/(2k+1)}+1)$，则 $\lvert R\cap\bigcap_{i=1}^k(R+\mu_i)\rvert \le4(k+1)(r^{1/(2k+1)}+1)^{k+1}$。该文 log 以 2 为底，公式已按自然对数改写。所有平移在同一域，不能将不同素数的事件视为这里的多个 $\mu_i$。[作者原文](https://arxiv.org/pdf/1102.1172#page=2) |
| PROVED · Betsumiya–Hirasaka–Komatsu–Munemasa, *Linear Algebra Appl.* 438 (2013), 111–120，Th. 1.1(i)，作者版 p.2 | $q$ 是奇素数 $p$ 的幂，$k\mid q-1$，$e=(q-1)/k$。当 $p>3k/2-1$ 时，任意 $0\le a,b<e$ 的 cyclotomic number $(a,b)\le\lceil k/2\rceil$。对等阶组及 $z\ne0$，将 $x$ 变为 $-x/z$，$y$ 变为 $y/z=1-x/z$，得到两个 cosets 相差 1 的交。因此任意两个阶 $k$ 的 cosets 均适用。冻结 SC 采用的 $p\ge2k+1$ 是充分范围。[作者原文](https://arxiv.org/pdf/1109.6539#page=2) |
| PROVED · S. Mattarei, *Finite Fields Appl.* 13 (2007), 773–777，未编号 Corollary，作者版 p.2 | $p$ 素，$a,b\in\mathbb F_p^\times$，$n\ge4$ 且 $n\mid p-1$、$n^4\ge4(p-1)$。曲线 $aX^n+bY^n=Z^n$ 的射影点数 $N_n<3\cdot 2^{-2/3}n^{4/3}(p-1)^{2/3}$。取 $a=u/z,b=v/z$ 且 $r=s=(p-1)/n$。每个非零 affine 解有 $n^2$ 个原像，故 $N(z)<3\cdot2^{-2/3}r^{2/3}$。这里的 $n$ 是子群指数。[作者原文](https://arxiv.org/pdf/math/0511339#page=2) |
| PROVED · T. Do Duc、K. H. Leung、B. Schmidt，*Algebraic Combinatorics* 3 (2020), 39–53，Ths. 1.2–1.3 p.40 | $q=p^f=ek+1$，$e,k>1$。若 $p>(\sqrt{14})^{k/\operatorname{ord}_k(p)}$，则所有 $(a,b)\le3$。$k$ 素且 $p>(3^{k-1}k)^{1/\operatorname{ord}_k(p)}$ 时上界为 2。对素域 $k\mid p-1$，此处 $\operatorname{ord}_k(p)=1$。也可在同一域中取 $k=\operatorname{lcm}(r,s)$，用各自包含原 coset 的两个阶 $k$ 的 cosets 给出上界。须核实此较大的 $k$ 仍满足门槛。[期刊原文](https://numdam.org/item/10.5802/alco.86.pdf#page=2) · [作者版](https://www3.ntu.edu.sg/home/Bernhard/Publications/pub/CycloNumbers.pdf) |

**[PROVED] 大子群区间还能作一个显式核对。** 设 $d=(p-1)/r$，$e=(p-1)/s$，$t=\gcd(d,e)$。$z\ne0$ 时，令所有乘法特征（包括主特征）在零处取零，有
$$
\left|N(z)-\frac{p-2}{de}\right|
\le \frac{d+e+t-3+\{(d-1)(e-1)-(t-1)\}\sqrt p}{de}.
$$
为证此式，将每个 coset indicator 写成其 annihilator 中特征的平均，附上 coset 代表的逆相位。令 $X=x/z$，所得 Jacobi sum 为 $J(\chi,\psi)=\sum_X\chi(X)\psi(1-X)$。两个主特征给 $p-2$。恰一个主特征的 $d+e-2$ 项各为绝对值 1。两者非主但乘积为主的 $t-1$ 项亦然（$X/(1-X)$ 跑遍除 $-1$ 外的域元素）。其余项绝对值 $\sqrt p$，因为 $J(\chi,\psi)\tau(\chi\psi)=\tau(\chi)\tau(\psi)$，等式由按两个自变量之和分组得到。对非主 $\chi$，展开 $|\tau(\chi)|^2$、以 $X/Y$ 分组，内和在比值等于 1 时为 $p-1$，其余为 $-1$，故等于 $p$。逐项取绝对值得式。这个估计在 $rs/p$ 大过 $\sqrt p$ 时有相对精度。单条曲线的平均主项仍不能控制多素数的共同避点。

**[UNRESOLVED] 本地计数到多素数覆盖的一步。** 将任一上界搬到低位 projection 会把“该点有某个 lift”错认作“该 lift 与别的素数一致”。本节的等式和上界只指明同一有限域、同一真实 coset block 内的点数。高位投影、任意截面及多素数交事件都需要新的论证。

**[PROVED] 一个能同时处理多个异阶 coset pairs 的已发表版本。** I. D. Shkredov，*On tripling constant of multiplicative subgroups*, *Integers* 16 (2016), A75，Lemma 1、式 (8)，p.3。另见 Vyugin–Solodkova–Shkredov，*Math. Notes* 100 (2016)，Lemma 2。$p>2$ 为素数，$\Gamma,\Pi\le\mathbb F_p^\times$ 的阶为 $r,s$。$M_\Gamma,M_\Pi$ 分别是不同 cosets 的代表集，$\Theta\subseteq M_\Gamma\times M_\Pi$，$t=\#\Theta$。当 $(rs)^2t<p^3$ 且 $t\le rs/33^3$ 时，
$$
\sum_{(a,b)\in\Theta}
\#\{(x,y)\in\Gamma\times\Pi:ax+by=1\}
\ll (rs\,t^2)^{1/3}.
$$
选 $a=u/z,\ b=v/z$ 的 coset 代表即可涵盖非零目标。其优势是同一域中对**不同代表对**成批求和。重复同一个代表对不会产生新的 $\Theta$ 元素。隐常数在所核的引理陈述中没有给出。两篇作者原文均归功于 Mit’kin 2003。原始俄文论文全文未取得。该条不把不同素数域混入同一平均。[Shkredov 原文 p.3](https://emis.de/ft/19629#page=3) · [Vyugin 等原文，Lemma 2](https://m.mathnet.ru/links/15cb457abe9d1b73d4241a10a11f7a17/mzm10839.pdf#page=2)

## 6. Q6　gcd、同时小阶与 smooth orders

**[PROVED]** 对 $p\nmid ab$，令 $r_p=\operatorname{ord}_p a,\ s_p=\operatorname{ord}_p b,\ L_p=\operatorname{lcm}(r_p,s_p)$。$p\mid\gcd(a^m-1,b^n-1)$ 当且仅当 $r_p\mid m,\ s_p\mid n$。同指数时条件简化为 $L_p\mid n$。$L_p$ 是生成群 $\langle a,b\rangle\bmod p$ 的阶。卷宗取 $a=9,b=25$ 时，$H_p=\max(r_p,s_p)$，所以 $H_p\le L_p\le r_ps_p\le H_p^2$。小阶、仅有小素因子的阶、以及生成群阶小，是三个不同条件。

**[PROVED] 数域 gcd 的定性上界。** Corvaja–Zannier，*A lower bound for the height of a rational function at S-unit points*, *Monatsh. Math.* 144 (2005), 203–224，Cor. 1 及式 (1.3)，作者版 p.2。固定 finitely generated $\Gamma\subset\mathbb G_m^2(\overline{\mathbb Q})$。对任意 $\epsilon>0$，除去依赖 $\Gamma,\epsilon$ 的有限多个乘法独立点 $(u,v)\in\Gamma$，广义 log-gcd 不超过 $\epsilon\max\{h(u),h(v)\}$（式 (1.3) 使用负号）。对固定乘法独立整数 $a,b\ge2$，取 $\Gamma=\langle(a,1),(1,b)\rangle$。$m,n\ge1$ 时 $u=a^m,v=b^n$ 仍乘法独立。整数在无穷处不给负贡献，有限处之和正是 $\log\gcd(a^m-1,b^n-1)$。因此除了有限多个 $(m,n)$，
$$
\log\gcd(a^m-1,b^n-1)<\epsilon\max(m\log a,n\log b).
$$
固定底数时令 $m=n$，并调整 $\epsilon$，即得经典的 $\gcd(a^n-1,b^n-1)<\exp(\epsilon n)$。2003 年 Bugeaud–Corvaja–Zannier，*Math. Z.* 243, 79–84，是这个同指数结论的原始出处。原稿与最终排版的定理编号未能复核。本次只能打开该刊订阅预览，核到了合作者后来的陈述及上述更一般定理的原文。Subspace Theorem 的这个结论不给可核数值的最后一个例外指数。[Corvaja–Zannier 原文，Cor. 1](https://arxiv.org/pdf/math/0311030#page=2) · [Corvaja 的原作者说明，Ths. 2–3](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1710-01.pdf) · [2003 出版记录](https://doi.org/10.1007/s00209-002-0449-z)

**[PROVED] 有效而精确的有限平均。** $a,b\ge2$，$M,N$ 为正整数，下面无需乘法独立。令 $r_{p^j}=\operatorname{ord}_{p^j}a,\ s_{p^j}=\operatorname{ord}_{p^j}b$。逐个计数 $p^j$ 同时整除两项的次数，得到
$$
\frac1{MN}\sum_{m=1}^M\sum_{n=1}^N\log\gcd(a^m-1,b^n-1)=
\frac1{MN}\sum_{\substack{p\nmid ab,\ j\ge1\\p^j\le\min(a^M-1,b^N-1)}}
(\log p)\left\lfloor\frac M{r_{p^j}}\right\rfloor
\left\lfloor\frac N{s_{p^j}}\right\rfloor .
$$
这是有限和恒等式，来自 $v_p(d)=\sum_{j\ge1}1_{p^j\mid d}$。用对角平均会得到 $\lfloor N/\operatorname{lcm}(r_{p^j},s_{p^j})\rfloor$。二者不能互换。K.-H. Nguyen-Dang，arXiv:2606.07959 (2026)，§5 Props. 5.1–5.2，从相同的局部结构研究同指数序列。该文已有 J. Number Theory 的期刊记录，DOI 10.1016/j.jnt.2026.08.011。这里的编号按作者稿而非另行假定期刊编号。本文的二重平均由上述计数直接证明。[作者原文 §5](https://arxiv.org/abs/2606.07959) · [期刊记录](https://doi.org/10.1016/j.jnt.2026.08.011)

| 标签与原文 | 定理的准确用途 |
|---|---|
| PROVED · Pomerance–Shparlinski，*Smooth orders and cryptographic applications*, ANTS V, LNCS 2369 (2002), 338–348，Th. 3 p.344，§1 p.338 | $L_2(x,y)=\#\{p\le x:p\ne2,\ P^+(\operatorname{ord}_p2)\le y\}$，$u=\log x/\log y$，$\rho$ 为 Dickman–de Bruijn 函数。原文范围 $\exp(\sqrt{\log x\,\log\log x})\le y\le x$，结论 $L_2(x,y)\ll\pi(x)u\rho(u/2)/\log(2u)$。$\rho(u)=1$ 于 $0\le u\le1$，$u\rho'(u)=-\rho(u-1)$ 于 $u>1$。原文 p.338 明说固定 $g\in\mathbb Z\setminus\{0,\pm1\}$ 也可用。对 $g=9,25$ 的具体改动是小阶部分 $\#\{p:\operatorname{ord}_p g=j\}\le j\log g/\log2$，因为这些不同素数的积整除 $g^j-1$。大阶部分只用 $p-1$ 有合适的 smooth 因子。$\ll_g$ 的数值常数未给，$y$ 固定时不可让 $x\to\infty$ 后仍引用这个范围。交事件可上界于两个边际中较小的一个。[作者原文 p.344](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf#page=7) |
| PROVED · Erdős–Murty，*On the order of $a$ (mod $p$)*，CRM Proc. Lecture Notes 19 (1999), 87–97，Ths. 1–2，作者稿 pp.1–2 | 固定整数 $a>1$，任意正实函数 $\epsilon(x)\to0$，除 $o(x/\log x)$ 个 $p\le x$ 外有 $\operatorname{ord}_p a>p^{1/2+\epsilon(p)}$。固定 $\mathbb Q^\times$ 的有限生成子群 $\Gamma$，rank $d$，除同样数量的素数外，$\lvert \Gamma_p\rvert >p^{d/(d+1)+\epsilon(p)}$。有限个分子分母有坏约化的素数略去。对 $\langle9,25\rangle$ 得到的是 $L_p$ 的 $2/3$ 指数。两个单底数定理的例外集可以取并。密度 1 的结论仍允许所有候选坏素数落在稀疏例外集中。[作者扫描，pp.1–2](https://mrammurty-ai.github.io/erdos-ram.pdf) |
| PROVED · Pappalardi，*J. Number Theory* 57 (1996), 207–222，Lemma 1.2 p.208、证明 pp.208–209 | 原文背景为乘法独立生成元，首节排除完全平方及 $\pm1$。对正生成元 $a_i>1$，rank $d$ 可随 $t$ 变且 $dt^{-1/d}$ 有界，则 $\#\{p:\lvert \Gamma_p\rvert \le t\}\ll (t^{1+1/d}/\log t)\,(2^d/d)\sum_i\log a_i$，原文说明在所述条件下均匀。用 $3,5$ 满足原始条件。$\langle9,25\rangle$ 是循环群 $\langle3,5\rangle$ 的平方像，二者的阶相差因子至多 2。本条在文中追溯为隐含于 C. R. Matthews，*Bull. London Math. Soc.* 14 (1982), 149–154。Matthews 原件仅查到书目，Pappalardi 的陈述和证明已在原页核到。[Pappalardi 期刊原文 p.208](https://papparnta.github.io/pappa/papers/J_Num_Theory_57_1996.pdf#page=2) · [Matthews 出版记录](https://doi.org/10.1112/blms/14.2.149) |
| CONDITIONAL · Kurlberg–Pomerance，*Algebra Number Theory* 7 (2013), 981–999，Th. 2，作者定稿 §1.1 | 假设 GRH，对所涉及的 $K_k=\mathbb Q(\zeta_k,g^{1/k})$ 的 Dedekind zeta functions 使用广义黎曼猜想。取 $g\in\mathbb Q\setminus\{0,\pm1\}$，坏约化的 $p$ 按原文约定令 $\ell_g(p)=1$，其余令 $\ell_g(p)=\operatorname{ord}_pg$。则 $\pi(x)^{-1}\sum_{p\le x}\ell_g(p)=c_gx/2+O(x/(\log x)^{2-4/\log_3 x})$，其中 $c_g=\sum_{k\ge1}(-1)^{\omega(k)}\varphi(k)\operatorname{rad}(k)/(k^2[K_k:\mathbb Q])$。定稿还给出 $g=a/b,\ \lvert a\rvert ,\lvert b\rvert \le x$ 的均匀误差。此为素数上的单底数阶的算术平均。用它推断两个小阶事件独立缺少依据。此处采用定稿，不混用早期预印本的误差项。[作者定稿 Th. 2](https://math.dartmouth.edu/~carlp/arnoldfinal.pdf) · [期刊](https://doi.org/10.2140/ant.2013.7.981) |

**[PROVED] 可直接计算的固定 smoothness 倒数尾界。** 本段给一个无隐常数的补充，避免在 Th. 3 适用范围外外推。固定整数 $g\ge2$，实数 $y\ge2,X>1$、整数 $T\ge1$，令 $C_g=\log g/\log2$。则
$$
\sum_{\substack{p>X,\ p\nmid g\\P^+(\operatorname{ord}_p g)\le y}}\frac1p
\le \frac{C_gT(T+1)}{2X}
+\left(1+\log C_g+\frac4e\right)T^{-1/4}
\prod_{\ell\le y,\ \ell\ {\rm prime}}(1-\ell^{-1/2})^{-1}.
$$
为证这一估计，先按阶分组。阶为 $h$ 的素数至多 $C_gh$ 个，每个形为 $1+kh$，相应 $k$ 两两不同。于是这组的倒数和至多 $(1+\log(C_gh))/h$。对 $h\le T$ 且 $p>X$ 则改用 $C_gh/X$。对 $h>T$ 使用 $\log h\le(4/e)h^{1/4}$（最大化 $\log h/h^{1/4}$）及 $h^{-3/4}\le T^{-1/4}h^{-1/2}$。所有 $y$-smooth 正整数的 $h^{-1/2}$ 之和正是所列有限 Euler product。固定 $y$ 取 $T=\max(1,\lfloor X^{1/4}\rfloor)$ 即得有效趋零。对固定 $y$ 的**同时** smooth 条件取 $g=9,25$ 两个上界的较小者即可，对 inert 素数施加进一步限制只缩小左侧。上述权是 $1/p$，卷宗的 fibre 权、distorted second moment 和固定 $y$ 以外的总尾都不是同一个量。

**[PROVED] 小生成群的另一项显式检验。** 若 $p>X>1,\ p\nmid15$ 且 $|\langle3,5\rangle\bmod p|\le t$，$t\ge1$，令 $D=\lfloor\sqrt t\rfloor$。$3^i5^j$（$0\le i,j\le D$）的 $(D+1)^2>t$ 个值至少两项模 $p$ 相等。消去共同因子后，$p$ 必整除形如下面绝对值的某个正整数
$$
|3^{v_+}5^{w_+}-3^{v_-}5^{w_-}|,\qquad
-D\le v,w\le D,\quad(v,w)\ne(0,0),
$$
其中 $v_\pm=\max(\pm v,0)$。各数因乘法独立性而非零，且不超过 $15^D$。所以这种素数的数目 $\le ((2D+1)^2-1)D\log15/\log X$，倒数和再除以 $X$。这是 Pappalardi 碰撞论证的显式特例。若只有 $H_p\le t$，对原始 $3,5$ 生成群可确保的界是阶 $\le2t^2$。将 $H_p$ 偷换成 $L_p$ 会把这里的强度夸大。

**[PROVED] 两个真实底数的联合阶密度可以精确计算一项。** C. Debry、A. Perucca，*Reductions of algebraic integers*，*J. Number Theory* 167 (2016), 259–283，作者稿 Th. 22 p.9。给定数域 $K$、有限生成 $G\le K^\times$ 和素数 $\ell$，略去坏约化的有限多个素理想。设 $K_{m,n}=K(\zeta_m,\sqrt[n]{G})$，$n\mid m$。则 $\ell$ 与约化群阶互素的素理想自然密度是
$$
\sum_{j=0}^\infty\left([K_{\ell^j,\ell^j}:K]^{-1}-[K_{\ell^{j+1},\ell^j}:K]^{-1}\right).
$$
该式无须 GRH。Perucca–Sgobba，*Unif. Distrib. Theory* 15 (2020), 75–92，§2.1 Th. 6（作者版 p.3），进一步证明对非平凡、有限生成且无挠的 $G\le K^\times$，指定有限个不同素数 $\ell_i$ 及任意 $x_i\ge0$ 后，$v_{\ell_i}(\#G_{\mathfrak p})=x_i$ 对所有 $i$ 成立的素理想密度是严格正的可计算有理数。这里的非平凡条件可由本报告的 rank $\ge1$ 保证。两文的定理陈述和条件已核。[Debry–Perucca 原文 Th. 22](https://arxiv.org/pdf/1312.6620#page=9) · [期刊记录](https://doi.org/10.1016/j.jnt.2016.03.001) · [Perucca–Sgobba 原文 Th. 6](https://orbilu.uni.lu/bitstream/10993/36399/1/PeruccaSgobba2.pdf#page=3)

**[PROVED]** 对任一奇素数 $\ell$，从 $9,25$ 中选出 $r=1$ 或 $2$ 个底数生成 $G$。在全体素数中，以及只在 $p\equiv3\bmod4$ 的素数中分别归一化，都有
$$
\operatorname{dens}\{p:\ell\nmid\#G_p\}
=1-\frac1{\ell-1}+\frac1{\ell^{\,r+1}-1}.
$$
这项代入说明两底数条件可以直接计算。以 $\ell=3$ 为例，在 inert 素数中 $3\nmid h_3(p)$ 与 $3\nmid h_5(p)$ 的两个边际密度均为 $5/8$，同时发生的密度为 $7/13$。若把两个边际相乘会得到 $25/64$。

证明如下。记 $n=\ell^j$，$j\ge1$。取 $F=\mathbb Q(\zeta_n)$ 或 $\mathbb Q(\zeta_{\ell n})$，也允许添入 $i=\sqrt{-1}$。若由所选底数组成的正有理数 $a$ 是 $F$ 中的 $n$ 次幂，因 $\mu_n\subset F$，其实 $a$ 的正实 $n$ 次根也属于 $F$。$F/\mathbb Q$ 是 abelian，因此复共轭与每个自同构交换。该实根的全部共轭均为实数，且均是 $X^n-a$ 的根。奇数 $n$ 保证实根唯一，故此根为有理数。在 3 和 5 处取赋值，因 $\gcd(n,2)=1$，每个所用底数的指数都必须是 $n$ 的倍数。Kummer 次数公式于是给出 $[F(\sqrt[n]{G}):F]=n^r$。此处使用的公式适用于含 $\mu_n$ 的特征零域及 $F^\times/F^{\times n}$ 的有限子群，扩张次数等于该子群的大小。[Milne，*Fields and Galois Theory*，Th. 5.29 p.73](https://ivv5hpp.uni-muenster.de/u/baysm/mtpsf/Milne-FieldTheory.pdf#page=73)

先对全体良素数计密度。$j=0$ 给 $1-1/(\ell-1)$。$j\ge1$ 时，Debry–Perucca 式中两项分别是 $1/(\varphi(n)n^r)$ 和 $1/(\varphi(\ell n)n^r)$，相减得 $\ell^{-(r+1)j}$。这些项对应 $v_\ell(p-1)=j$，且每个底数在 $\mathbb F_p^\times$ 中都是 $n$ 次幂。截去 $j\ge J$ 的部分全在 $p\equiv1\bmod\ell^J$ 内，上密度至多 $1/\varphi(\ell^J)\to0$。几何级数求和即得上式。若附加 $p\equiv1\bmod4$，则要求 Frobenius 也在 $\mathbb Q(i)$ 上恒等。添入 $i$ 使两个 cyclotomic 次数均加倍，因为 $\ell$ 奇，而刚证的 Kummer 次数依然是 $n^r$。每个完全分裂事件的密度因而减半。$j=0$ 同理由模 $4\ell$ 的 CRT 得到。用全体减去 $p\equiv1\bmod4$，其余 $p\equiv3\bmod4$ 的绝对密度也减半，再按这些素数自身归一化便恢复原数值。这里算的是固定一个 $\ell$ 对两个阶的约束。smoothness 同时排除所有超过给定界的素因子，还涉及无穷尾部。[Debry–Perucca，Th. 22 证明的按阶分层与完全分裂判据](https://arxiv.org/pdf/1312.6620#page=9)

**[UNRESOLVED]** 在核到的来源中，没有把以上 gcd 或单素数分布结论转成对所有末级 $\ell$、所有固定 $z_p$ 和 distortion measure 同时有效的加权交矩尾界。

## 7. Q7　两平方和稀疏加数，以及已证的 almost-all 类比

**[PROVED] 猜想的书目身份。** Zhi-Wei Sun，*Restricted sums of four squares*, *Int. J. Number Theory* 15 (2019), 1863–1893，§4，Conj. 4.1(i) 与 Remark 4.1，作者定稿 p.24。命题是每个 $n>1$ 都等于 $x^2+y^2+3^a+5^b$，四个变量都是非负整数。论文把它列为猜想。同页 (ii) 的两个加数为 $\binom{2c}{c},\binom{2d}{d}$，$n>1$。(iii) 为 $2^c,5\cdot2^d$，$n>5$。Remark 对 (i)–(iii) 分别报告算至 $2\cdot10^{10},10^{10},5\cdot10^9$。2022 年 7 月 Sun 在 A303656 和 A303637 的本人署名条目中分别记载 Jiao-Min Lin 将 (i) 验至 $2.4\cdot10^{11}$，以及 (iii) 在 $18836421387$ 失败。条目的作者文字可从检索索引读取，未取得 Lin 的原程序。Sun 2019 年原文与 OEIS 更新分别提供期刊中的猜想和作者后续的数值记录。[Sun 的期刊定稿 p.24](https://arxiv.org/pdf/1701.05868#page=24) · [A303656](https://oeis.org/A303656) · [A303637](https://oeis.org/A303637)

**[UNRESOLVED]** 对 (i) 的 every-$n$ 和 almost-all 两种版本，本次均未核得独立外部证明。

**[FINITE COMPUTATION]** 本次对 $18836421387$ 枚举了使 $2^a+5\cdot2^b\le18836421387$ 的全部 1116 个有序指数对。每一个余数都有一个 $3\bmod4$ 素数，其赋值为奇数。因此这是 (iii) 的真实反例。对 (i) 原文报告的 $2\le n\le2\cdot10^{10}$，逐整数核对结果为 0 个例外。对 (ii) 的 $2\le n\le10^{10}$ 也是 0 个。完整运行结果、(i) 的后续区间及 (iii) 的首例核查见本节及所附程序。上述各有限命题只涉及指定区间。

**[PROVED] 为什么区间核查可以逐点认证。** 对块 $[l,h)$ 中的正整数，先剔除去掉所有 2 因子后的奇部为 $3\bmod4$ 的数，再逐一剔除 $q\equiv3\bmod4,\ q\le\sqrt{h-1}$ 有奇次赋值的数。一个仍有奇次 inert 因子的幸存数，必须有偶数个不同的这种素因子，因为其奇部为 $1\bmod4$。其中至少两个大于 $\sqrt{h-1}$ 将使其积超过 $h-1$。由 two-square theorem，剩下的位恰好表示两平方和值，另添 0。对两个加数集合依次取相应位移的并，即得真实可表示集合。原地位移从大块向小块进行时，正位移所读的较小原始索引尚未被覆盖写入。块内先完整读出再写回。流式版本仅保留较小幂的两个滑动窗口，每一个置位都有实际表示。未置位的整数再用全幂表及两平方判据逐项核实。截断窗口不会把一个有表示的整数宣判为反例。小规模对照使用直接枚举的平方和。

**[PROVED] 已发表的双向密度结论。** Pan–Zhang，*Math. Comp.* 80 (2011), 1849–1864，Th. 1.4（作者版 p.2），证明 $\{b_1^2+b_2^2+2^{j^2}:b_1,b_2,j\in\mathbb N\}$ 有正下密度，还构造了一个奇模数同余类，其中无一整数有该表示。因此它的补集也有正下密度。该文 Ths. 1.1–1.2 对 $p^2+b^2+2^j$ 给出相应的两条结论。后一补集的正下界，不能由包含关系传给放宽平方条件后的集合。[期刊原文，§1](https://www.ams.org/mcom/2011-80-275/S0025-5718-2011-02445-2/S0025-5718-2011-02445-2.pdf)

**[PROVED] 与两平方有关的真正 almost-all 定理。** T. D. Wooley，*Int. Math. Res. Not. IMRN* 2014, no. 20, 5713–5736，Th. 1.2（作者版 p.1）。令 $E(X;Y)$ 计 $X/2<n\le X,\ 4\nmid n,\ n\not\equiv7\bmod8$ 中不能写成三个正平方且最后一个平方的底数 $\le Y$ 的整数。固定 $0<\delta<1/6$，当 $\log X(\log\log X)^2\le Y\le(\log X)^{1+\delta}$ 时，
$$
E(X;Y)\ll_\delta X\,Y^{-1}\log X(\log\log X)^2 .
$$
取 $Y=\log X(\log\log X)^{2+\epsilon}$，每个固定 $\epsilon>0$ 都给例外 $o(X)$。这个小平方可遍历一个连续区间的所有平方。[作者原文，Th. 1.2](https://www.math.purdue.edu/~twooley/publ/microsq.pdf) · [期刊记录](https://academic.oup.com/imrn/article/2014/20/5713/678929)

**[PROVED] 作者定理陈述已核。** Yu-Chen Sun、Lilu Zhao，*The optimal scale in Linnik’s microsquare problem for almost all integers*，arXiv:2609.13894 (2026)，§1 Th. 1.2。若 $\Psi:[1,\infty)\to[1,\infty)$ 满足 $\Psi(n)\to\infty$，则 $1\le n\le X,\ 4\nmid n,\ n\not\equiv7\bmod8$ 中除 $o(X)$ 个外均可写作 $x^2+y^2+z^2$，$x,y,z\in\mathbb Z$ 且 $0<z<\sqrt{\log n}\,\Psi(n)$。这是预印本。此处没有独立复核其解析估计。把 $z$ 的所有连续整值改为预先指定的稀疏指数集合是一个额外限制。[作者原文，§§1–4](https://arxiv.org/abs/2609.13894)

**[PROVED] 最接近的 covering 判据。** Granville–Soundararajan，*A binary additive problem of Erdős and the order of 2 mod $p^2$*, *Ramanujan J.* 2 (1998), 283–298，Conjs. 2–3、Ths. 5–6。置 $\omega(p)=\operatorname{ord}_{p^2}2$。Th. 5 从一组不同奇素数对应的单剩余类 $a_p\bmod\omega(p)$ 覆盖 $\mathbb Z$ 推出正比例的奇数不能写作 squarefree 数加一个 2 的幂。Th. 6 假设存在**同一个** $\delta>0$，使任意此种有限族、任意所选剩余类的覆盖比例均小于 $1-\delta$。在这个假设下，几乎所有奇数都能表示。其 Cor. 2 则无条件证明几乎所有整数都是 squarefree 数加某个 $1^1+\cdots+k^k$。后二者涉及的稀疏集不同。2026 年 Sun–Zhao §6 Th. 6.2 给出了第一个模型的等价刻画。几乎所有奇数能写作 squarefree 数加 2 的幂，当且仅当没有不同奇素数 $p_j$ 与整数 $a_j$ 使这些 $a_j\bmod\omega(p_j)$ 覆盖 $\mathbb Z$。这是与卷宗链最接近的先例。[1998 年作者原文，Cor. 2、Ths. 5–6](https://dms.umontreal.ca/~andrew/PDF/wieferich.pdf) · [Sun–Zhao，§6 Th. 6.2](https://arxiv.org/abs/2609.13894)

**[PROVED] 对该 iff 的独立短证及可移植性检查。** 有覆盖时用 CRT 取奇 $n\equiv2^{a_p}\bmod p^2$，负指数按可逆元处理。每个指数 $k$ 落入某类，故 $p^2\mid n-2^k$，只能得到非 squarefree 的正差。这样排除的奇数在全体奇数中的密度至少 $\prod_{p}p^{-2}>0$。反过来，固定整数 $w\ge3$，设 $M=2\prod_{3\le p\le w}p^2$（积取素数）。对每个奇类 $c\bmod M$，使 $2^k\equiv c\bmod p^2$ 的 $k$ 或为空，或是一个模 $\omega(p)$ 的类。无有限覆盖便可选出一个正 $k_c$ 同时避开它们。周期性保证可以取正。对 $n\equiv c\bmod M$ 且 $n>2^{k_c}$，$n-2^{k_c}$ 是正奇数。若不能 squarefree，则有 $w<p\le\sqrt X$ 且 $p^2\mid n-2^{k_c}$。固定 $c,p$ 时按 CRT 至多有 $X/(Mp^2)+1$ 个。对 $M/2$ 个奇类求和，以奇数个数为分母，让 $X\to\infty$。有限初段及误差 $O(M\sqrt X)$ 都消失。例外上密度至多 $\sum_{p>w}p^{-2}\le\sum_{n>w}n^{-2}\le1/w$，让 $w\to\infty$ 得证。

**[NEGATIVE STRUCTURAL]** 对两平方和，固定 $w$ 后每类只选一个、甚至有限个指数对，会得到有限个零密度平移 $3^a+5^b+S$。其并仍为零密度。故该短证的充分方向无法用每类固定有限多个平移的办法取得 A303656 的 almost-all。这一论证也解释了为什么不能把 Sun–Zhao 的 iff 当作卷宗 P1 的逆命题。

**[CONDITIONAL] 更贴近双底数条件的早期定理。** Granville–Soundararajan 1998，Th. 2 的假设是对每个实数 $x\ge3$，满足 $p^2\mid 2^{p-1}-1$ 的 $p\le x$ 至多 $2\log x/(\log\log x)^2$ 个。结论是不能写为 squarefree 数加 2 的幂的奇数至多 $O(x/\log x)$ 个。其 Cor. 1 的假设是**不存在**同时满足 $p^2\mid 2^{p-1}-1$ 和 $p^2\mid 3^{p-1}-1$ 的素数 $p$。在此条件下，几乎所有与 6 互素的整数都是 squarefree 数加 $2^a3^b$。这是真正以双底数 simultaneous Wieferich 条件为前提的文献先例，幂在这里相乘，主集合是 squarefree 数。[原文，Th. 2、Cor. 1](https://dms.umontreal.ca/~andrew/PDF/wieferich.pdf#page=2)

**[PROVED] 一个 every-sufficiently-large 结果。** G. Lü、H. Sun，*Proc. Amer. Math. Soc.* 137 (2009), 1185–1191，Th. 1.1 p.1186，证明每个充分大的奇数都是一个素数、两个素数平方及 83 个 2 的幂之和。文中将各个幂的指数作为正整数变量，无须互异。G. Lü，*Monatsh. Math.* 187 (2018), 113–123，p.113 原作者摘要，把 83 减至 17。原始出版页已核。额外的素数和独立调节的指数都参与表示。[期刊原文 p.1186](https://www.ams.org/journals/proc/2009-137-04/S0002-9939-08-09603-2/S0002-9939-08-09603-2.pdf#page=2) · [Lü 2018 年期刊原文 p.113](https://link.springer.com/article/10.1007/s00605-017-1104-4)

**[FINITE COMPUTATION]** 对 Sun (iii)，还已重跑 $6\le n\le18836421387$ 的整个区间，唯一例外正好是末端。因此它已独立确认为这一范围的**首例**。对 (ii) 的两平方输入位图 SHA-256 为 75d7ada31065ceb47d2d71dd2dfa894f5eecb9eb7753350a6e1b4e27135268ec。对 (iii) 为 919023c76671dfbab171c767a42a6472d61e0601633c6d9e4a25057816262848。它们用于核对从 0 起至各自终点、按低位在前打包的原始二平方位图。计算代码为 verify_sun_relatives.py 和共享的 verify_sun_range.py。

**[PROVED] 哪一部分与底数无关。** 上述 CRT 估计还有一个定量形式，可以在保持两个真实底数的同时看出替换主集合的效果。令 $U$ 为任意非空的非负整数集，$\mathrm{SF}$ 为正 squarefree 整数集。设 $M_w=\prod_{p\le w}p^2$（$w\ge2$ 为整数），若对每个 $t\in U$ 都有某个 $p\le w$ 使 $c\equiv t\bmod p^2$，就将 $c$ 计入坏类。记坏类在 $M_w$ 个类中所占比例为 $b_w$。则 $E_U=\mathbb N\setminus(\mathrm{SF}+U)$ 的自然密度存在，且
$$
b_w\le d(E_U)\le b_w+\sum_{p>w}p^{-2}\le b_w+1/w.
$$
事实上，这些坏类全在 $E_U$ 中。当 $w$ 增加时它们的周期提升仍是坏类，所以 $b_w$ 单调。对其他每一个类固定一个无小平方因子障碍的 $t_c$。略去不超过 $\max t_c$ 的有限初段。每个剩余例外产生某个 $w<p\le\sqrt X$，满足 $p^2\mid n-t_c$。由 CRT，各 $(c,p)$ 对的贡献至多 $X/(M_wp^2)+1$，和至多 $X\sum_{p>w}p^{-2}+M_w\sqrt X$。先令 $X\to\infty$ 再令 $w\to\infty$ 即得密度，若没有好类则结论直接成立。特别地可以原样取 $U=\{3^{c_1+2u}+5^{c_2+2v}:u,v\ge0\}$，或放开这两个奇偶限制。此式给的是 squarefree 主集合的精确逼近及其“没有有限障碍”等价刻画。对两平方和，$p\equiv3\bmod4$ 的奇赋值障碍具有局部密度 $(1-1/p)\sum_{j\ge0}p^{-2j-1}=1/(p+1)$。本段是 S3 的比较推论，没有为 A303656 的例外密度提供新的数值界。

**[PROVED] 与 Sun 的另一四平方猜想直接相关的 every-$n$ 定理。** S. Banerjee，*J. Number Theory* 256 (2024), 253–289，作者稿 Th. 1.4 p.2 给出每个自然数 $m$ 都可写为
$$
x^2+y^2+(2^a3^b z_1)^2+(2^c5^d z_2)^2 .
$$
$x,y,a,b,c,d$ 均为非负整数，每个 $z_i$ 可为零或含至多 369 个素因子，按重数计。论文的 §§5–6 专证此条。该式保留了两个不同的奇素底数，额外的 $z_1,z_2$ 以及分别平方都在原假设之内。作者的出版物列表也将这份作者稿列为期刊论文的对应版本。[作者原文，Th. 1.4](https://arxiv.org/pdf/2202.04057#page=2) · [作者出版目录](https://sites.google.com/site/soumyarupbanerjee190490/publications)

**[NEGATIVE STRUCTURAL] 三平方表示数在 $4^k$ 上的检验。** 同文作者稿 Th. 1.1 p.2 把 $m=x^2+y^2+(2^az)^2$ 的存在与一个表示数下界并列，$z$ 含至多 118 个素因子。She–Yu-Chen Sun–Zhou，arXiv:2606.04744v1 (2026)，Th. 1.3 p.2，对所有充分大且非 $4^s(8t+7)$ 的 $m$ 印出 $z$ 为 $P_{18}$、$x,y,a,z\ge0$ 的同形表示，并称其数目对每个 $\varepsilon>0$ 为 $\gg m^{1/2-\varepsilon}$。两份作者原文中**计数结论所写的全范围**均可直接检验。取 $m=4^k$。三个平方之和是 4 的倍数时，三个底数必全偶，因为平方模 4 仅为 0、1。反复除以 4 后得到三个平方之和为 1。因 $z>0$ 是 $P_{18}$，只能有 $x=y=0,\ 2^az=2^k$。故 $z=2^s$，$0\le s\le\min(k,18)$，恰有 $\min(k,18)+1$ 个非负四元组。原文允许 $1$ 有零个素因子。即使采用带符号的 $P_{118}$ 版本，四元组也至多 $2(118+1)$ 个。取 $\varepsilon=1/4$，两篇所印的下界（第一篇还除以 $\log m$）都沿这列整数趋于无穷，与此常数上界矛盾。原稿 §1 的 $r_3(m)$ 未作 4-adic 归一化，也可在 $m=4^k$ 上同样看出问题。这个反证精确针对表示数，存在性在这列上成立，也没有牵涉两文的其他定理。Banerjee 期刊的最终排版是否更改了此句未核实。[Banerjee 作者稿，Th. 1.1](https://arxiv.org/pdf/2202.04057#page=2) · [She–Sun–Zhou 作者稿，Th. 1.3](https://arxiv.org/pdf/2606.04744v1#page=2) · [本次可读的原稿镜像，p.2](https://arxiv.cnoctave.top/pdf/2606.04744#page=2)

**[PROVED]** 对任意 $R\ge0$，令 $A_R(m)$ 表示能写成 $x^2+y^2+(2^az)^2$，其中 $x,y,a\ge0,\ z\ge1,\ \Omega(z)\le R$。则 $A_R(4m)\iff A_R(m)$。正向将三个偶坐标减半。$a>0$ 时取 $a-1$，$a=0$ 时 $z$ 必偶，取 $z/2$。反向把 $x,y$ 倍增，$a$ 增 1。因此这项存在性若对所有充分大的 admissible $m$ 成立，便自动对每个正 admissible $m$ 成立。有关表示数的增长估计如需处理任意 $v_2(m)$，必须分别控制去掉 4 的所有幂所得的整数。本段只作原始命题的范围核查。

**[FINITE COMPUTATION] 两个需要大幂的实际表示。** 后半区间用的短窗口只含 $3^a\le2^{26}$、$5^b\le2^{26}$。其中有两处已用独立试除和整数平方根恢复出下列精确表示：
$$
106327346978=70584^2+317964^2+3^0+5^{12},\qquad
175696408586=85233^2+410247^2+3^{17}+5^5.
$$
对这两个目标逐个检查窗口内的 $17\cdot12=204$ 个有序指数对，每个余数都有奇赋值的 $3\bmod4$ 素因子。故这些大幂确实对该窗口遗漏的整数有用。代码 verify_lin_witness.py 重跑对应区间、打印四元组、核实每个余数的素数与精确赋值。另用完整素数表的试除，与位图和单点回查两种实现交叉检查了 131 个高区间余数，包含接近 $240000000000$ 的端点。命令和日志在附件内。

**[FINITE COMPUTATION] A303656 的完整复算终点。** $[2,20000000000]$ 的原地位图得到 0 个例外，逐字节记录的二平方输入 SHA-256 为 <code>a33c9ddcabc867f91552f7c850af6990cc4fc61b793251579dc13e05deed6613</code>。不重叠的后半区间 $[20000000001,240000000000]$ 用滑动窗口逐点检查，长幂回查恰好发生两次，就是上面两个整数。最终记录为 0 个例外，首例为空，回查 2 次。两个区间合计覆盖 **239999999999 个整数**。这独立重现了 OEIS 所载 Lin 的上界。整个证据对指定闭区间有效。

## 8. Q8　odd covering、minimum modulus 与指标重复数

**[UNRESOLVED]** Erdős–Selfridge 问是否存在有限多个、模数互异、均为大于 1 的奇数的同余类覆盖 $\mathbb Z$。截至冻结日，核到的独立发表结果给出必要条件或排除限制族，未找到被独立确认的完全解答。下面的 $D$ 表示这组模数，$Q=\operatorname{lcm}(D)$，$m=\min D$。要求每个 modulus 大于 1。一个 modulus 对应一个同余类称为 distinct，不同素数标签可以有相同 modulus。

| 标签与来源 | 已核到的范围和结论 |
|---|---|
| PROVED · Hough，*Ann. of Math.* 181 (2015), 361–382，Th. 1。Hough–Nielsen，*Duke Math. J.* 168 (2019), 3261–3295，Th. 1，作者稿 p.1 | 任意有限 distinct cover 满足 $m\le10^{16}$。后者证明至少有一个 modulus 被 2 或 3 整除。若全部为奇数，必有 $3\mid Q$。[Hough 原文](https://annals.math.princeton.edu/2015/181-1/p06) · [Hough–Nielsen 原文](https://arxiv.org/abs/1703.02133) |
| PROVED · BBMST，*Invent. Math.* 228 (2022), 377–414，Th. 1.4、8.1。*Algebra Number Theory* 15 (2021), 609–626，Th. 1.1 | 任意 distinct cover 满足 $2\mid Q$、$9\mid Q$、$15\mid Q$ 三者至少一个。另有 $m\le616000$。要断言后两项至少一个必须先知道 $Q$ 为奇数。2021 年结果排除了**全为奇数且 squarefree** 的 distinct moduli。[Invent. 作者原文](https://arxiv.org/pdf/1811.03547) · [ANT 作者原文](https://arxiv.org/abs/1901.11465) |
| PROVED · Klein–Koukoulopoulos–Lemieux，*Int. J. Number Theory* 20 (2024), 471–479，Th. 3，作者版 §2 | 对 index multiplicity 至多 $s\ge1$ 的有限覆盖，存在绝对常数 $C>0$ 使最小 modulus 至多 $\exp(C\log^2(s+1)/\log\log(s+2))$。每个大小的 modulus 可独立重复至多 $s$ 次。该处未给数值 $C$。[作者原文 Th. 3](https://dms.umontreal.ca/~koukoulo/documents/publications/covering-systems.pdf) |
| PROVED · Cummings–Filaseta–Trifonov，*Acta Math. Hungar.* 175 (2025), 1–25，Th. 1.1，作者版 §1 | 有限 distinct cover，若各 modulus 均 squarefree，则 $m\le118$。允许偶数。[作者原文](https://arxiv.org/abs/2211.08548) |
| PROVED · Bispels–Cohen–Harrington–Lowrance–Pontes–Schaumann–Wong，*Discrete Math.* 349 (2026), 115013，Ths. 2.4–2.5，期刊 PDF pp.4–5 | 每个素数 $p\ge17$ 都存在奇 moduli 覆盖，各 modulus 互异，唯一例外是 $p$ 恰用 $p-5$ 次，并可不使用 $p^2$ 为 modulus。另有奇覆盖仅 9 用三次，其余互异且大于 1。若 $t_d$ 是指定 $d$ 的最小所需次数，这给 $t_p\le p-5,\ t_9\le3$。上界没有证明最优。[期刊原文](https://faculty.kutztown.edu/wong/DM349%282026%29.pdf) |
| PROVED · 已核作者陈述 · Dai–Li–Li–Yi，arXiv:2611.15110 (2026)，Ths. 1.1–1.3，pp.1–2 | 对奇 distinct cover，$45\mid Q$ 且 $m\le9$。对任意 distinct cover，$m<14000$。对 squarefree distinct cover，$m\le7$。Remark 1.4 把 13278 和 6 放在进一步计算的说明中，本报告不用它们作定理。未核得独立期刊评审，也未重放原论文的全部大型计算。[作者稿](https://arxiv.org/abs/2611.15110) |
| PROVED · 已核作者陈述 · Mian–Siddique，arXiv:2607.25628 (2026)，§4.4 Th. 4.4、§4.5、Appendix A | 在 odd、distinct、moduli $>1$ 前提下 $Q>10000$。作者提供 Lean 4 形式化并报告 kernel check，最终声明为 odd_covering_lcm_gt_10000。本次重新实现其有限命题，没有调取作者 Lean 环境来代称独立 kernel replay。[作者原文](https://arxiv.org/abs/2607.25628) |
| PROVED · 已核作者陈述 · M. Schroeder，*Nine Prime Divisors in Odd Distinct Covering Systems*, Zenodo v1.0.1 (2026-09)，Th. 1.1、Cors. 1.2–1.3，pp.1–2 | 假设为有限、奇、互异的大于 1 的模数，全体的 lcm 为 $Q$，素数幂高度任意。作者陈述 $\omega(Q)\ge9$ 及 $Q\ge9704539845$，并提供关联 Lean 材料。核验的是原稿定理、版本及作者所述验证范围。该工作是作者存档预印本，这里没有独立重放，也没有把它用作 (N) 的输入。[作者原稿](https://michaelschroeder.ai/research/NinePrimeSupport/nine_prime_support_zenodo_v1.0.1.pdf) · [作者版本说明](https://michaelschroeder.ai/research/NinePrimeSupport/companion) |

**[PROVED] 与 $10^4$ 的历史比较。** McNew–Setty，*On the densities of covering numbers and abundant numbers*, *Math. Comp.*，2026-06-22 电子发表，DOI 10.1090/mcom/4209，§7 与 Table 2。若一个 covering 的 distinct moduli $>1$ 全整除 $N$，则 $N$ 是 covering number。primitive 指其真因子都不是。作者在 $10^6$ 以内列出了 primitive covering numbers 和一个未定候选 $773500$。表内所有数均为偶数，候选也为偶数。任何奇 covering number 的最小 covering divisor 都应为奇 primitive covering number，故按论文的表可排除 $Q\le10^6$ 的奇覆盖。Mian–Siddique 的特点是较小范围的 kernel-checked 证明。下面提供独立的整数证书，无需整数规划求解器。[作者稿，§7、Table 2](https://www.nathanmcnew.com/covering.pdf) · [期刊记录](https://doi.org/10.1090/mcom/4209)

**[PROVED] 本次有限核验的证书。** 固定奇 $N$，只需要考虑每个 $d\mid N,d>1$ 至多选一个类的最宽松情形。若 $\sigma(N)<2N$，则最多可盖 $\sum_{d>1,d\mid N}N/d=\sigma(N)-N<N$ 个点。其次，对每个 $p\mid N$，先移去所选模 $p$ 类，若未选则任意移去一类。CRT 保留 $U=N\prod_{p\mid N}(1-1/p)$ 点。其余每个 $d$ 在全周期也至多盖 $N/d$ 点。若 $\sigma(N)-N-\sum_{p\mid N}N/p<U$，仍不能全覆盖。

**[PROVED]** 再令 $p^{e_p}=q_p\Vert N$，$s_p=(q_p-1)/(p-1)$，$r_p=q_p-s_p$。从第 $p$ 个 CRT 坐标中移去所有已选 pure prime-power classes，至少有 $r_p$ 个坐标值留下，因为每个模 $p^j$ 类至多占 $q_p/p^j$ 个值。从中任选恰 $r_p$ 个构成积集，大小 $V=\prod_p r_p$。若 mixed divisor $d$ 占用支集 $I$，其类在积集内至多占 $\prod_{p\in I}(q_p/p^{v_p(d)})\,\prod_{p\notin I}r_p$ 个点。对 mixed $d$ 相加，恰为各个上界之和
$$
\prod_p(r_p+s_p)-V-\sum_p s_p V/r_p
=N-V-\sum_p s_p V/r_p.
$$
此数若 $<V$，系统一定留有点。剔除标准的充分性对任意选择的剩余类成立。这一判据对任意幂高也给出结论。设 $a_p=s_p/r_p<1/(p-2)$，末判据相当于 $\prod_p(1+a_p)-1-\sum_p a_p<1$。左侧是次数至少 2 的非负对称多项式。至多四个奇素因子时用 $3,5,7,11$ 代入上界，所得恰为 $41/45<1$，对任意幂高都排除覆盖。此四素因子结论也见 I. Hackmon 2026 年自存稿 Th. 3、Cor. 6。这里的依据是本段完整证明。它比上表较深的九素因子主张弱得多。[Hackmon 原稿 p.2](https://mail.vixra.org/pdf/2604.0035v1.pdf#page=2)

**[FINITE COMPUTATION]** 程序 verify_lit.py 以最小素因子筛遍历 $1\le N\le10^4$ 的全部 5000 个奇数，按前述三个判据顺序分别排除 4977、23、0 个。遍历 $1\le N\le10^6$ 全部 500000 个奇数，分别排除 498004、1698、298 个，均无余项。这里没有枚举所有剩余类分配。对每个 $N$ 都用对任意分配成立的严格不等式排除。所用整数全部精确。

**[UNRESOLVED] 对卷宗的含义。** 固定一行时，活跃的 $p$ 贡献一个模 $h_5(p)$ 的类。不同 $p$ 的 $h_5(p)$ 可以相同。某行不可覆盖本可产生二维共同避点，但声称“任意行不能覆盖”会与冻结卷宗 §2.5 的单行实例冲突。已有 odd/distinct minimum-modulus 定理不能处理被允许的重复、一行与另一行间的固定目标相容性，或在所有 $p$ 上同时选同一行列。§3 的五素数例子甚至在变化底数的模型中逐点实现了这样的二维覆盖。

**[PROVED]** Harrington–Yewen Sun–Wong，*Discrete Math.* 345 (2022), 112936，Th. 4.1（作者版 p.10），构造了全为大于 1 的奇 moduli 的覆盖，仅 7 重复且恰用四次。它给 $t_7\le4$。限制每个 modulus 的素因子数另有结果。Schroeder，*Noncoverage for Distinct Odd Moduli with at Most Three Prime Divisors*，2026-09-15 修订的作者预印本，Th. 1.1 p.1，声称有限 distinct 奇 moduli $d>1$ 若**逐个**满足 $\omega(d)\le3$，即不能覆盖。$\omega(Q)$、所有幂高和剩余类均不受限。前者已见期刊，后者核到作者原文，未重放其形式化材料。[Harrington–Sun–Wong 作者原文](https://arxiv.org/pdf/2104.00602#page=10) · [Schroeder 原文 Th. 1.1](https://michaelschroeder.ai/research/ThreePrimeDivisors/three_prime_factors_per_modulus.pdf)

**[PROVED] 2026 年 11 月的补充与一处可直接检验的勘误。** A. Gokalp，Zenodo v1，2026-11-27，DOI 10.5281/zenodo.24587641，作者原始摘要 (i)–(v)。作者报告奇 distinct cover 必有 $Q\ge11486475$，且 $Q<10^8$ 时只剩 11 个全部被 315 整除的候选。另报告在 Dai 等的 distortion 框架内有 $315\mid Q$ 或 $2025\mid Q$ 或 $3375\mid Q$。已核作者写出的范围，未从该入口读到 v1 的正文或作者的 616.7 MB 核验包。这几句话记录作者报告的结论。下文独立重算其中的有限范围。[作者 v1 摘要 (i)–(v)](https://zenodo.org/records/24587641)

**[NEGATIVE STRUCTURAL]** Gokalp 指出 McNew–Setty §4.2 Lemma 4.10 的任意 multiset 表述缺条件。以下为 S3 的小反例。模 2 取它的全部两个类，再任取一个模 4 类。模 3 取它的全部三个类，再任取一个模 9 类。整系覆盖率为 1。原引理的交错和只取 pairwise coprime 子族，所以它给出的覆盖率上界为
$$
1-\left(1-\frac22-\frac14\right)
  \left(1-\frac33-\frac19\right)=\frac{35}{36}<1.
$$
各同余类都可以互异，引理原文明确准许 moduli 重复。仅用奇数的版本在模 3 和模 5 各取全部类，再任取模 9、模 25 各一类，右端为 $224/225$。这就足以反驳无条件的 Lemma 4.10。它不反驳该文 §7 每一项数值，也不涉及卷宗的冻结引理。以下有限证书不调用这一引理。[McNew–Setty 原文，§4.2 Lemma 4.10，作者稿 p.10](https://www.nathanmcnew.com/covering.pdf#page=10) · [Gokalp 原始摘要 (iv)](https://zenodo.org/records/24587641)

**[PROVED] 验证有限范围所用的 clique Shearer 判据。** 写 $Q=\prod_{i=1}^k q_i$，$q_i=p_i^{e_i}$，$s_i=(q_i-1)/(p_i-1)$。对非空支集 $U\subseteq[k]$，合并所有模数的素支集恰为 $U$ 的事件为 $A_U$。在均匀 CRT 空间中，该事件仅依赖 $U$，且由 union bound 有 $\Pr(A_U)\le w_U=\prod_{i\in U}s_i/q_i$。因为对给定 $p_i$，各可能正指数的 reciprocal mass 为 $\sum_{j=1}^{e_i}p_i^{-j}=s_i/q_i$。令 $D(\varnothing)=1$，对非空 $S$ 取 $i=\min S$，递推
$$
D(S)=q_iD(S\setminus\{i\})-
  \sum_{i\in U\subseteq S}\left(\prod_{j\in U}s_j\right)D(S\setminus U).
$$
若**每个** $D(S)>0$，所有模数类至少留出 $D([k])$ 个未覆盖整数剩余类。为证，写 $\rho(S)=D(S)/\prod_{j\in S}q_j$。它等于对支集在 $S$ 中、两两不交的所有非空块族，给每块权 $-w_U$ 的乘积求和，包含空族的 1。按“没有块含 $i$”或“唯一含 $i$ 的块为 $U$”分组即得上述递推，所以 $i$ 可任选。设 $P(S)$ 为躲开所有 $U\subseteq S$ 的事件的概率。用 induction 证 $P(S)/P(S-i)\ge\rho(S)/\rho(S-i)$。令 $T=S-i$。新增的坏质量至多为 $\sum_{i\in U\subseteq S}w_U P(S\setminus U)$，因为 $A_U$ 与只依赖 $S\setminus U$ 的所有事件联合独立。沿 $S\setminus U$ 到 $T$ 的链乘归纳假设，得 $P(S\setminus U)/P(T)\le\rho(S\setminus U)/\rho(T)$。代回即得所需不等式，正性也保证每次除数非零。由空集起乘至全支集并乘以 $Q$ 得证。这正是 Hough–Nielsen Appendix C 的 clique Shearer 原理在 divisor families 上的有界权重版本。用整张表的正性绕开了上述错误的无条件容斥。[Hough–Nielsen 作者原文，Appendix C，Theorem C.1，pp.30–32](https://www.math.stonybrook.edu/~rdhough/covering_restricted.pdf#page=31)

**[FINITE COMPUTATION]** 用 <code>python verify_odd_shearer.py</code> 检查 $Q\le10^8$ 的全部 50000000 个奇数。前述三个容量判据依次排除 49794634、174914、30374 个，还剩 78 个。对这 78 个逐个检查所有支集的 $D(S)$，67 个由严格正性排除。特别对 $6891885$，完整支集的证书保证至少留下 112557 点。余下 11 个正好是
$$
11486475,\ 34459425,\ 38513475,\ 43648605,\ 46621575,\ 57432375,\
64189125,\ 70945875,\ 77702625,\ 80405325,\ 89864775.
$$
它们全是 315 的倍数。于是重现了 Gokalp v1 摘要 (i)、(ii) 的数学结论，使用本节给出的独立递推与程序；未重放其发布的核验包。这里的 11 个是判据剩余的候选。它们中的任一个是否真有覆盖，都不能从测试未通过推出。

## 9. 定位结论与 Lane A 的三个可用工具

**[UNRESOLVED] (i) 经典问题的身份。** 给定 $c=(c_1,c_2)\in\{0,1\}^2$、有限个不同的 $p>3,\ p\equiv3\bmod4$，以及逐素数固定的 $z_p\in\mathbb F_p$。令 $h_3(p)=\operatorname{ord}_p9,\ h_5(p)=\operatorname{ord}_p25$，$N_i=\operatorname{lcm}_{p\in T}h_i(p)$。卷宗的 (N) 问是否总存在**同一个** $(u,v)\in\mathbb Z/N_3\times\mathbb Z/N_5$ 使
$$
3^{c_1}9^u+5^{c_2}25^v\not\equiv z_p\pmod p\qquad\text{对每个 }p\in T .
$$
这是一个有明确经典先例的具体问题。本次未核得把这一固定底数、固定奇偶类的断言或一个显然等价的断言命名、提出为文献中的既有开放问题的原文。Erdős p.96 把两个指数和固定素数放在同一问题中，却使用同一底数 2。GP 涉及两个不同底数，但差式在离散对数中变为齐次同余。Granville–Soundararajan / Sun–Zhao 则由一个指数和模 $p^2$ 的阶产生 coset。三处的量词和算术局部对象均能指出具体差异。[Erdős p.96](https://users.renyi.hu/~p_erdos/1980-03.pdf#page=8) · [GP §1](https://arxiv.org/pdf/2601.10296v2) · [Sun–Zhao §6](https://arxiv.org/abs/2609.13894)

**[UNRESOLVED] (ii) 已知定理的蕴涵。** 在本报告核过的定理中，没有一项推出或反驳 (N)。§3 的五素数覆盖给出改换底数后的正例，说明光靠不同底数、inert 素数、固定非零目标及奇数周期不能推出一般非覆盖。§7 的 iff 依赖平方自由条件的可和大素数尾。§8 的结果限制一维 congruence classes 的 indices 或 multiplicities。对 (N) 缺少的是同一固定目标族在实际两维指数网格上的共同避点。有限整数区间有表示，甚至若将来由其他途径证明几乎处处有表示，均不会由已核的冻结箭头自动倒推出 (N)。

**[CONDITIONAL] 卷宗内的传递，保留其审查状态。** 条件为冻结卷宗中的 P1 **正向**、A2 和 V 均正确，并且 (N) 成立。则 P1 给 LP，A2 给 POS，V 给 $E(X)=o(X)$，其中 $E(X)$ 计 $2\le n\le X$ 的未表示整数。所用的 P1、A2、V 只有冻结的 AI 推导及 AI 审查状态。无需添加 C21。单个 parity class 的普通覆盖是否构成 pretend zero 不能在这里反推。该链只给 almost-all，不能据此推出每个 $n>1$。依据为冻结输入 01_PROBLEM_DOSSIER §§1.2、2.2–2.4，版本见卡片。

| 标签 | (iii) 直接可用的工具 | 套用时仍需满足的条件 |
|---|---|---|
| PROVED | **BBMST Def. 3.1、Lemma 3.2 的抽象判据**。各轮真实坏集 $B_k$ 仅依赖已揭示坐标。用 §4 给出的适应性质量及同一 $0<\delta\le1/2$，若 $\sum_k\mathbb E_{P_{k-1}}[\alpha_k^2]<4\delta(1-\delta)$，则必留共同避点。 | “好点”由实际条件覆盖率及同一组 $z_p$ 定义。测度可依赖选定的目标。双曲线/多项式的整块点数不能代替这个二阶矩。卷宗的 Proposition H 针对固定测度。 |
| PROVED | **Corvaja–Zannier Th. 2 的异阶 coset 界**。$u,v\ne0,\ G,G'\le\mathbb F_p^\times,\ r=\#G,\ s=\#G',\ z\ne0$ 时，$\#\{(x,y)\in uG\times vG':x+y=z\}\le\min\{r,s,\max(3(2rs)^{1/3},12rs/p)\}$。 | 对每一个真实 coset block 分别使用。零目标交非空时准确值为 $\gcd(r,s)$。任意高位投影、lift section 和不同素数的联合事件没有这个估计。 |
| PROVED | **Pomerance–Shparlinski Th. 3 与 §6 的定 $y$ 补充。** $u=\log x/\log y$。$\exp(\sqrt{\log x\log\log x})\le y\le x$ 时，单底数 smooth-order 素数计数 $\ll_g\pi(x)u\rho(u/2)/\log(2u)$。对 $9,25$ 的同时条件取边际上界的较小者。固定 $y$ 时，§6 另给带具体 Euler product 和常数的 $1/p$ 尾界。 | 第一个式子约束 $y$ 随 $x$ 的范围，第二个式子约束倒数质量。二者均未估计 distortion 下的共同轨迹或总 fibre 权。 |

**[UNRESOLVED]** 就本轮 LIT 而言，文献定位和三个可用工具已有可核交付。原作核验仍有 §10 的缺口。给 (N) 排除一切有限覆盖或找到一个真反例的数学任务继续开放。

## 10. 未核实清单、审查状态与复算边界

| 标签 | 具体缺口 | 本报告实际可据以判断的内容 |
|---|---|---|
| UNRESOLVED · UNVERIFIED 原件 | García–Voloch 1988，*J. Number Theory* 30, 345–356，DOI 10.1016/0022-314X(88)90007-8。未取得原始全文核对 Cor. 1 的原排版和全部约定。 | 已核原作者书目、Mattarei 的精确重述、Vyugin–Shkredov 的 subgroup 版本。§5 对不同子群的推论直接用 Corvaja–Zannier 的定理原文。 |
| UNRESOLVED · UNVERIFIED 原件 | C. R. Matthews 1982，*Bull. London Math. Soc.* 14, 149–154，全文入口返回出版摘要页。未独立核到 1982 原件中的定理编号、常数或效性。 | Pappalardi 1996 Lemma 1.2 的原页及证明已核。§6 写出的 rank-two 有限上界有完整独立证明。 |
| UNRESOLVED · UNVERIFIED 原件 | Bugeaud–Corvaja–Zannier 2003，*Math. Z.* 243, 79–84。出版社返回订阅预览，作者链接的原始稿未能读出。 | 已核 Corvaja 的原作者讲义和 Corvaja–Zannier 的 S-unit 论文正文。同指数、异指数的指数上界由后者推出。 |
| UNRESOLVED · UNVERIFIED 首刊 | Mit’kin 2003，*Chebyshevskii Sbornik* 4(4), 94–102。查到书目与后来的引用，未核到其俄文首刊 Th. 2 全文。 | §5 的成批 coset 界使用两篇已打开论文中的明确引理与范围，不宣称复核了首刊证明。 |
| UNRESOLVED · 限于原始摘要或特定版本 | Xu–Chen 与 Chen 的 2026 年期刊下界、Kong 2026、Lü 2018 核到了出版摘要。Banerjee 的表示数反证针对作者稿，未取得期刊终稿相应页。Gokalp v1 核到了作者摘要，后继版本的日期、正文及其声称的 kernel-checked 界未能验证。 | §1、§2、§7、§8 的独立证明或小证书逐一注明。Gokalp v1 的 11 项候选表在本次独立重算。其余自存稿的 Lean 核验均仅依作者报告。 |
| UNRESOLVED · UNVERIFIED 完整解决 | 有作者在 2026 年 Zenodo 存档中主张完全解决 odd covering。看到了作者存档，没有核得独立审查或经重放的完整证明。 | §8 将一般问题保留为未决。该主张没有作为任何 PROVED 条目的输入。[作者存档](https://zenodo.org/records/18440762) |
| UNRESOLVED · 独立评审未核得 | 2026 年的 Ding–Sun–Zhao、Granville–Pappalardi、Cremona–Koymans、Sun–Zhao、Duan 等、Dai 等、Mian–Siddique，以及 Schroeder、Hackmon、She–Sun–Zhou 的作者稿。 | 对各自列出的定理文字、页或节做了核验。作者提及 Lean 核查时，区分作者报告、独立 Python 有限证书及同行评审。没有核实到评审的定理从未用来给 (N) 判定真伪。 |
| UNRESOLVED · 检索及数值的界限 | OEIS 某些直接打开请求被拒绝。使用可读的原条目索引摘录。没有取得 Lin 的原算法，也没有穷尽未来论文、未索引文献，或把既有渐近定理的无数值隐常数转化为数字。 | §1、§2、§3、§7、§8 的具体复算附独立源代码及日志。二平方判据、CRT 计数与字节边界均给了交叉对照。 |

**[UNRESOLVED]** 本报告属于 L / Q1–Q8 / LIT。附带的新证明和复算是本次候选证据。卷宗没有记载 human referee。可读到一篇论文的原文、作者报告程序通过、形式化文件经过本次独立重放、以及结果经过期刊评审，是四种不同的证据。三篇较早原件、一篇俄文首刊及限于作者摘要或特定版本的核验均逐项列出。

**[FINITE COMPUTATION] 平台时间与复查范围。** 平台 UTC 时钟从 2026-12-07 05:20:53 的研究起点到 06:54:36 的终点核验，经过 **93 分 43 秒**。这段实时时间包括阅读与核对原作、推导、编写证书、执行和检查数值结果。后半区间计算自己的单调时钟为 4052.8 秒。各项工作有重叠，没有叠加计算时间，也没有将实时时间解释为可审计的纯模型思考时长。平台可以保存程序和日志，不能认证人为评审或纯推理时间。部分原文的访问限制见上表。本报告没有发现 P00 第 7 条所列冻结结果的错误。

=== RESULT CARD ===
Claim ID: W4-R01-S3
Lane / sub-task / target: L / Q1–Q8 / LIT
Headline (one sentence): (N) 未获文献定论，同底数的两个相邻问题有可复算的有限支集障碍，而改变底数后存在五个 inert 素数的完整二维覆盖。
Claim type: MEMO
Polarity: NEUTRAL
Exact statement(s): S3 候选推论：固定整数 u，若每对正指数 a,b 都有奇素数 p∈T 整除 u−2^a−2^b，则 |T|≥8。若 M 中至多 11 个不同素数 p≡3 mod 4 满足 p²∣M，则每个模 M 类中有正下密度的两平方加恰好两个 2 的幂的整数。对 A=561229、B=3061937、Z=21241、D=11878363，所有非负 m,n 均有 gcd(Z−A^m−B^n,D)>1。
Hypotheses / conditions (verbatim): (N) 的量词为 ∀c∈{0,1}² ∀有限不同素数集 T⊂{p>3:p≡3 mod 4} ∀(z_p∈F_p) ∃(u,v)∈Z/N3×Z/N5 ∀p∈T：3^{c1}9^u+5^{c2}25^v≢z_p mod p。N3=lcm ord_p 9，N5=lcm ord_p 25。Q1 的 T 是有限不同奇素数集。Q2 的 M 是任意正整数，计下密度时按全体正整数归一。
Depends on (repo results with commit, earlier claim IDs, external theorems with exact references): ACP 4548059e32dbbec29cc6bf597bea3591698a380c；Wave 3 b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa 的 P1 正向、A2、V 仅用于条件链；此前无 Wave 4 claim。Chen arXiv:2312.04120v3 §4 Lemma 4.3；Pintz–Ruzsa, Acta Arith. 109 (2003), Lemmas 3、10；BBMST, Acta Math. Hungar. 161 (2020), Def. 3.1、Lemma 3.2；Corvaja–Zannier, JEMS 15 (2013), Th. 2；Pomerance–Shparlinski, ANTS V (2002), Th. 3；Hough–Nielsen, Duke Math. J. 168 (2019), Appendix C, Th. C.1。
Proof location (section numbers of this report): §§1–2 给同底数必要条件及等差数列证明，§3 给五素数构造，§§4–6 说明工具范围，§§7–8 给类比、反例和有限证书，§9 给定位，§10 列未核实项。
Most fragile step: §2 必须先取得同一指数同时避开所有相关 inert 素数，再用固定 D 吸收允许的素因子；重数上界按 Pintz–Ruzsa 的 sieve 函数逐项比较。§4–5 的整块估计也不能替代真实条件 fibre 的联合矩。
Numerical checks done (what, code location, result): 随附 W4-R01-S3-verify.zip 含 9 份 Python 源码与运行日志。Q1 行分类 187 个前缀；Q2 inert 行 39775 个前缀、无覆盖，且 [2,2^36] 有 123494 个例外；Q3 的 3×3 表全覆盖；Q7 的 A303656 在 [2,240000000000] 无例外，Sun (iii) 首例 18836421387；Q8 全部 50000000 个奇 Q≤10^8 经独立判据只剩 11 个候选。
What this does NOT show: 未证明或推翻 (N)、A303656 的 every-n 或 almost-all，也未决定 Q1、Q2 的两幂例外密度。改换底数的覆盖不能用作 (N) 的反例，有限复算不能确立渐近结论。
Inputs still missing for the target: §10 所列四份早期原始全文及部分新稿的独立评审仍有缺口。若要解 (N)，尚缺适用于真实底数、同一组固定目标、所有素数的共同避点定理或完整反例。
Suggested target status: PARTIAL
Proposed next sub-task (at most 3 lines): 在 LIT 内补核 §10 的早期原件，并独立审阅 §§1–2 的阶覆盖穷尽及其等差数列推论。
=== END CARD ===
