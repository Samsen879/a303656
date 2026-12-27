# 文献核对与 (S) 的证据边界

## 1. 结论与来源范围

**UNRESOLVED。** 需要的是在指定的无平方因子阶集上，把**两个固定整数底数的共同本原素因子**按每颗一次计数。就下列可核范围，未找到无条件推出 [算术命题 (S)](ARITHMETIC.md) 的平均定理，也未找到 [MSS₉](CONDITIONAL.md) 的证明。这里没有作穷尽性或首创性声明。

2026-12-27 检索了仓库中的引用、作者在 GitHub 存放的论文、公开 arXiv 原 TeX 与文献索引。主要检索线索为两底数 power gcd、S-unit height、blowup、multiplicative order、cyclotomic prime divisors、binary recurrence、Lucas sequences 及作者、题名、猜想号。当前环境未提供通用 web 检索。个别 PDF 只有 LFS 指针，访问限制已记 [LOG](LOG.md)。下面“已核”指核过指定版本的**陈述和适用条件**。来自转述、OCR 或二手索引的原论文一律标 **UNVERIFIED**，不作 PROVED 的依据。PDF 给出作者托管文件，哈希为原始 Git blob ID。公开 TeX 的版本由同目录 provenance.json 确认。

## 2. 直接相关的并集与平均

1. **已核。** M. Ram Murty、François Séguin、Cameron L. Stewart (2019)，[A lower bound for the two-variable Artin conjecture and prime divisors of recurrence sequences](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/murty-seguin-stewart.pdf)，JNT 194, 8–29，§1 p.10、§2 pp.11–13。**Conjecture 1.4** 的原句、非退化条件和特化完整列于 [CONDITIONAL §1](CONDITIONAL.md)。只取其上界，对所有 $n\le N$ 的并集一次计数就足够。Theorem 1.2 对非退化二阶递推和每个 $\epsilon>0$、充分大 $N$，给 $>(1-1/\sqrt2-\epsilon)N$ 的**下界**。Theorem 1.3 对非退化 Lucas 序列给下界 $N-9$。(2.5) 的一般初等上界量级 $N^2/\log N$ 和本题差一个固定幂。相关的 (20) 是 CONDITIONAL。
2. **已核。** M. Ram Murty、S. Srinivasan (1987)，[Some remarks on Artin’s conjecture](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/Murty-Srinivasan-1.pdf)，Canad. Math. Bull. 30, 80–85，p.81 Theorem 4 后 **Remark**，`8328744c1f97b0a121b3f120db489ce5b11abf28`。文中对固定 $a>1$ 非完全平方，以 $f_a(p)=\operatorname{ord}_p a$，提出对每个固定 $\epsilon>0$ 很可能 $\sum_{p<x,\ p\nmid a}1/f_a(p)=O_{a,\epsilon}(x^\epsilon)$。这句是猜测。比较它的尺度可取 $a=5$，因为负号见证的 $f_5(\ell)=2d$。若以该猜测估到 $x=2X^b$（$b>0$ 固定），乘 $2Y$、取 $\epsilon=97v/(120b)$ 就能清掉 $\ell\le X^b$。但在 $x=2\exp(H)$，同一上界含 $\exp(\epsilon H)$，远大于所需的 $T/Y$。不能把常数依赖于 $\epsilon$ 的结论用于随 $X$ 缩小的 $\epsilon$。
3. **已核。** M. Ram Murty、François Séguin (2019)，[Prime divisors of sparse values of cyclotomic polynomials and Wieferich primes](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/murty-seguin-jnt.pdf)，JNT 201, 1–22，`d7fda7afff2861b06416f588d6b186094b5cfa6f`。Theorem 1.5 对固定整数 $a>1$ 给
   $$
   \sum_{n\le x}\sum_{b\mid a^n-1}\frac1b
   = x\sum_{(b,a)=1}\frac1{b f_a(b)}+o(x).
   $$
   一个很大的素数在内和的直接贡献仅 $1/p$。(S) 要每颗共同本原因子权重 1。本文实际使用该文的 Theorem 2.4 (Brun–Titchmarsh, p.6)，适用范围及代入见 [ARITHMETIC §§2、4](ARITHMETIC.md)。Proposition 2.1 (p.5) 的前提为 $p\nmid ma$，故对 $p\mid m$ 另作了判断。
