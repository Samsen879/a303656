# 保留小素数折扣的互补约数

## 1. 小模数时也只付一次对数（P-GRH-34 · CONDITIONAL）

本篇唯一额外假设为

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

实际只在 (132) 调用 $\zeta_{\mathbb Q}$ 的 RH，即 $(1,1,1)$ 第一族。令 $X>1,\ V=\log X\ge160$。选表中任意一行，存在只依赖 $V$ 和该行的非负权 $c$，支撑在 $d\le X^\eta$ 的奇平方自由数上，满足
$$
 \boxed{\quad
 I(n)\le\sum_{d\mid n}c(d)\quad(1\le n\le X,\ n\text{ 奇}),\qquad
 \sum_d\frac{c(d)}{\varphi(d)}\le S_\eta V .
 \quad}                                                          \tag{131}
$$

| $\eta$ | $N$ | $\beta$ | $S_\eta$ | $\eta$ | $N$ | $\beta$ | $S_\eta$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .46 | 1 | 1.9 | .50 | .34 | 4 | 1.7 | 6.8 |
| .44 | 1 | 1.1 | .87 | .32 | 5 | 1.9 | 13.4 |
| .42 | 2 | 1.8 | .99 | .30 | 6 | 2.0 | 32 |
| .40 | 2 | 1.4 | 1.56 | .28 | 8 | 2.2 | 90 |
| .38 | 3 | 1.7 | 2.19 | .26 | 10 | 2.4 | 370 |
| .36 | 4 | 1.9 | 3.80 | .24 | 12 | 2.5 | 2500 |

这里的 $I$ 是原 schedule C。相较 [EARLY §1](EARLY.md)，起点变小且常数下降，但不再上控 $2^{\omega(n)}$。

### 1.1 加权的两个 Euler 估计

对奇平方自由数定义 $g(d)=\prod_{\ell\mid d}(I(\ell)-1)$，小素数 $3\le\ell\le31$ 每颗贡献 $1/3$，其余为 1。以下 $d$ 均限奇平方自由数。置 $B(z)=\sum_{\ell\le z}\log\ell/\ell$（含 2），$P(z)=\prod_{3\le\ell\le z}(1+g(\ell)/(\ell-1))$，$\ell$ 始终取素数。需要
$$
 \begin{split}
  B(t)-\log t&\ge-1.52\quad(t\ge1),\\
  B(z)-\log z&\le-1.12,\qquad
           \log P(z)-\log\log z\le-.83 \quad(z\ge e^4).
 \end{split}                                                       \tag{132}
$$
在 $Q=2^{16}$ 之前，以素数左右极限和端点检查，见 §1.4。$-1.33<B(Q)-\log Q<-1.32$，$\log P(Q)-\log\log Q<-.875$。取 $z\ge Q$，按 [DYADIC (121)](DYADIC.md) 对 $\zeta_{\mathbb Q}$ 使用 RH。将 $\int_{(Q,z]}d\psi(t)/t$ 与对数比较，用分部求和，误差至多 $.45(5 Q^{-1/4}-3z^{-1/4})<.141$。高次幂总量至多
$$
        \frac{2\theta(256)}Q+\frac{257}{256}\frac{1+\log256}{256}<.039 ,
$$
其中 $\theta$ 是素数对数和。对 $\ell\le256$ 从超过 $Q$ 的首幂求和，对更大素数用 $\sum_{n>256}\log n/(n(n-1))$，并用 EARLY (65) 所引 $\theta(t)\le1.6t$。故 $B$ 的两界成立。对 $B(z)-B(Q)$ 的上界再以 $1/\log z$ 分部求和，$\log P(z)-\log\log z$ 的增量至多 $.141/\log Q+1/Q$，得 (132)。

有两条推论。
$$
 \begin{split}
 \sum_{d\le y}\frac{g(d)}{\varphi(d)}
      &\le .242(\log y+4.2) \quad(y\ge e^{32}),\\
 \prod_{3\le\ell\le z}\left(1+\frac{g(\ell)\ell^{s}}{\ell-1}\right)
      &\le(\log z)\exp(-.83+E(\beta)),\quad
           z\ge e^4,\quad 0<\beta\le 5/2,\quad s=\beta/\log z .
 \end{split}                                                       \tag{133}
$$
第一条令 $U=\prod_{\ell\le31}\ell,\ \alpha=\varphi(U)/U$。分出整除 $U$ 的部分，用 $b/\varphi(b)=\sum_{a\mid b}\mu^2(a)/\varphi(a)$，$\mu$ 为 Möbius 函数。左端至多
$$
 P(31)\prod_{\ell>31}(1+1/(\ell(\ell-1)))
                \sum_{b\le y,(b,U)=1}1/b .
