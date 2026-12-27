# 对照标准假设与可核的分辨率

## 1. 文献界线（UNRESOLVED）

这里记录的是与 (E1)–(E7)、U 直接有关的出处，不作穷尽性宣称。公开原文的访问记录见 [LOG.md](LOG.md)。**下表每条外部文献均为本次 UNVERIFIED**，没有把二手核对算作本次已核，也没有任何一条用于本目录 PROVED 的依据。具体陈述按仓库内可读的 [W4-R01-S3 §6](../../wave4/rounds/R01/S3-L-LIT/report.md) 和 [W4-R03-S4 §9](../../wave4/rounds/R03/S4-R-D-ARITH/original/W4-R03-S4-report.md) 交叉标引。没有把工作假设 U、$S_=$、$S_{160}$ 归给这些作者。

| 出处和原文定位 | 所讨论的假设、量与缺口 |
|---|---|
| Y. Bugeaud, P. Corvaja, U. Zannier (2003), [*An upper bound for the G.C.D. of $a^n-1$ and $b^n-1$*](https://doi.org/10.1007/s00209-002-0449-z), Math. Z. 243, 79–84。**原定理编号未核，UNVERIFIED**。 | dossier §5.3 所记范围为固定乘法独立整数 $a,b>1$、每个 $\epsilon>0$、充分大 $n$ 的 $\log\gcd(a^n-1,b^n-1)<\epsilon n$。没有可接入的最后例外界。即使起点已知，这种量级也不自动给 (E7)。 |
| P. Corvaja, U. Zannier (2005), [*A lower bound for the height of a rational function at S-unit points*](https://arxiv.org/abs/math/0311030), Monatsh. Math. 144, 203–224，作者版 p.2，Corollary 1、(1.3)。**UNVERIFIED**。 | R01/S3 记有限生成 $\Gamma\subset\mathbb G_m^2(\overline{\mathbb Q})$、$\epsilon>0$，其乘法独立点除有限例外外满足相应 log-gcd 高度界。取 $\Gamma=\langle(9,1),(1,25)\rangle$ 涉及 $\log\gcd(9^a-1,25^b-1)<\epsilon\max(a\log9,b\log25)$。既未得到 U 的逐阶计数，也未给有效前缀。 |
| C. Pomerance, I. E. Shparlinski (2002), [*Smooth Orders and Cryptographic Applications*](https://math.dartmouth.edu/~carlp/PDF/paper128.pdf), ANTS V, LNCS 2369, 338–348，§3 Theorem 3 p.344。**UNVERIFIED**。 | R03/S4 记录原定理计奇素数 $p\le x$ 中 $\operatorname{ord}_p2$ 为 $y$-smooth 者，$u=\log x/\log y$，上界 $\ll\pi(x)u\rho(u/2)/\log(2u)$，$\rho$ 是 Dickman 函数。R01/S3 的下端写为 $\exp(\sqrt{\log x\log\log x})$，R03/S4 后核记为 $\exp(\sqrt{\log x}\log\log x)$，上端均为 $x$。仅按两者交集讨论，即 $x$ 足够大时用后一范围。均不能直接固定 $y$ 后让 $x$ 无界，或把素数计数当成 $1/H$ 质量。此处不据此改判任何冻结结果。 |
| F. Pappalardi (1996), [J. Number Theory 57, 207–222](https://papparnta.github.io/pappa/papers/J_Num_Theory_57_1996.pdf#page=2)，Lemma 1.2 p.208。**UNVERIFIED**。 | R01/S3 记正的乘法独立生成元，避开完全平方、$\pm1$，rank $d$ 与 $t$ 满足 $d t^{-1/d}$ 有界。约化群阶 $\le t$ 的素数计数上界量级为 $(t^{1+1/d}/\log t)(2^d/d)\sum_i\log a_i$。取 $3,5$ 后平方像阶为 $D$，与原阶至多差因子 2。$d=2$ 的累计 $t^{3/2}$ 量级容许 (E7) 的集中。 |
| P. Erdős, M. R. Murty (1999), [*On the order of $a$ (mod $p$)*](https://mrammurty-ai.github.io/erdos-ram.pdf), CRM Proc. Lecture Notes 19, 87–97，Theorems 1–2，作者稿 pp.1–2。**UNVERIFIED**。 | R01/S3 记固定整数 $a>1$ 或固定 rank $d$ 的有限生成有理数乘法群，正函数 $\epsilon(x)\to0$，去掉 $o(x/\log x)$ 个素数及坏约化后，阶分别大于 $p^{1/2+\epsilon(p)}$ 或 $p^{d/(d+1)+\epsilon(p)}$。稀疏例外可以支配按阶倒数加权的平方和。 |
| P. Kurlberg, C. Pomerance (2013), [Algebra & Number Theory 7, 981–999](https://doi.org/10.2140/ant.2013.7.981)，Theorem 2，定稿 §1.1。**UNVERIFIED**。 | R01/S3 所记 GRH 涉及 $\mathbb Q(\zeta_k,g^{1/k})$ 的 Dedekind zeta，$g\in\mathbb Q\setminus\{0,\pm1\}$，坏约化处阶置 1。单底数阶在 $p\le x$ 的算术平均为 $c_g x/2$ 加低阶项。这不直接控制精确双阶的重复次数。 |
| C. Debry, A. Perucca (2016), [*Reductions of algebraic integers*](https://arxiv.org/abs/1312.6620), J. Number Theory 167, 259–283，作者稿 Theorem 22 p.9。**UNVERIFIED**。 | R01/S3 记录数域 $K$、有限生成 $G\le K^\times$ 及一个固定素数 $\ell$，计约化群阶与 $\ell$ 互素的素理想自然密度，略坏约化。固定一个 $\ell$ 的密度没有给出 top 的全范围统一误差。 |

实际可用的有效输入除本次证明外只有固定版本仓库证据。没有核实到可直接证明 $S_=$、$S_{160}$ 或 U 的外部定理。

## 2. 逐字写明的标准假设（UNRESOLVED）

**GRH$_{9,25}$**　对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，令 $\zeta_m=e^{2\pi i/m}$，取正实根 $9^{1/u},25^{1/v}$。对两个数域
$$
 \mathbb Q(\zeta_m,9^{1/u},25^{1/v}),\qquad
 \mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})
$$
的 Dedekind zeta 函数，所有实部严格介于 0 与 1 的零点的实部均等于 $1/2$。

这是本文检验的标准零点假设。没有加入任何关于精确阶计数、稀疏例外独立性、最后例外起点或均匀误差常数的假设。**能否仅由此推出本次的算术命题，仍 UNRESOLVED。** 下节只检验把问题压缩成若干类整除计数再给出各自误差的做法，不断言 GRH 的逻辑独立性。

设 $J_3(p)=(p-1)/h_p,\ J_5(p)=(p-1)/g_p$，用全指数，故真实惰性素数两者都为偶数。定义
$$
 A_{u,v}(x;S)=\#\{p\le x:\ p\in S,\ u\mid J_3(p),\ v\mid J_5(p)\}
$$
其中 $S$ 是任意预先指定的素数筛选集，可包括惰性条件、同余条件或一个值域。$u\mid J_3(p)$ 当且仅当 $u\mid p-1$ 且 9 是模 $p$ 的 $u$ 次幂，因为在循环群里取任意生成元写 $9=g^d$ 则 $J_3(p)=\gcd(d,p-1)$。另一轴同理。这是涉及根式扩域的原因。以下不用外部的 Chebotarev 误差公式。

## 3. 每个高指数计数只差一个原子仍可超支（P-NTAIL-09，NEGATIVE STRUCTURAL）

**形式模型。** 保留真实惰性素数 $p$ 和其大小、同余类。允许给每个 $p$ 指派两个整除 $(p-1)/2$ 的奇阶 $h',g'$，以 (9) 的纯算术公式计算费用。在 $p\le10^{15}$ 上必须等于真实阶。在任意固定 $S$ 上用指派的阶定义 $A'_{u,v}$。作为先验甚至给出
$$
 A_{u,v}(x;S)\le A'_{u,v}(x;S)\le A_{u,v}(x;S)+
 \mathbf1_{\max(u,v)>10^8} \tag{G1}
$$
对**每个** $x,u,v,S$ 成立。只讨论从 (G1)、前缀真值和阶整除性推上界的方法。模型在更大的 $p$ 上不要求 $9^{h'}=25^{g'}=1\bmod p$，也没有声称修改后的阶对应另一个固定底数对。

**构造。** 令 $N=5\cdot3^{13}=7971615$。取 $10^8<q\le1.1\cdot10^8$ 中按升序前 1024 个符合下列条件的素数。记 $M=Nq,\ p=2M+1$，要求对 $a=9,25$ 都有
$$
 a^M=1\bmod p,\qquad
 \gcd(a^{M/r}-1,p)=1\quad(r=3,5,q).
$$
这些有限整数条件的成功记录见 §4。它们同时证明 $p$ 是素数。任一素因子 $p'$ 上两个阶都为 $M$，因所有一次删因子都失败。故 $p'\ge M+1>\sqrt p$，不可能有合数 $p$。$M$ 奇，所以 $p$ 惰性。每个 $p$ 的真实两个阶均为 $M$，联合全指数对为 $(2,2)$。

只把这 1024 个素数改成 $h'=g'=N$。全指数对改为 $(2q,2q)$，旧整除条件全保留。能增加的 $(u,v)$ 正好为 $\{1,2,q,2q\}^2\setminus\{1,2\}^2$。不同 $q$ 的这些集合互不相交。所以每个 $(u,v)$ 至多增加 1，且必有一维大于 $10^8$。任意 $x,S$ 只会继续减少差值。这就证明 (G1)。全部改动素数满足 $10^{15}<p<2^{51}$，它们的对数乘积甚至小于 $51\cdot0.7\cdot1024<N/200$。

现在所有这些项都在 top 5，$H=N,L=5,r=3^{13}$，(E4) 的每个有序项等于 $1/(5N)$。乘上两个 $4/3$，已得
$$
 \frac{16\cdot1024^2}{45N}
 =\frac{16777216}{358722675}>0.0467693211>0.044 .
$$
真实阶时这一组的 top 分别为互异的 $q$，只有对角，费用为 $\sum_q(4/3)^2/(Nq^2)<10^{-15}$。而形式计数也违反 U 和 $S_{160}$，因为 $1024>10\log(2N)$ 且相等阶上 (E3) 不损失。该例子在全部数值阈值以外，没有改动 round 3。

**解释。** 所以即使只给每个大指数的联合整除计数放宽一单位、其余小指数完全精确，也不能在本形式类中推出 T。任何逐坐标区间若包含 (G1) 的整个误差盒，同样不足。例如在真实值周围留 $\sqrt x$ 级余量，此扰动在每一维都不可排除。若某个具体上界以主项为中心而非真值为中心，不能不检查余量就称其包含整个盒。这里没有声称每个可能的显式 GRH 推论都符合这一条件。若已掌握逐个素数的精确原生同余，可立即排除本构造，因为 $9^N\ne1\bmod p$。缺口正是如何有效利用这种原生性。

## 4. 构造的重放（P-NTAIL-09 的有限见证）

`python3 -I -B code/resolution.py` 直接筛 $q$，对全部入选者检验上述幂和 gcd，一次取一个 $q$，每 64 项另用 fibrekit 核对阶。首末 $(p,q)$ 为 $(1594324163855791,100000073)$ 和 $(1604931003456031,100665361)$。逐行以 ASCII 写 `p,q` 再换行的 SHA-256 为 `0e744a12967e1647c077e8b23fab3358675c687410783421c9f498535257d135`。共 12288 个发生改变的有序参数对，最大改变为 1。真实费用乘 $10^{28}$ 向下取整为 226871814。构造用有理数比较，不依赖任何素数分布定理。