4. **已核。** Abhishek Jha、Ayan Nath、Emanuele Tron，[The moments of split greatest common divisors](https://arxiv.org/abs/2408.05820v3)，2024 年首发，核 v3，[TeX](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/main/editable-corpus/sources/163646/source0.tex)，Theorem 1.4。对非退化 Lucas 序列（文中两个递推系数互素）及固定正整数 $\lambda$，上界为
   $$
   \sum_{n\le x}\gcd(n,u_n)^\lambda
        \le x^{\lambda+1-(1/2+o_\lambda(1))\log\log\log x/\log\log x}.
   $$
   一边是指标 $n$。本题的本原因子 $\ell>d$ 在 $\gcd(d,u_d)$ 中完全看不到。
5. **UNVERIFIED。** Vjekoslav Kovač、Florian Luca，[On the number of divisors of Mersenne numbers](https://arxiv.org/abs/2506.04883v4)，v4 (2026)，p.3 Conjecture 2，据[索引](https://github.com/plasma-ai/erdos/blob/main/library/divisors/kovac_2025_number_divisors_mersenne_numbers/theorem_3.md) 是充分大 $d$ 上 $\omega(\Phi_d(2))\le10\log d$。它只写底数 2，不将其改写成底数 9 或 5 的标准假设。

## 3. 共同因子的高度

**共同的代入检验。** 取 $P_n=(9^n,25^n)$。两底数乘法独立，逐项式 $\log\gcd(9^n-1,25^n-1)\le\epsilon n+O_\epsilon(1)$ 在 $n=d$ 上直接求和至多给出 $o_v(Y^2/V)$ 的总对数界。即便全按 $\log\ell>V/2$ 除，给出的计数界仍是 $o_v(Y^2/V^2)$，缺少所需的幂次。更严格的合并检验见 [LIMITS (31)–(32)](LIMITS.md)，在那里允许任意 $n$，且已额外假设远强于固定 $\epsilon$ 的平方根级逐项上界。

* Yann Bugeaud、Pietro Corvaja、Umberto Zannier (2003)，[An upper bound for the G.C.D. of $a^n-1$ and $b^n-1$](https://doi.org/10.1007/s00209-002-0449-z)，Math. Z. 243, 79–84。[作者稿](https://irma.math.unistra.fr/~bugeaud/travaux/pgcd1.ps) p.1 未编号 Theorem 的定位来自[索引](https://github.com/plasma-ai/erdos/blob/main/library/integer_sequences/bugeaud_corvaja_zannier_2003_gcd_upper_bound/theorem.md)，**2003 原文 UNVERIFIED**。已核 Khai-Hoan Nguyen-Dang，[On the sequence $\gcd(a^n-1,b^n-1)$](https://arxiv.org/abs/2606.07959v2)，v2 (2026)，[TeX](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/main/editable-corpus/sources/202293/source0.tex#L351) **Theorem 2.2**。其转述引作 BCZ Theorem 1，固定乘法独立整数 $a,b\ge2$、每个 $\epsilon>0$、$n\ge n_0(a,b,\epsilon)$ 时 $\gcd(a^n-1,b^n-1)<\exp(\epsilon n)$。用 v2 编号，未引 v1 已删的后两节。
* Pietro Corvaja、Umberto Zannier (2005)，[A lower bound for the height of a rational function at S-unit points](https://arxiv.org/abs/math/0311030v2)，Monatsh. Math. 144, 203–224，Theorem 1，另见 2004 版 Corollary 1、(1.3)。**早期原文 UNVERIFIED**。已核两位作者 (2026) [Rational and integral values of rational functions at rational points](https://arxiv.org/abs/2608.28255v1)，[原 TeX §3](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/main/editable-corpus/sources/208775/source0.tex#L831) Theorem 3.2 对 Theorem 1 的重述。$\Gamma\subset\mathbb G_m^2(\overline{\mathbb Q})$ 有限生成，$f,g\in\overline{\mathbb Q}[u,v]$ 非常数、互素、不同时在原点为零。每个 $\epsilon>0$，除有限多个真子环面的平移外，在 $\Gamma$ 上
  $$
       h(f(P)/g(P))>h(f(P):g(P):1)-\epsilon h(P).
  $$
  取 $f=u-1,g=v-1,\Gamma=\langle(9,25)\rangle$，右边的第一高度减左边恰是普通 log-gcd。每个例外平移至多含一个 $P_n$，因为某个非零整字符在其上为常数。由此仍得固定 $\epsilon$ 的线性尺度。重述下一段明确指出该方法不有效。
* Aaron Levin (2019)，[Greatest common divisors and Vojta’s conjecture for blowups of algebraic tori](https://doi.org/10.1007/s00222-018-0831-z)，Invent. Math. 215, 493–533，Theorem 1.1 p.494、Theorem 3.1 p.513。**UNVERIFIED**。据论文索引，固定正整数 $n$、有限生成 $\Gamma\subset\mathbb G_m^n(\overline{\mathbb Q})$、两个互素非常数多项式在原点不同时消失，每个 $\epsilon>0$ 在有限个真子群平移之外以 $\epsilon\max_i h(P_i)$ 控制广义 log-gcd。代入这两个多项式和同一循环群，误差为 $\epsilon d\log25$。
* Joseph H. Silverman (2005)，*Generalized greatest common divisors, divisibility sequences, and Vojta’s conjecture for blowups*，Monatsh. Math. 145, 333–350，Theorem 2。**UNVERIFIED**。定位据 Yu Yasufuku (2026)，[GCD inequalities arising from codimension-2 blowups](https://doi.org/10.1112/blms.70349) Theorem 1.1 的转写，后者原页亦 **UNVERIFIED**。在 Vojta 主猜想下，数域、有限位集 $S$ 及射影空间上齐次方程给出的光滑余维 $r\ge2$ 子簇与坐标超平面并横截，每个 $\epsilon>0$ 在适当真闭集外，所述上界含 $\epsilon h(P)$ 和坐标边界在 $S$ 外的计数项。用 $[1:9^d:25^d]$、中心 $[1:1:1]$、$S=\{\infty,3,5\}$ 时后项为零，前项仍为 $\epsilon d\log25$。
* Nir Ailon、Zeév Rudnick (2004)，[Torsion points on curves and common divisors of $a^k-1$ and $b^k-1$](https://doi.org/10.4064/aa113-1-3)，Acta Arith. 113, 31–38，Theorem 1、Conjecture A。**UNVERIFIED**。据[索引](https://github.com/plasma-ai/erdos/blob/main/library/integer_sequences/ailon_2004_torsion_points_curves_common_divisors/_index.md)，对乘法独立的非常数 $f,g\in\mathbb C[t]$ 有固定多项式容纳所有 $\gcd(f^k-1,g^k-1)$。整数类比中的互素猜想另需 $\gcd(a-1,b-1)=1$，只求无穷多个指数互素。这里 $\gcd(8,24)=8$。即使消去固定因子，无穷多个好指数也不控制其余指数的平均值。
## 4. abc、Vojta 和单个方向

* **已核。** M. Ram Murty、Siman Wong (2002)，[The ABC conjecture and prime divisors of the Lucas and Lehmer sequences](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/murty-wong.pdf)，Number Theory for the Millennium III, 43–54，`a8fd718fda35515de49b113d0289fd5f3c12d49d`。作者 PDF p.4 Conjecture 1 对每个 $\epsilon>0$、非零两两互素整数 $A+B+C=0$，假设 $\max(|A|,|B|,|C|)<c(\epsilon)\operatorname{rad}(ABC)^{1+\epsilon}$。在该假设下，p.2 Theorem 2 对整数 $a>b>0$ 和 $\epsilon>0$ 给 $P^+(a^n-b^n)\gg_{a,b,\epsilon} n^{2-\epsilon}$。一颗大素因子的**下界**对其余不同共同因子的数目约束太弱。§5 (8) 的 $\sum_{p:f_a(p)\le x}\lfloor x/f_a(p)\rfloor=\sum_{n\le x}\omega(a^n-1)$ 右边为 $x\log x$ 量级在原文是启发式分析。
* **已核预印本陈述，未评议其证明。** OpenAI (2026-12-11)，[The abc conjecture](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex) Theorem A。$\epsilon>0$、$N=1+\lceil1/\epsilon\rceil$、互素正整数 $a+b=c$ 时声称 $c\le\max(\operatorname{tow}_6(10^{15}N),\operatorname{rad}(abc)^{1+\epsilon})$，塔从给定顶数迭代六次 $t\mapsto 2^t$。直接用于 $1+(9^d-1)=9^d$ 等式给的是 radical 大小的下界。两个 radical 分别很大，与它们有许多共同的一次因子相容。没有从此得出 (S)。
* **已核预印本陈述，未评议其证明。** 同作者同日，[Vojta’s conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex) Theorem A。数域 $K$ 上光滑、proper、整的 $X'$，几何正规交叉约化除子 $D'$，big 线丛 $A$，按文中给定位集 $S$、模型和高度表示，整数 $r\ge1$、有理数 $\epsilon>0$。文中声称可计算真闭集 $Z\supset D'$ 和常数 $C'$，使 $P\notin Z,\ F=K(P),\ [F:K]\le r$ 时
  $$
    h_{K_{X'}+D'}(P)\le d(F)+N^{(1)}_S(D',P)+\epsilon h_A(P)+C'.
  $$
  取 $\mathbb P^2$ 在 $[1:1:1]$ 的 blowup，$D'$ 为坐标边界，$A$ 为超平面拉回。$K_{X'}+D'$ 线性等价于例外除子。对 §3 的有理点，根判别式对数和截断计数项均为零。取通常高度时例外除子高度等于 $\log\gcd(9^d-1,25^d-1)+O(1)$，可直接将原点坐标高度减去投影 $[9^d-1:25^d-1]$ 的高度来算。固定闭集在这列点上只挡有限项，因为非零多项式代入后不同的单项式给不同的正指数底数，最大者最终占优。这里的误差尺度仍为 $\epsilon d\log25+O_\epsilon(1)$。随 $\epsilon$ 改变的闭集和常数也要控制，不能仅凭可计算性取 $\epsilon=d^{-1+O(v)}$。两份预印本均未用于本文证明。
* **已核。** Andrew Granville、Francesco Pappalardi，[Two dimensional covering systems and possible prime producing $a^m-b^n$](https://arxiv.org/abs/2601.10296v2)，v2 (2026)，[原 TeX](https://github.com/AlexenderSokolov/cross-theory-formal-database/blob/main/editable-corpus/sources/192753/source0.tex)，§1 Conjectures 1–2 讨论固定 $a,b\ge2$、无覆盖因子障碍时 $|a^m-b^n|$ 取素值，第一条还要求两数均非真幂。3、5 都是奇数，$Q=2$ 就有障碍。§1.2 (vi) 还指出加号时的同一障碍。即使已知无穷多个素值，也未必有 [TABLE §4](TABLE.md) 需要的分位估计。

## 5. 阶大小与误差的求和变量

* **已核。** Francesco Pappalardi (1996)，[On the Order of Finitely Generated Subgroups of $\mathbb Q^*$ (mod $p$) and Divisors of $p-1$](https://github.com/papparnta/pappa/blob/master/papers/J_Num_Theory_57_1996.pdf)，JNT 57, 207–222，`c9263931e57e4d650b74998e5f24e33a56f45b44`。pp.207–208，Lemma 1.2。列出对本文足够的正整数范围，$a_i>1$ 无一为平方，乘法独立，$r t^{-1/r}$ 有界，$\Gamma_p$ 为所生成子群在非坏素数处的像，则
  $$
    \#\{p:|\Gamma_p|\le t\}
        \ll\frac{t^{1+1/r}}{\log t}\,2^r r\sum_{i=1}^r\log a_i.
  $$
  用 3、5 可避开平方问题。其像的平方子群由 9、25 生成，平方映射核至多为二阶，故取 $r=2,t=2Y$ 即可。本文定量删除使用有自证的 [MOMENTS §3](../wall-20261223/MOMENTS.md)，无须外部常数。Lemma 1.2 前称这条界隐含于 C. R. Matthews (1982)，[Counting points modulo $p$ for some finitely generated subgroups of algebraic group](https://doi.org/10.1112/blms/14.2.149)，Bull. London Math. Soc. 14, 149–154。**Matthews 原文 UNVERIFIED**，不赋予未经核实的编号。
* **已核。** Paul Erdős、M. Ram Murty (1999)，[On the order of $a$ (mod $p$)](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/erdos-ram.pdf)，CRM Proc. Lecture Notes 19, 87–97，`fc1558ce555ba3d93dea6d4b25ab54558e5e07d9`。pp.88–89，取两两互素的 $a_i>1$ 生成秩 $r$ 的群，$f_\Gamma(p)$ 为模 $p$ 的群阶。Theorem 5(1) 对每个趋零函数 $\epsilon$，除 $o(x/\log x)$ 颗 $p\le x$ 外有 $f_\Gamma(p)\ge p^{r/(r+1)+\epsilon(p)}$。Theorem 5(2) 对某些 $\alpha,\delta>0$ 给下界 $p^{r/(r+1)}\exp((\log p)^\delta)$ 和例外上界 $O(x/(\log x)^{1+\alpha})$。这里按**素数上端** $x$ 衡量例外。即使令 $x=Y^2$，第二种例外上界的量级已经大于 $T$。Theorem 2 处理 $p-1$ 的约数区间。上述编号及前一条 $r$ 的位置按论文原页校正，未改仓库旧文。
* **已核。** M. Ram Murty、V. Kumar Murty、N. Saradha (1988)，[Modular Forms and the Chebotarev Density Theorem](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/Murty_ModularFormsChebotarevDensity.pdf)，Amer. J. Math. 110, 253–281。实际用到的无条件 Propositions 3.3、3.4 和 p.279 的零点估计及全部假设逐条列在 [SIEVE §2.1](SIEVE.md)。固定阶和固定指标有别。对逐个指标支付平方根误差再取绝对值求和，即使去掉全部对数损失，到 $P=Y^2$ 时这一项已达 $\ge Y^2/8$，见 [LIMITS §3](LIMITS.md)。这个计算没有给出 GRH 能处理的最大区间，也没有给出任何 GRH 条件定理。