$$
上式 $b$ 放开平方自由限制。前两个因子乘 $\alpha$ 至多 $P(31)e^{1/31}\alpha<.242$。对最后的和 inclusion–exclusion，各 $m\mid U$ 用 $|H_{\lfloor y/m\rfloor}-\log(y/m)-\gamma|\le2m/y$，由调和数的积分夹逼和 $y/m>2$ 得出。故至多
$$
 \alpha\left(\log y+\gamma+\sum_{\ell\le31}\frac{\log\ell}{\ell-1}\right)
                     +4096/y
 <\alpha(\log y+4.2).
$$
只用 $\gamma\le1$。

第二条中 $E(\beta)=\sum_{j\ge1}\beta^j/(j\cdot j!)$。左侧对数减 $\log P(z)$，用 $g(\ell)/(\ell-1+g(\ell))\le1/\ell$，至多 $\sum_{3\le\ell\le z}(\ell^s-1)/\ell$。以递增的 $(t^s-1)/\log t$ 对 $B$ 分部求和，用 (132) 的上端上界和全程下界。减去素数 2 的贡献至少 $s\log2/2$，得
$$
 E(\beta)+\frac{.4(e^\beta-1)-(1.52+(\log2)/2)\beta}{\log z}
 \le E(\beta).
$$
括号在 $\beta=5/2$ 为负，由 $(e^\beta-1)/\beta$ 的单调性即得。

### 1.2 从等概率分配到原权重

令 $\delta=1-2\eta$。依 EARLY §1.1，在 $\operatorname{rad}(n)$ 上从大到小去除 $k$ 颗素数，余积 $R$ 第一次不超过 $X^{2\eta}$ 就停。给每个支撑中的 $d$ 初始权 $2^{N+1}g(d)$。在 $R$ 的素因子中各以概率 $1/2$ 独立选入，得到 $d_0$；再把已入选的小素数 $\ell\le31$ 独立以概率 $1/2$ 删去，得 $d$。这时 $\Pr(d=e)=g(e)/I(R)$ 对 $e\mid R$ 成立。因 $d\le d_0$，至少一半概率在 $\sqrt R$ 左侧（包括等号）。$I(n)\le2^k I(R)$，故 $k\le N$ 时初始权已足够。

若 $k>N$，令 $z=X^{\delta/(k-1)}$。每个留存素因子及最后去掉的一颗都不超过 $z$，且 $2\eta V-\log z<\log R\le2\eta V$。若 $z<e^4$，则 $\log R\le\theta(54)<45$ 而 $2\eta V-4\ge72.8$，矛盾。于是只需对 $k>N,\ \log z\ge4$ 的有限项加权。对 $R>1$，事件 $A=\{d_0\le\sqrt R\}$ 的概率为 $1/2$。依互补对称及 EARLY §1.1 的方差，
$$
 \mathbb E(\log d_0\mid A)\ge
   \tfrac12\log R-\tfrac12\sqrt{2\eta V\log z}.
$$
每颗小素数条件于 $A$ 的入选率至多 $1/2$，因去掉它给出从含它到不含它的单射。因此
$$
 \mathbb E(\log d_0-\log d\mid A)\le
                 \tfrac14\sum_{3\le\ell\le31}\log\ell<6.34.
$$
令 $t_k=\eta(k-1)/\delta$，
$$
 H_k=t_k-\tfrac12-\tfrac12\sqrt{2t_k}-6.34(k-1)/(\delta V).
$$
在 $A$ 上 $d\le X^\eta$，且上式给 $\mathbb E(\log d\mid A)\ge H_k\log z$。由 Jensen，在支撑内预先加
$$
        2^{k+1}e^{-\beta H_k} g(d)d^{\beta/\log z}
                                      \mathbf1_{P^+(d)\le z}
$$
即足以覆盖此 $k$ 的情形。所有权同时预加，$P^+(1)=1$。

### 1.3 总费用

以 $t=\eta N/\delta$，$H=H_{N+1}$ 以及
$$
 \rho=\frac\beta\delta\left[\eta\left(1-\frac1{2\sqrt{2t}}\right)
                          -6.34/V\right]-\log2
$$
计。$H_k$ 为 $k$ 的凸函数，$\log z$ 递减。应用 (133) 并从 $k=N+1$ 求几何上界，得到
$$
 \frac1V\sum_d\frac{c(d)}{\varphi(d)}
 \le 2^{N+1}\cdot .242(\eta+4.2/V)
   +\frac{2^{N+2}\delta}{N(1-e^{-\rho})}
                          \exp(-.83+E(\beta)-\beta H).
                                                                    \tag{134}
$$
右侧在 $V=160$ 最大，各行 $\rho>0$，代入即 (131)。

### 1.4 检查

本目录运行 `python3 -I -B -S code/discount.py`。沿用有理对数、指数和根式上下夹逼。$Q$ 以内在素数处核上界、左极限核下界，$e^4$ 的乘积取到 53；网格所得下界不小于 $-1.33000$，两个上界不大于 $-1.12503,-.83823$。十二行参数及常数通过。另在至多五颗小素数、五颗大素数时枚举 22931 条选取及删减路径，核对最终分布与条件期望损失。
