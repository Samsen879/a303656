# 两个互异素数的交错 Frobenius 乘积能分辨多少

## 1. 结论与使用范围（P-GRH-126 续，CONDITIONAL，方法限制）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

以下 GRH 用于取得真素数位置、筛去原共同指标过大者以及核对 (3721) 素数数目的上界。文中研究的检验允许在同一 Kummer 合成域中按任意次序交错两颗素数的 Frobenius 和逆元，包含交换子。用这类检验时，若从真表的值出发，只要求下列误差范围内的一致，就**不足以认定 (3682) 或 (3750) 的算术左边合格**。后文给出精确的误差范数。结论也适用于相应分裂指示，因为 Galois 商群的单位元指示是正则表示的归一化迹。

所选位置全是真素数。对照表在每颗选中素数上把两个底数各换成其同一个奇数次幂，幂次依赖于该素数。只保证形式局部数据和指定检验。没有对改后的局部表施加 GRH，也没有证明它来自一对固定整数。这里既不否定真表上的 (12)，也没有证明 GRH 在逻辑上不能推出它。

### 1.1 局部表和价格

参数取
$$
 \begin{gathered}
 k=18,\quad \epsilon=2^{-k},\quad \eta=\epsilon/10^4,\quad
 u_*=1+\eta,\quad \alpha=\epsilon/200,\quad j\ge J_k=2^{2^{4k}},\
 j\in\mathbb Z,\quad X=2^j,\quad V=\ln X,\\
 c=1/4+\epsilon,\quad d_*=1/2-c-\epsilon/16,\quad
 \sigma_*=\tfrac12\exp(-1/4)+\epsilon,\quad
 L=X^c,\quad Z=X^{d_*},\quad H=X^{1/2-\epsilon}.
 \end{gathered}                                                     \tag{3760}
$$
这里只用 $k$ 表示精度，和 REPORT 中的阶比参数分开。只看这一窗 $X<p\le2X$。真表用 [REPORT §3.1.1](REPORT.md) 的符号，$M=(p-1)/2$，$D$ 为 $9,25$ 两阶的 lcm，$C=M/D$。对改后表加波浪号。对每个这样的 $j$，存在一张对照表，仅改变本窗惰性素数中的一个集合 $E$，使
$$
 \begin{gathered}
 E=\coprod_{\ell\in\mathcal L} E_\ell,\qquad
 \mathcal L=\{\ell\text{ 素数}:L<\ell\le u_*L\},\qquad
 |E_\ell|\le H,\quad |E|\ge X^{3/4}/(4j^4),\\
 p\in E_\ell\quad\Longrightarrow\quad
 \ell\Vert M,\quad C\le X^{\epsilon/4},\quad
 \widetilde C=\ell C\in(X^c,X^{c+\epsilon/2}),\quad
 \widetilde D=D/\ell,\\
 X^{.2499959}<Z< \widetilde q=P^+(\widetilde D)
     =\widetilde Q\le X^{\sigma_*}<X^{.389405}.
 \end{gathered}                                                     \tag{3761}
$$
$\widetilde Q$ 是最大素因子的完整幂。可只用**同一个**二进 top 窗，将 $|E|$ 下界再除以 $j$，以下结论不变。此处没有强迫 top 小于 $X^{1/4}$，也不对比 $Z$ 更小的 top 下结论。

令 $\mathcal R^+_p$ 为 [REPORT (3750)](REPORT.md) 的远段逐颗非负项，即 [COMMONHEIGHT (3729)](COMMONHEIGHT.md) 右侧在指定条件下使用 (3748)。在真表上这些量的上界是研究目标。在对照表上只按公式取值，**不把**真表专用的付款定理用于替换后的底数。则
$$
                  \boxed{\quad\sum_{p\in E}\widetilde{\mathcal R}^+_p
                             >X^{\epsilon/2}.\quad}                \tag{3762}
$$
同一结论适用于 [REPORT (3682)](REPORT.md) 的原远段逐颗费用。可同时要求各处 $\min(\widetilde h,\widetilde g)>p^{.749}$，而在改动以前，$E$ 上这两个算术输入中的逐颗价格**全为零**。这是对所列算术输入的压力检验，不把该输入失败等同于实际 (12) 失败。

### 1.2 两颗素数的测试与误差

令
$$
 G_m=\operatorname{Gal}(\mathbb Q(i,\zeta_m,9^{1/m},25^{1/m})/\mathbb Q),
 \quad m\ge1,\qquad
 \tau=\operatorname{Tr}\rho/\dim\rho ,
$$
其中 $\rho$ 是 $G_m$ 的任一正维有限维复表示。所有和均取本窗内**有序互异**素数 $p,p'$，$pp'$ 与 $30m$ 互素，允许两种模 4 类。设 $g_0,h_0$ 是两处真 Frobenius 元，$g_1,h_1$ 为 §3 的对应元。取 $W$ 为两字母 $g,h$ 及各自逆元构成的任意非空字，$n=|W|$ 为写出后长度，幂按字母数计。允许相邻相消，令 $a,b$ 为两个字母各自的有符号指数和。定义
$$
 \begin{split}
 T_{ij}(W;s,t)
    &=\tau\!\left(W(sg_i s^{-1},t h_j t^{-1})\right),\qquad s,t\in G_m,\\
 F_{ij}(W)&=|G_m|^{-2}\sum_{s,t\in G_m} T_{ij}(W;s,t),\\
 \Delta F&=F_{11}-F_{00},\qquad
 \partial F=F_{11}-F_{10}-F_{01}+F_{00},\qquad
 d_{pp'}=(\widetilde D_p,\widetilde D_{p'}).
 \end{split}                                                       \tag{3763}
$$
$T$ 的差同样定义。下标 $i,j$ 在本式中各为 0 或 1。为统一权重，对非惰性素数固定取 $\widetilde D_p=1$。$F$ 不依赖代表的选择。涉及 $T$ 的比较必须在各项中使用同一对 $s,t$，否则不相关的选择本身就可能改变测试值。

