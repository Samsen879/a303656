# 已发表的二阶递推猜想足以推出 WD3-count

## 1. 原文、量词和实际假设

M. Ram Murty、François Séguin、Cameron L. Stewart，*A lower bound for the two-variable Artin conjecture and prime divisors of recurrence sequences*，Journal of Number Theory **194** (2019), 8–29，[DOI](https://doi.org/10.1016/j.jnt.2018.06.017)，[作者提供的期刊原页](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/murty-seguin-stewart.pdf)，Git blob `a6b4f7ab603c40864c4f6ac6a1cfb6ba1200eba4`。核过印刷页 10–11（PDF 页 3–4）。**Conjecture 1.4** 原文如下，仅把印刷的公式转写为 TeX。

> There exist positive numbers $C_1$ and $C_2$, which depend at most on $a,b,\alpha$ and $\beta$, such that if $\{u_n\}_{n=1}^{\infty}$ is a non-degenerate binary recurrence sequence, then
>
> $$
> C_1 N\log N\le \omega\left(\prod_{\substack{n=1\\u_n\ne 0}}^N u_n\right)\le C_2 N\log N.
> $$

按 p.11 §2 (2.1)，$r,s,u_0,u_1$ 为整数，$r^2+4s\ne0$，$u_n=ru_{n-1}+su_{n-2}$（$n\ge2$）。设 $\alpha,\beta$ 为 $x^2-rx-s$ 的根，则 $u_n=a\alpha^n+b\beta^n$，$a=(u_0\beta-u_1)/(\beta-\alpha)$，$b=(u_1-u_0\alpha)/(\beta-\alpha)$。非退化即 $ab\alpha\beta\ne0$ 且 $\alpha/\beta$ 非单位根。$\omega$ 计**不同**素因子。这里的小写参数均为原文局部记号，和表的 $r,s$、THIN 的 $a$ 无关。

下面只假设该猜想对**一条指定递推的上半部**。给出完整量词，以免一般陈述未单列小 $N$ 的歧义。

> **(MSS₉)** 存在实常数 $K>0$ 及整数 $N_0\ge2$，使得对每个整数 $N\ge N_0$，
> $$
> \omega\left(\prod_{n=1}^N\frac{9^n-1}{8}\right)\le K N\log N .
> $$

这是逐项直接实例化，不作换底外推。取 $r=10,s=-9$，判别式 $64$，$u_0=0,u_1=1$，$\alpha=9,\beta=1,a=1/8,b=-1/8$。有 $ab\alpha\beta=-9/64\ne0$，$\alpha/\beta=9$。所有 $n\ge1$ 的项是正整数 $1+9+\cdots+9^{n-1}$。原文没有另写 $N$ 起点。本例 $N=1$ 时两端与中项都为 0，任意有限个 $N\ge2$ 可通过增大 $K$ 吸收。使用归一化的首项还使这个端点无需任何例外。

## 2. 条件结论（P-WD3-18 · CONDITIONAL）

假设 **(MSS₉)**。对每个固定 $0<v\le.001,\ u=v/12$，取 [WD3 §1](WD3.md) 的 $Y,T,N_v(X)$，则只要 $N=\lfloor Y\rfloor\ge N_0$，
$$
 \boxed{\quad
 N_v(X)\le \omega\left(\prod_{n=1}^N\frac{9^n-1}{8}\right)
             \le K N\log N\le K Y\log Y=o_v(T).
 \quad}                                                         \tag{20}
$$
故同一原始请求口径下，LAST、THIN 的全部这些表对充分大 $X$ 满足 (JZ2)。没有使用随机抽表、GRH 或 (N)。$K,N_0$ 未知，原猜想不给有效起点。

**证明。** 只需 $3<\ell$ 为素数且 $h_\ell=\operatorname{ord}_\ell 9\le Y$。这样 $\ell\mid 9^{h_\ell}-1$，$\ell\nmid8$，所以它确实整除乘积中第 $h_\ell$ 项。$\omega$ 天然去重，没有乘以阶的倍数个数。事实上 $N\ge2$ 时中间的 $\omega$ 恰为
$$
       1+\#\{\ell>3\ \text{素数}: h_\ell\le N\}.
$$
因 $\ell>3$ 整除第 $n$ 项等价于 $h_\ell\mid n$，3 永不出现，2 整除 $u_2=10$。此处仅用 WD3 的必要条件，因而涵盖全部阶区间、两个截点、惰性、同阶、负号和素因子形状。

写 $V=\log X,b_0=1/2+3v/4,\delta=97v/60$。归一化右边至多 $K b_0 V e^{-\delta V}\le 2K b_0/(\delta^2 V)$。故 $X$ 还满足 $X^v\ge2^{120}, V>2Kb_0/\delta^2$ 时已与 WD3 §4 保证的下界 $T$ 矛盾。这只是给定一张满足假设的表的条件起点。没有要求对 $v\downarrow0$ 一致。

**备查的独立代入。** 原猜想的上半部若单独适用于 $u'_n=9^n+5$ 的大 $N$，也足以得到 (20) 的数量级。此时 $r=10,s=-9,u'_0=6,u'_1=14,a=1,b=5,\alpha=9,\beta=1$，非退化。每颗真见证满足 $5^d=-1$，$d$ 奇，所以 $-5$ 的阶是 $d$，和 9 生成同一群。故在 $1\le n\le d$ 有唯一的 $9^n=-5\bmod\ell$，$\ell$ 整除该项。这一代入用到符号，和 [TABLE §4](TABLE.md) 的方向计数相容。主结论只用 (MSS₉)。

## 3. 猜想需要用到多少（P-WD3-19 · PROVED）

令 $F_9(N)=\omega(\prod_{1\le n\le N}\frac{9^n-1}{8})$，即 (MSS₉) 中的计数。对固定 $v$，仅以下规模已足够
$$
 F_9(N)=o_v(N^{1+\delta/b_0}),\qquad
 \frac{\delta}{b_0}=\frac{97v}{30(1+3v/2)} >3v .
$$
因 $Y^{1+\delta/b_0}=T$，直接由 (20) 的第一步可知。特别，$F_9(N)=O_v(N^{1+3v})$ 够用。如果要用**同一函数**解决所有 $v$，则 $F_9(N)\le N^{1+o(1)}$ 足够。所有这些单底数上界均未在这里无条件证明，且会多计不满足 (S) 的素数。无条件部分见 [ARITHMETIC §§3–4](ARITHMETIC.md)，尤其是 (7) 的等价平均和 (9) 外全部贡献的上界。

## 4. 小规模整项核验（P-WD3-20 · FINITE COMPUTATION）

从本目录运行 `python3 -I -B -S code/mss.py`。逐个 $n\le31$ 对 $3^n-1,3^n+1$ 分开用不超过 5300000 的素数试除，余因子逐一满足平方界。合并同素数的指数再减去分母的三次 2，检查乘回 $u_n$。不将各项的 $\omega$ 相加。

|$N$|1|2|5|10|15|20|25|30|31|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$F_9(N)$|0|2|7|16|28|40|55|71|76|
|其中 $\ell>3$ 惰性|0|0|2|4|9|14|22|27|30|

对 $3<p\le10^5$ 的所有素数直接迭代 $u_n=9u_{n-1}+1$ 至 64 项，共 98 个素数命中，前 31 项命中的 53 个与全分解的交集一致。对 [NUMERICS](NUMERICS.md) 中 $d\le10^5$ 的 3615 个本原带符号惰性配对，逐颗核 $9^d=1\bmod 8\ell$ 及 $25^d=1\bmod 24\ell$。对 $d\le2001$ 的 106 个配对逐个 $1\le n\le d$ 核 $9^n+5$ 有且只有一次整除，且 $(n,d)=1$。这些都是条件推导的程序核验，**不证明**任意大的 $N$ 上有统一常数 $K$。