对上述每一组固定的 $m,\rho$，对照表一次构造即满足以下全部界。上确界在求和号里，所以字可以随素数对变化，外面也可任取子表。下式三行对 $a,b$ 没有任何要求。
$$
 \boxed{\begin{split}
 \sum_{p\ne p'} d_{pp'}\sup_W\frac{|\Delta F|}{n}
      &\le96 X^{3/2-.99\epsilon},\\
 \sum_{p\ne p'} \sup_W\frac{|\partial F|}{n^2}
      &\le2304 X^{1-2\epsilon},\\
 \sum_{p\ne p'} d_{pp'}\sup_W\frac{|\partial F|}{n^2}
      &\le2304 X^{5/4-1.99\epsilon}.
 \end{split}}                                                      \tag{3764}
$$
若两个指数和都非零，则对 $\Delta T$ 有更精细的估计，不需要作共轭平均。
$$
 \boxed{\quad
 \sum_{p\ne p'}d_{pp'}\sup_{W:\,ab\ne0,\ s,t\in G_m}
                 \frac{|\Delta T|}{n^2}\le40 X^{5/4-1.98\epsilon}.
 \quad}                                                            \tag{3765}
$$
特别包括 $g^u h^v$ 的所有非零整数 $u,v$，以及有相同指数和而次序不同的字。交换子 $ghg^{-1}h^{-1}$ 适用 (3764)，不在 (3765) 内。

写 $B_{pp'}$ 为 (3764) 末行与 (3765) 的两个上确界之和，不带 $d_{pp'}$。在 (3761) 的对照表上，另有以下同阶与同 top 检验。
$$
 \boxed{\begin{split}
 \sum_{p\ne p':\,\widetilde D_p=\widetilde D_{p'}} B_{pp'}
    &<X^{1/2-\epsilon/4},\\
 \sum_{\substack{p\ne p':\,p,p'\in E\\
                 \widetilde q_p=\widetilde q_{p'}}}
 \frac{\kappa_{\widetilde q_p} I([\widetilde r_p,\widetilde r_{p'}])
                 (\widetilde r_p,\widetilde r_{p'})}
      {\widetilde D_p\widetilde D_{p'}}\, B_{pp'}
    &<X^{-.249}.
 \end{split}}                                                      \tag{3766}
$$
这里 $\widetilde r_p=\widetilde D_p/\widetilde Q_p$。筛选条件和权重都在求差之前固定，包括第二行的零型配对系数。这两行不估计重新计算权重本身造成的变化。

## 2. 真素数位置和改表后的两笔价格

### 2.1 重新分配两个素因子的大小

先只对真素数计数。使用 [PRODUCTSIEVE (1097)–(1102)](PRODUCTSIEVE.md)，这里 $\epsilon,\eta,\alpha,J_k$ 没有变化，改变的是 $c,d_*$。需要的是该文的**位置证明**，不用该文后续对照表的 (1095)–(1096)。我们需要至少 $X/j^4$ 颗不同的惰性素数满足
$$
 \begin{gathered}
 L<\ell\le u_* L,\quad Z<z\le u_* Z,\qquad \ell,z\text{ 为素数},\\
 3\ell z\mid M,\quad \ell^2\nmid M,\quad z^2\nmid M,\qquad
 Q_{M/\ell}\le X^{\sigma_*}.
 \end{gathered}                                                     \tag{3767}
$$
$Q_F$ 表示 $P^+(F)$ 的完整幂。以下核对适用范围。保留 (1097) 的全部不等式，特别是 $\eta^{-1}<j,\ j^{1000}\le X^{\eta^2/1000}$ 和 $\max_{1\le t\le X}\tau_{\rm div}(t)\le X^{\epsilon/100}$，此处 $\tau_{\rm div}$ 计约数。实际有
$$
 .2499959<d_*<1/4<c<.251,\qquad c+d_*=1/2-\epsilon/16,\qquad
 .389<\sigma_*<.389405<2d_* .
$$
因此 $u_* Z<L$，$L^4>X,\ Z^5>X$，$LZ$ 与原证明相同。

1. 计 $\ell,z$ 各自的数目 $L_\#,Z_\#$ 时，用第一族 $(1,1,1)$ 的 RH 和 [DYADIC (121)](DYADIC.md)。下界分别为 $\eta L/(2V),\eta Z/(2V)$，因为两下端都大于 $X^{.2}$，端点误差和高次幂可照原证明扣除。$m_0=3\ell z\le4X^{1/2-\epsilon/16}$，用两族 $(m_0,1,1)$ 的 GRH 和 [SUBFIELD (492)](SUBFIELD.md) 得每对至少 $(1-4\eta)X/(4V LZ)$ 颗。设 $N_0=X L_\# Z_\#/(4V LZ)$，则 $N_0\ge\eta^2 X/(16V^3)$。原 §3.1 扣除 $\ell^2,z^2$ 以及过大 top 高幂的上界每对仍为 $X(1/\ell+1/z+2jX^{-\sigma_*/2})/m_0<\eta X/(4VLZ)$。若 top 恰为 $z$ 而 $z^2\nmid M$，则它不会过大。
2. 剩下不合格的必有 $p=6\ell z s v+1$，$s>X^{\sigma_*}$ 为素数，$v$ 为奇数，$v\le X/(3LZX^{\sigma_*})$。上限仍只取决于 $LZ$。$v\le X^{\eta^2}$ 的扣项沿用 [PRIMEINDEX (515)](PRIMEINDEX.md)，因为 $\ln(X/(6\ell z v))>.389V,\ 6\ell z v/\varphi(6\ell z v)\le4v/\varphi(v)$。占 $N_0$ 比例至多 $8.05\cdot16\cdot3(\eta^2+1/V)/(6\cdot.389^2)<\eta$。
3. 对其余 $v$ 使用原 §3.2 的盒 $S<v\le u_* S,\ R=X/(6LZS)$。原样有 $R\ge X^{\sigma_*}/2$，三素数坐标的下端 $L,Z,R/u_*^3$ 都大于 $X^{.2}$，四个上端均不超过 $X$。这就给出 (1100) 里去掉整除模数素数时的 $12jX^{.8}/t$，四个非主字符和相乘仍用 $6LZRS=X$。这里 (1098) 只对第一族 $(b,1,1)$ 用 GRH，$b=t,2t$，$t\le X^{1/2-\epsilon/4}$ 为与 6 互素的平方自由数。$t=1$ 时只用奇数计数。估计 $R_\#$ 仍用第一族 $(1,1,1)$ 的 RH 和 (121)。
4. (1101) 的平方筛及误差 $(2V/\eta)10^4(X^{1-\epsilon/4+16\alpha}+X^{1-\eta^2}(1+V)^{16})<\eta N_0$ 均未变。主项除以 $N_0$ 后 (1102) 的上界仍为
$$
 \frac{(1+10\eta)(1+\eta)}{1/4-\epsilon/8}
                \ln\frac{1/2+\epsilon/16}{\sigma_*-\eta}
                    \le1-8\epsilon .                               \tag{3768}
$$
这一步只用 $c+d_*$ 和 $\sigma_*$。具体地，用 $\gamma=\tfrac12 e^{-1/4}<.38940040$，对数为 $1/4+\ln(1+\epsilon/8)-\ln(1+(\epsilon-\eta)/\gamma)$。代入 $x-x^2/2\le\ln(1+x)\le x$ 即可。

所以余下三元组超过 $\epsilon N_0$ 个。按 $L^4>X,\ Z^5>X$ 每个位置至多计 12 次，(1097) 给 $\epsilon N_0/12>X/j^4$，得到 (3767)。

### 2.2 只改动一个大的素因子

先为每个位置选定一对 $(\ell,z)$。若 $X^{\epsilon/4}<C\le X^{.4}$，按其**真值** $C=t$ 使用 [SPLIT (3)](SPLIT.md) 中两族 $(t,t,t)$ 的 GRH，$t$ 为奇数。该行同时满足 $t\mid M/h,t\mid M/g$。每个 $t$ 的人数上界为
$$
 \frac{X}{V t^2\varphi(t)}+9\sqrt X ,
$$
因为 $\ln(60t^3)<2V$。$C>X^{.4}$ 的人数按 [SINGLETRACE §2](SINGLETRACE.md) 最后的秩二计数至多 $54X^{.9}$，那里只用 $D<X^{.6}$ 及 $p$ 互异。合计损失至多
$$
     2X^{1-\epsilon/4}/V+63X^{.9}<X/(2j^4).                         \tag{3769}
$$
从而每个剩余位置都满足 $C\le X^{\epsilon/4}<z<\ell$。上述计数未用 LOGSPLIT (1144)。

还可对**两个单轴指标** $M/h,M/g$ 均要求 $\le X^\xi$，其中 $\xi=\epsilon/8$。因 (3767)，$M$ 的所有素因子均小于 $X^{.389405}$。某一指标若 $>X^\xi$，把它的素因子按重数顺次相乘，第一次超过 $X^\xi$ 时取该积为 $t$，则 $X^\xi<t\le X^{.4}$。逐个奇数 $t$ 在两族 $(t,t,1)$、$(t,1,t)$ 的 GRH 下用 [SPLIT (3)](SPLIT.md)，$\varphi(t)\ge\sqrt t$。每个轴在全窗损失至多
$$
 \frac X V\sum_{t>X^\xi}\frac1{t^{3/2}}+9X^{.9}
       \le 3X^{1-\xi/2}/V+9X^{.9}.
$$
加上 (3769) 仍小于 $X/(2j^4)$。故可同时选到 $\ell\mid h,\ell\mid g$。原 $C^6\le X^{6\xi}<X,\ A\le X^\xi<2.1X^z$（此处 $z$ 指 REPORT §3.1.1 的分段指数），故原表上 (3682)、(3750) 的逐颗费用全为零。

把分配给各 $\ell$ 的 $N_\ell$ 颗分别只留 $\min(N_\ell,\lfloor H\rfloor)$ 颗，得 $E_\ell$。因 $N_\ell\le X/L$，$H L/X=X^{-1/4}$，每组至少保留 $HL/(2X)$ 的比例，故 $|E|\ge X^{3/4}/(4j^4)$。若再按 $\lfloor\lg\widetilde q\rfloor$ 仅保留最大一组，至多损失 $j$ 倍，下文仍成立。

在 $p\in E_\ell$，取正整数 $a_p$ 满足
$$
       a_p\equiv0\bmod\ell,\qquad a_p\equiv1\bmod((p-1)/\ell).
$$
因 $\ell\Vert M$ 可行。把 $3,5$ 改为它们模 $p$ 的 $a_p$ 次幂。这同时保留了平方剩余符号。两阶变为 $h/\ell,g/\ell$，较小的一个至少为 $X^{1-c-\xi}/(2u_*)>p^{.749}$。共同阶变为 $D/\ell$，共同指标变为 $\ell C$。$(M/\ell)/C$ 保持 $M/\ell$ 的最大素因子，因为它至少为 $z>C$。该最大素因子的指数必为 1，由 $2d_*>\sigma_*$。这证得 (3761)。

### 2.3 代入 (3750)

对选中位置，$L_j(\widetilde C)=0$，因为 [REPORT §3.1.2](REPORT.md) 的 $\beta(j)\le .2341<c$。$\widetilde C^6>X$。代入 [COMMONHEIGHT (3720)–(3726)、(3748)](COMMONHEIGHT.md) 时，本段把该文变量加下标 0，避免和 (3760) 混用。对 (3721) 的最小值取原式。由 (3761)
$$
 \widetilde D\ge\tfrac12 X^{3/4-3\epsilon/2},\qquad
 Y_0\ge\widetilde D/2>X^{.749},\qquad
 R_0\ge\widetilde D/\widetilde Q>X^{.359},\qquad Z_0\ge1.             \tag{3770}
$$
最后一项是对存在的 top 的计数上界，使用 (3721) 的 $\psi$ 支时仍只调用第一族 $(1,1,1)$ 的 RH。$R_0\le Y_0$。所以 $S_0\ge1$，零型所用的 $T_0,T_1,T_F,T_2,T_3,T_4$ 均大于 $X^{.17}$。具体地，它们在该文中分别至少为 $\sqrt{R_0},Y_0^{1/3},R_0^{3/4},Y_0^{2/5},\sqrt{R_0},Y_0^{4/11}$。各指示中的高度都未达到，$\ln p\le V+1<X^{.01}$，所以无论是否启用 (3748)，均有 $u_0\le X^{-.16}$。按 [REPORT (3750)](REPORT.md) 仅取最大值内的第一项，$K\ge1,\ M<X$，故
$$
 \sum_{p\in E}\widetilde{\mathcal R}^+_p
        \ge |E|\frac{4L}{X}
        \ge X^\epsilon/j^5 > X^{\epsilon/2}.                         \tag{3771}
$$
即使只保留一个 top 窗也足够。整桥段原封不动。这里没有从该对照表推导出真阶上的任何下界。

## 3. 任意字和两处各自的共轭

### 3.1 真元素及对应元素

按 [SINGLETRACE §3.1](SINGLETRACE.md) 给 $G_m$ 的元素记平移坐标和乘数坐标。平移是对 $9^{1/m},25^{1/m}$ 乘上的两个单位根的指数 $v\in(\mathbb Z/m)^2$。乘数记录对 $\zeta_m,i$ 的作用，下式中只需用其模 $m$ 的值。
$$
             (v,c_1)(w,c_2)=(v+c_1w,c_1c_2).
$$
对 $p\nmid30m$ 的真 Frobenius，乘数是 $p$。$p\in E_\ell$ 且 $\ell^s\Vert m,\ s\ge1$ 时，把平移的 $\ell^s$ 分量清零，得到对应元素。其余分量原封不动。$p\notin E$ 或其指定的 $\ell$ 不除 $m$ 时整个元素不变。

这里需要两件事，由 SINGLETRACE (1583) 的证明保证。

* 对每个 $\ell\in\mathcal L$ 且 $\ell^s\Vert m$，群内存在整个 $U_\ell=(\mathbb Z/\ell^s)^2$，只在这一分量平移。因为在 $\mathbb Q(i,\zeta_m)$ 上取奇分母 $\ell^s$ 的两个根扩张次数为 $\ell^{2s}$，见基线 746e4ff051208df29c8ecaf2069cc1875ced14c8 [P98 (Z2)](../n-tail-20261213/ZEROSETS.md)。再把该扩张的自同构延长到分裂域并用 CRT 隔开其余分量。故清零后仍是 $G_m$ 的元素，未对偶数 $m$ 假定完整平移群。
* 改变代表时真平移变为 $cv+(1-p)y$，清零后可同步清除 $y$ 的 $\ell^s$ 分量，故对应的共轭类良定义。与 §2.2 的局部幂次相合，是因为可为各 $m$ 另取同余于 $a_p$ 模 $p-1$ 的幂次，在 $m$ 的 $\ell$ 部分为 0，在其余部分为 1。$\ell\Vert p-1$ 保证可行。每个 $m$ 的共轭类都和较小模数的共同好位置相容。

用有限群平均内积把表示酉化。对每个上述 $U_\ell$ 的平均投影 $P_\ell$ 与全群作用交换，因为 $U_\ell$ 正规。按这些投影共同分解为非零不变块。在一个块上令
$$
       S=\{\ell\in\mathcal L:\ell\mid m,\ P_\ell=0\text{ 于该块}\}.
$$
其余 $P_\ell$ 为恒等，因而对应 $U_\ell$ 作用平凡。以下 $\tau$ 先指该块的归一化迹，其绝对值至多 1。只有 $p\in E_S=\bigcup_{\ell\in S}E_\ell$ 才可能从第一端引起变化，第二端同理。混合差非零必须两端都在 $E_S$。若 $S$ 为空，所有差为零。

### 3.2 指数和为零也允许

固定 $p,p'$。设两元素的平移坐标为 $v,w$。字 $W$ 作用在平移坐标上时，乘数为 $p^a(p')^b$，平移为
$$
            A v+B w,\qquad A,B\in\mathbb Z[1/(pp')].
                                                                    \tag{3772}
$$
从左到右读字，之前的乘数若为 $P$，读到 $g$ 或 $g^{-1}$ 对 $A$ 分别贡献 $P$ 或 $-P/p$，同时将 $P$ 乘 $p$ 或 $1/p$。对 $h$ 用 $p'$ 和 $B$。每一项是两个素数的 Laurent 单项式，指数绝对值之和不超过 $n$。因此
$$
  (pp')^n A,\ (pp')^n B\in\mathbb Z,\qquad
   \max(|A|,|B|)\le n(2X)^n .
$$
若 $A=B=0$ 为有理数等式，字的值完全不随两端变化，不需要根据 $a,b$ 判定它是否是一条约化空字。

若四种共轭平均中有一个非零，那么对每个 $\ell\in S$ 必有
$$
 \ell\mid (pp')^n (1-p) A,\qquad
 \ell\mid (pp')^n (1-p') B .                                        \tag{3773}
$$
例如对第一端，在共轭平均中将 $s$ 再左乘任意 $y\in U_\ell$，已共轭的第一个元素的平移就多出 $(1-p)y$。在 (3772) 中字的值因而左乘 $A(1-p)y$。若该系数模 $\ell$ 可逆，遍历 $y$ 便得到 $U_\ell$ 全体，块上再平均为 0。因左乘给共轭平均的求和变量一个置换，原平均必为 0。另一端独立，故 (3773) 同时成立。

有非零差时，至少一个平均非零，并且 $A,B$ 中至少有一个非零。用 (3773) 中相应的非零整数，有
$$
      L^{|S|}\le\prod_{\ell\in S}\ell
             \le n(2X)^{3n+1},\qquad |S|\le24 n .                  \tag{3774}
$$
最后只需 $\ln n\le n,\ V\ge10,\ \ln L\ge V/4$。例如交换子有 $(a,b)=(0,0)$ 而 $(A,B)=(1-p',p-1)$，本证明仍适用。若 $A=0$ 但 $B\ne0$，只取 (3773) 的第二个整数。若两者同为零则前面已经排除非零差的可能。

### 3.3 求和时保留共同约数

令 $D_0=\widetilde D_p$。每个 $d\mid D_0$ 在第二端必须满足 $p'\equiv1\bmod d$ 才能整除 $\widetilde D_{p'}$。在 $p'\in E_{\ell'}$ 时还必须满足 $p'\equiv1\bmod d\ell'$，因为 $\widetilde D_{p'}=M_{p'}/(\ell' C_{p'})$。利用 $D_0$ 的 Euler 约数恒等式，得到
$$
 \begin{split}
 \sum_{p'} d_{pp'}&\le X\tau_{\rm div}(D_0),\\
 \sum_{p'\in E_S} d_{pp'}&\le |S| X\,\tau_{\rm div}(D_0)/L.
 \end{split}                                                       \tag{3775}
$$
具体地，对惰性 $p'$，数 $M_{p'}\le X$ 的倍数，用 $\sum_{d\mid D_0}\varphi(d)/d\le\tau_{\rm div}(D_0)$。首式中还允许非惰性素数，它们的标签为 1。此时将 $d=1$ 的一项按整个 $(X,2X]$ 上至多 $X$ 个整数计，$d>1$ 仍只数惰性位置。

因 $|E_S|\le |S|H$，由 (3774)，第一种差除以 $n$ 至多 $48/|S|$，并且至少一端在 $E_S$。按先选哪一端付两次，用 (3775) 第一行得到 $96HX^{1+\epsilon/100}$。第二种差除以 $n^2$ 至多 $4\cdot24^2/|S|^2$，且两端都在 $E_S$。只数位置至多给 $2304 H^2$，保留 $d_{pp'}$ 则按 (3775) 第二行至多给 $2304 H X^{1+\epsilon/100}/L$。这就是 (3764)。原 $\rho$ 的归一化迹是各块归一化迹按维数取的凸组合。对每一对位置先用三角不等式，再取上确界和求和，不会增加常数。

## 4. 两个有符号指数和均非零

在本节无须共轭平均。若有非零差，至少一个字的迹非零。对任何群元 $f$，若其乘数 $c_1$ 使某个 $\ell\in S$ 满足 $c_1\not\equiv1\bmod\ell$，则 $\tau(f)=0$。因为用 $U_\ell$ 中的所有平移共轭，等于左乘遍 $U_\ell$，迹不变而该块上平均为零。因此
$$
 \ell\mid p^{a_+}(p')^{b_+}-p^{a_-}(p')^{b_-}
                          \qquad(\ell\in S),                         \tag{3776}
$$
其中 $a_+=\max(a,0),\,a_-=\max(-a,0)$，$b$ 同理。两素数互异且 $ab\ne0$，故右侧是非零整数，绝对值至多 $(2X)^n$。所以 $|S|\le5n$。为了在求和中继续节省，设第一端 $p\in E_\ell,\ \ell\in S$。因 $\ell\mid p-1$，(3776) 还要求
$$
   \operatorname{ord}_\ell(p')\mid |b|,\qquad
   \frac{|\Delta T|}{n^2}\le
          \frac{10}{|S|\,\operatorname{ord}_\ell(p')}.
$$
若 $b=0$，则这个用来限制第二端的论证失效，这正是 (3765) 不把全部字纳入的原因。

再按 $d\mid D_0=\widetilde D_p$ 展开 $d_{pp'}$。这里 $\ell\nmid D_0$ 且 $\ell D_0=M/C\le X$。即使在 $d=1$ 时把所有整数位置都计入，固定 $p'$ 的一个非零模 $\ell$ 剩余类及 $p'\equiv1\bmod d$，由 CRT 在本窗至多有 $2X/(d\ell)$ 个位置。群 $\mathbb F_\ell^\times$ 中阶为 $s\mid\ell-1$ 的元素数是 $\varphi(s)$。故
$$
 \sum_{p'}\frac{d_{pp'}}{\operatorname{ord}_\ell(p')}
  \le \frac{2X}{\ell}
     \left(\sum_{d\mid D_0}\frac{\varphi(d)}d\right)
     \left(\sum_{s\mid\ell-1}\frac{\varphi(s)}s\right)
  \le 2 X^{1+2\epsilon/100}/L .                                      \tag{3777}
$$
先选第一端有 $|S|H$ 种位置，再计交换的情形，得 $40HX^{1+2\epsilon/100}/L$。投影分块的合并仍按维数取凸组合，得到 (3765)。即使逐对、逐字选不同 $s,t$，本证明也只使用乘数和是否在 $E_S$ 中。

最后，(3764) 末行与 (3765) 合在一起给出
$$
                  \sum_{p\ne p'} d_{pp'}B_{pp'}
                         \le2344 X^{5/4-1.98\epsilon}.               \tag{3778}
$$
同阶且有非零差时至少一端在 $E$，故 $d_{pp'}\ge\tfrac12 X^{3/4-3\epsilon/2}$。除去这一因子便以 $4688 X^{1/2-.48\epsilon}$ 为界。对 (3766) 第二行，用 $(\widetilde r_p,\widetilde r_{p'})\le d_{pp'}$，$I([\widetilde r_p,\widetilde r_{p'}])\le \tau_{\rm div}(\widetilde D_p)\tau_{\rm div}(\widetilde D_{p'})$，$\kappa_q\le4/3$，再用 (3770) 两次。上界为 $13000 X^{-1/4+1.04\epsilon}$。两行常数在 (1097) 起点就能吸收，得到 (3766)。

## 5. 不同域的两种分裂检验

前面的字检验也可投影到任一 Galois 商群。若分别只问两个位置各自在不同域的分裂，还可取任意正整数 $m_1,m_2$，对 $G_{m_1}\times G_{m_2}$ 的任意正维有限维复表示取归一化迹 $\tau_\times$，令
$$
        P_{ij}(a,b)=\tau_\times(g_i^a,h_j^b),\qquad ab\ne0.
$$
这里 $g_i,h_j$ 各在自己的群内，分别只要求 $p\nmid30m_1,\ p'\nmid30m_2$，仍要求 $p\ne p'$。对开头两族的任何有限份域，每一位置分开取分母的公倍数并投影到自己的商群。若 $a=b=1$，各自选取 Galois 商群的正则表示并取外张量积，正给出两个完全分裂指示的乘积。此时有如下同时界
$$
 \boxed{\begin{split}
 \sum_{p\ne p'}d_{pp'}\sup_{a,b}\frac{|\Delta P|}{|a|+|b|}
        &\le20 X^{3/2-.99\epsilon},\\
 \sum_{p\ne p'}\sup_{a,b}\frac{|\partial P|}{|ab|}
        &\le100 X^{1-2\epsilon},\\
 \sum_{p\ne p'}d_{pp'}\sup_{a,b}\frac{|\partial P|}{|ab|}
        &\le100 X^{5/4-1.99\epsilon}.
 \end{split}}                                                      \tag{3779}
$$
这里 $a,b$ 取非零整数。对两个因子的 $U_\ell$ 分别做 §3.1 的投影，记每块对应的集合为 $S_1,S_2$。有非零迹时，分别用 (3776) 的共轭论证得到 $|S_1|\le5|a|,\ |S_2|\le5|b|$，因为两整数 $p^a-1,(p')^b-1$ 在清分母后均非零。$\Delta P$ 有非零贡献时至少一端在各自的 $E_{S_i}$ 中，按先选该端计数。$\partial P$ 则要求两端都在，按 §3.3 合计，得到 (3779)。任一 $S_i$ 为空时直接删去相应的那次计数，混合差为零。

**误差的解释。** 例如对每个固定 $m,\rho$，若逐对预先选字，在 $\Delta F$ 前乘以绝对值至多 $d_{pp'}/n$ 的任意固定复权，再求和，改变量至多 (3764) 第一行的右边。即使把所有这类加权比较同时作为检验，真表和对照表仍相差不超过所列阈值。若某个上界在真表处的余量至少这么大，也不能借这项上界排除对照表。该论断不适用于每对位置自由更换表示后仍只付一个统一误差，或要求所有检验的误差为零。它也不声称从 GRH 本身已经导出某个新的两素数误差定理。

交错检验的主要限制来自 (3773) 和 (3776)。例如在不同的指定素数 $\ell,\ell'$ 上，若 $\ell\nmid p'-1,\ \ell'\nmid p-1$，则 $W=gh$ 的迹完全不能检测这两处清零。交换子可以检测。取 $m=\ell$ 以及 $G_\ell$ 的正则表示，交换子的乘数恒为 1，平移为 $(1-p')v$，因为 $\ell\mid p-1$。$\ell\nmid C_p$ 保证真平移 $v$ 非零，否则两个底数同为 $\ell$ 次幂，故真归一化迹为 0，改后为 1。即便把交换子纳入共轭平均，(3764) 的尺度仍允许 (3762)。要利用更强的信息，可以考察与固定整数相联系的精确恒等式，或精度好于本篇比较的综合误差。没有在此假设这样的改进存在。

同一张表还通过单颗检验。每个固定 $m,\rho$ 均有
$$
 \sum_{\substack{X<p\le2X\\p\nmid30m}}
       \sup_{t\in\mathbb Z\setminus\{0\}}
          \frac{|\tau(g_1^t)-\tau(g_0^t)|}{|t|}\le10H .
$$
确实由 §4 的乘数论证，在有差别的块上，$S$ 的素数均整除 $p^{|t|}-1$，故 $|S|\le5|t|$。只需计 $|S|H$ 个可能位置和每处 $10/|S|$。这一行也适用于以下 §6 的 $H$。

## 6. 恰在四分之一次幂处，共同指标为一颗素数

上述构造中 $X^\epsilon$ 的余量来自 $c>1/4$。还能令 $\widetilde C$ 本身是一颗落在 $(X^{1/4},(1+\eta)X^{1/4}]$ 的素数。此时改动前的共同指标一律为 1。关键是先让 $M$ 含一组指定的互异中小素因子，再用 $I$ 的实际取值补回人数损失。这里用 $K_0$ 记这组素数的乘积，仍用 $K=\kappa_q I(r)$ 记 (3750) 的因子。

本节保持 (3760) 的 $k,\epsilon,\eta,u_*,\alpha,j,X,V,\sigma_*$ 和 §1 的逐字假设，重新取
$$
 \begin{gathered}
 c=1/4,\quad d_*=1/4-\epsilon/16,\quad L=X^c,\quad Z=X^{d_*},
          \quad H=\sqrt X/V^{32},\quad J=\lceil48\lg V\rceil ,\\
 K_0=\text{区间 }(V^2,2V^2]\text{ 内最小的 }J\text{ 颗素数之积}.
 \end{gathered}
$$
仍可只用同一二进 top 窗，取得满足 (3761) 各项的 $E$，但 $|E|$ 下界改为 $X^{3/4}/(2V^{32}j^5)$，并满足
$$
 p\in E_\ell\ \Longrightarrow\
 C=1,\quad \widetilde C=\ell,\quad
 K_0\mid\widetilde r_p,\qquad
 \tau_{\rm div}(\widetilde D_p/K_0),\ \tau_{\rm div}(\ell-1)\le V^8 .
$$
此时 (3762) 的右端改为 $V^{10}$，(3764)–(3766) 的界见 §6.4。也只是一张在真素数上通过指定误差检验的对照表。

### 6.1 预先规定 $M$ 的部分因子

取
$$
 \begin{gathered}
 B=10^6,\qquad W_0=\prod_{\substack{3\le s\le B\\s\ {\rm prime}}}s,
 \qquad c_W=\prod_{s\mid W_0,\ s\ {\rm prime}}\left(1-\frac1{s-1}\right),
 \qquad \rho_0=\eta^2/10^4,\qquad \beta=\epsilon/128.
 \end{gathered}
$$
有 $c_W>1/2000$。把乘积放宽至全体奇数 $2i+1$，首项取 $1/2$，其余因子平方至少为 $(i-1)/i$，相乘即得。$K_0$ 的存在由第一族 $(1,1,1)$ 的 RH 和 [DYADIC (121)](DYADIC.md) 得到。两个端点误差合计至多 $2V^{3/2}$，高次幂至多 $\sqrt2 V\ln(2V^2)$，故该区间素数超过 $V^2/(4\ln V)>J$ 颗。另有
$$
 V^{48}\le 2^J<2V^{48},\qquad
 W_0\, 2^{\omega(W_0)}K_0 j^{100}\le X^{\rho_0},\qquad
 20\rho_0<\min\{\eta^2,\beta,\epsilon/16-\beta\}.
$$
这里 $\omega$ 计互异素因子。中间乘积的自然对数不超过 $300(\ln V)^2$，用 $J\le71\ln V,\ \ln W_0\le B\ln B,\ \ln V\ge .68\cdot2^{72}$。再用 $V\ge(\ln V)^4/24$ 即可。

对 §2.1 相应新区间的 $\ell,z$，取
$$
 m_0=K_0\ell z,\qquad m_0\mid M,\quad (M,W_0)=1,\qquad
 N_*=\frac{X L_\# Z_\# c_W}{2V\varphi(K_0)LZ}
       \ge\frac{\eta^2 X}{16000 K_0 V^3}.
$$
此处 $L_\#,Z_\#$ 是新区间的素数数目，下界仍按 §2.1 由第一族 $(1,1,1)$ 取得。对每个 $t\mid W_0$，用两族 $(m_0t,1,1)$ 的 GRH 和 [SUBFIELD (492)](SUBFIELD.md)，取子群为零。对 $(M,W_0)=1$ 作 Möbius 展开，因 $(m_0,W_0)=1$，每对 $\ell,z$ 至少有
$$
 \frac{c_W X/(2\varphi(m_0))-2^{\omega(W_0)}40\sqrt X\,V^2}{V+\ln2}
       \ge (1-4\eta)\frac{N_*}{L_\# Z_\#}
$$
颗真惰性素数。这里相对误差至多 $X^{\rho_0-\epsilon/16}$，且 $\varphi(m_0)\le\varphi(K_0)u_*^2 LZ$。和 §2.1 一样去掉 $\ell^2\mid M,\ z^2\mid M$ 或 $Q_{M/\ell}>X^{\sigma_*}$ 且 top 指数至少为 2 的情形。$K_0$ 的素因子都小于 $z$，故每对损失至多 $X(1/\ell+1/z+2jX^{-\sigma_*/2})/m_0$，合计小于 $\eta N_*$。

### 6.2 保留小素因子条件的平方筛

其余 top 过大者满足
$$
 p=2K_0\ell z s v+1,\qquad s>X^{\sigma_*}\text{ 为素数},
 \qquad v\text{ 为奇数},\quad v\le X/(K_0 LZ X^{\sigma_*}).
$$
对 $v\le X^{\eta^2}$，在 [PRIMEINDEX (515)](PRIMEINDEX.md) 取 $b=2K_0\ell z v$。此时 $\ln(X/b)>.389V,\ b/\varphi(b)\le3 K_0 v/(\varphi(K_0)\varphi(v))$，用 [PRODUCTSIEVE §3.1](PRODUCTSIEVE.md) 的 $\sum_{v\le U}1/\varphi(v)\le3(1+\ln U)$。除以 $N_*$ 后至多
$$
  8.05\cdot9\cdot2000(\eta^2+1/V)/.389^2<\eta.
$$

对余下 $v$，取 $S=X^{\eta^2}u_*^i$，$i\ge0$ 为整数，$S\le X/(K_0 LZ X^{\sigma_*})$。在每个盒取
$$
 S<v\le u_* S,\qquad R=X/(2K_0 LZS)\ge X^{\sigma_*}/2,\qquad
 R/u_*^3<s\le2R .
$$
$X<p-1<2X$ 确保覆盖，盒数至多 $2V/\eta$。仍由第一族 $(1,1,1)$ 和 (121)，$s$ 区间的素数数目 $R_\#\le(1+10\eta)R/(\ln R-3\ln u_*)$。写
$$
 A_S=L_\# Z_\# R_\#\eta S/2,\qquad
 \mathcal A=\{a\bmod W_0:(a(a+1),W_0)=1\},\qquad
 |\mathcal A|=c_W\varphi(W_0).
$$
所有待扣真表示都满足 $2K_0\ell z s v\bmod W_0\in\mathcal A$。因为 $(M,W_0)=1$，而 $p>W_0$ 为素数。

取 $z_*=X^{1/4-\epsilon/8}$。对每个平方自由 $t\le z_*^2,\ (t,2K_0 W_0)=1$，令 $N_S(t)$ 为该盒内满足上项模 $W_0$ 条件和 $t\mid2K_0\ell z s v+1$ 的四元组数，保留 $\ell,z,s$ 为素数，$v$ 为奇整数，此处不要求 $2K_0\ell z s v+1$ 为素数。则
$$
 \left|N_S(t)-\frac{|\mathcal A|A_S}{W_0t}\right|
 \le10^4\left(W_0X^{1/2+16\alpha}
       +\tau_{\rm div}(W_0)^2 X^{1-\eta^2}\frac{\tau_{\rm div}(t)^2}t\right).
$$
对每个 $a\in\mathcal A$，CRT 给出 $\ell z s v$ 模 $W_0t$ 的唯一可逆类。按 [PRODUCTSIEVE (1098)、(1100)](PRODUCTSIEVE.md) 的证明，用第一族 $(b,1,1)$ 的 GRH，$b=W_0t,2W_0t<X$。四个非主字符和相乘（奇数坐标用模两倍的诱导字符），除以 $\varphi(W_0 t)$ 后非主贡献合计至多 $\sqrt{2u_*^3 LZRS}X^{16\alpha}\le 2 X^{1/2+16\alpha}$。主项中 $v$ 坐标的取整损失为 $2\tau_{\rm div}(W_0t)$，乘上 $L_\# Z_\# R_\#/\varphi(W_0t)$ 后至多 $8X^{1-\eta^2}\tau_{\rm div}(W_0t)^2/(W_0t)$。每个素数坐标损失至多 $j$ 项，由 $L,Z,R>X^{.2}$，相应的合计误差至多 $12 j X^{.8}/(W_0t)$。对 $|\mathcal A|\le W_0$ 个类相加即得。

如 (1101) 作平方筛，支撑取 $d\le z_*$ 的平方自由数且 $(d,2K_0W_0)=1$，逐个删去禁用素数倍数即得
$$
 G=\sum_{d\text{ 在支撑内}}\frac1{\varphi(d)}
       \ge\sum_{\substack{n\le z_*\\(n,2K_0W_0)=1}}\frac1n
       \ge\frac{\varphi(2K_0W_0)}{2K_0W_0}\ln z_* .
$$
支撑仍对取因子封闭，保留 (1101) 证明所需的所有允许倍数。平方权绝对值至多 1，最小公倍数为 $t$ 的有序对至多 $\tau_{\rm div}(t)^2$ 个。由 $\sum_{t\le X}\tau_{\rm div}(t)^4/t\le(1+V)^{16}$，全部盒相加的误差至多
$$
 \frac{2V}{\eta}10^4\left(W_0X^{1-\epsilon/4+16\alpha}
       +\tau_{\rm div}(W_0)^2 X^{1-\eta^2}(1+V)^{16}\right)<\eta N_* .
$$
事实上除以 $\eta N_*$ 后，上界小于 $X^{3\rho_0}(X^{-\epsilon/4+16\alpha}+X^{-\eta^2})<1$。每盒主项除以 $N_*$ 的贡献至多
$$
 \frac{|\mathcal A|A_S}{W_0 G N_*}
   \le\frac{2K_0 c_W A_S}{\varphi(K_0)(\ln z_*)N_*}
   =\frac{\eta V R_\#}{R\ln z_*},
$$
末步用 $2K_0 LZRS=X$。在 $\ln S$ 上对递增的 $1/(\ln R-3\ln u_*)$ 用左和，分母从至多 $(1/2+\epsilon/16)V$ 降到至少 $\sigma_*V-\ln2-4\ln u_*\ge(\sigma_*-\eta)V$，且 $\eta/\ln u_*\le1+\eta$。得到和 (3768) 完全相同的 $1-8\epsilon$。故尚余至少 $(8\epsilon-7\eta)N_*$ 个三元组 $(p,\ell,z)$。

### 6.3 使真共同指标恰为 1

$C>X^\beta$ 时按 (3769) 的证明，把 $\epsilon/4$ 改成 $\beta$。仍用两族 $(t,t,t),\ t\le X^{.4}$ 的 GRH 和大于该范围的秩二计数。每个位置至多重复 12 次，因为 $\ell^4>X,\ z^5>X$。合计损失至多
$$
             12(2X^{1-\beta}/V+63 X^{.9})<\eta N_*.
$$
若 $1<C\le X^\beta$，必有奇素数 $s\mid C$，且 $s>B$。对每个 $\ell,z,s$ 取 $m'=[m_0,s]<X$，用两族 $(m',s,s)$ 的 GRH 和 [SPLIT (3)](SPLIT.md)，单项上界为
$$
 \frac{X}{V\varphi(m_0)s^2}
   \begin{cases}1/(s-1)&s\nmid m_0,\\1&s\mid m_0\end{cases}
      +18\sqrt X.
$$
因为 $\ln(60m's^2)<4V$。第一种 $s$ 的系数和用
$\sum_{n>B}1/(n^2(n-1))\le 1/B^2$。第二种 $s$ 必整除 $K_0$，其 $1/s^2$ 之和至多 $J/V^4<1/B^2$。因 $\varphi(m_0)\ge\varphi(K_0)LZ/2$，全部主项占 $N_*$ 至多 $8\cdot2000/B^2<\epsilon/100$，余项合计至多 $18\sqrt X X^\beta L_\# Z_\#<\eta N_*$。

最后再去掉 $\tau_{\rm div}(M/(\ell K_0))>V^8$ 或 $\tau_{\rm div}(\ell-1)>V^8$。对前者写 $M=m_0 n$，用 $\tau_{\rm div}(zn)\le2\tau_{\rm div}(n)$ 和 $\sum_{n\le U}\tau_{\rm div}(n)\le U(1+\ln U)$，每对 $\ell,z$ 至多损失 $4X/(m_0 V^7)$。后者至多有 $4L/V^7$ 个 $\ell$，每个损失至多 $Z_\# X/(K_0 LZ)$。相应损失所占 $N_*$ 比例至多为 $8/(c_W V^6),16/(c_W\eta V^5)$，都小于 $\eta$。

最后如 §2.2 用两族 $(t,t,1)$、$(t,1,t)$ 的 GRH 排除单轴指标 $>X^\xi$，因为 $P^+(M)\le X^{\sigma_*}$ 仍成立。三元组重复度至多 12，额外损失至多 $24(3X^{1-\xi/2}/V+9X^{.9})<\eta N_*$。真表上选中的两项逐颗价格仍全为零，改后两轴都大于 $p^{.749}$。

仍有超过 $\epsilon N_*$ 个三元组，即至少 $X/(K_0j^4)$ 颗不同真素数。为每颗选一对 $\ell,z$，因 $K_0\ell\mid M$，每组人数至多 $X/(K_0 L)$。截到 $\lfloor H\rfloor$ 后保留比例至少 $H K_0 L/(2X)$，再分 top 至多损失 $j$ 倍。照 §2.2 改动，得所列 $|E|$ 下界和 $\widetilde C=\ell$。因 $\widetilde q\ge z>2V^2$，有 $K_0\mid\widetilde r_p$ 且 $I(\widetilde r_p)\ge 2^J\ge V^{48}$。§2.3 的 (3770) 和 $u_0\le X^{-.16}$ 仍然成立。于是
$$
      \sum_{p\in E}\widetilde{\mathcal R}^+_p
          \ge 4 V^{48} L |E|/X\ge 2V^{16}/j^5>V^{10}.
$$
这一步保留了逐颗 $I$。若预先把 $I$ 换成 1，单凭这里的个数就不能作最后的比较。

### 6.4 检验的误差

本节把 (3764)、(3765)、(3779) 中的 $d_{pp'}$ 改为下列固定权重
$$
  d^*_{pp'}=\begin{cases}
   d_{pp'}&K_0\mid\widetilde D_p,\ K_0\mid\widetilde D_{p'},\\
   1&\text{其他}.
   \end{cases}
$$
在 (3766) 的两行有非零差的项上，$d^*_{pp'}=d_{pp'}$。在这些指明的修改下，(3764) 三个右端和 (3765) 的右端依次改为
$$
    192 X^{3/2}/V^{24},\qquad 2304 X/V^{64},\qquad
    2304 X^{5/4}/V^{24},\qquad 80 X^{5/4}/V^{16}.
$$
(3779) 的三个右端相应为 $40 X^{3/2}/V^{24},100 X/V^{64},100 X^{5/4}/V^{24}$。(3766) 两个右端改为 $\sqrt X/V^{15}$ 和 $X^{-.249}$。

确实，对 $p\in E_\ell$，有 $D_0=K_0 N,\ \tau_{\rm div}(N)\le V^8$。按 (3775) 用 $d^*_{pp'}$ 求和，第一行至多 $2XV^8$。因为 $K_0\nmid\widetilde D_{p'}$ 时至多计 $X$ 个位置，其余位置有
$$
     d^*_{pp'}=K_0\sum_{d\mid N,\ d\mid\widetilde D_{p'}/K_0}\varphi(d),
              \qquad K_0d\mid M_{p'}\text{ 才能贡献}.
$$
第二行至多 $|S|XV^8/L$，因为 $p'\in E_{\ell'}$ 时必有 $K_0d\ell'\mid M_{p'}$。在 (3777) 的 CRT 计数中，第一批用模 $\ell$，其余用模 $\ell K_0d\le X$，这里 $\ell\nmid K_0 N$。由 $\tau_{\rm div}(\ell-1)\le V^8$，两批合计至多 $4XV^{16}/L$。将这三个界代入 §§3–5，得到所列的各个误差。

特别地，$\sum d^*_{pp'}B_{pp'}\le2384 X^{5/4}/V^{16}$。同阶且差非零时 $\widetilde D_p=\widetilde D_{p'}\ge X^{3/4}/4$，所以 (3766) 第一行左端至多 $9536\sqrt X/V^{16}<\sqrt X/V^{15}$。在 $E$ 上还有
$$
 I(\widetilde r_p)\le 2^J\tau_{\rm div}(N)\le2V^{56}.
$$
(3766) 第二行左端至多 $210000 X^{-1/4}V^{96}<X^{-.249}$。以上对全部 $j\ge J_k$ 成立，未令参数趋于无穷后再选择起点。

## 7. 数值与重放

在本目录执行

```sh
set -o pipefail
TMPDIR="$PWD/.work" python3 -I -B -S code/wordpairs.py | cmp - code/receipts/wordpairs.txt
```

[脚本](code/wordpairs.py) 对照 [收据](code/receipts/wordpairs.txt)。参数比较用分数，指数函数用交错级数的第 12、13 次截断。(3768) 的上界向上取至小数点后 12 位为 $.999964637591$。另以 3 种 $W_0$ 和 4 种 $t$ 检验 §6.2 的 CRT 和筛主项约分，含合数模及 $t=1$，共 612 个可逆类。

在 $(2^{15},2^{16}]$ 用 fibrekit 真惰性素数，小规模取 $\ell=7,11,13,17,19$，对可选位置依次取第一种。548 颗的局部幂次、两底的二次符号、共同阶及 top 符合预期。其中 437 颗两阶均含 $\ell$，分别核对了各阶恰除以 $\ell$。核了 299756 个有序互异对，含 90 个同阶对，按行比较 (3775)、(3777)。另取 $K_0=3,5,15$，在真 $C=1$ 且符合整除条件的 422 个首端选择上核 §6.4 的变式。

对平移群在一个坐标上的商，用模 7、11 的仿射群，对所有长度至多 5 的非空字及 7 个较长例子，核 (3772)–(3773)、(3776) 和有符号指数和。取置换表示中向量各分量之和为零的子空间，对两个位置的共轭分别穷举，使用同步代表。8226 个组合中有 204 个 $A=B=0$，有 32 个两指数和均为零而共轭均值改变，另有 1410 个混合差非零。以上是小参数恒等式和常数检验。它们既不代替大窗筛法，也不验证 GRH。
