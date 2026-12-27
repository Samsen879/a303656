# 真正需要的算术平均

## 1. 允许的阶有多少（P-WD3-07 · PROVED）

沿用 [WD3 §1](WD3.md) 的 $v,u,C,Y,L_0,H,T,\mathcal D_v(X)$。另记 $V=\log X$，$b=1/2+3v/4$，$m=\lceil b/v\rceil$。对每个固定 $0<v\le.001$，若 $V\ge480m/v$，则

$$
 c_v\frac{Y}{V}\le\#\{d\in\mathcal D_v(X):e^{-24}Y<d\le Y\}
 \le|\mathcal D_v(X)|\le C_v\frac{Y}{V},
 \quad
 c_v=\frac{12e^{-24}}{(80m)^{m-1}(m-1)!},\qquad C_v=\frac{8e^{27}}{5u}.
 \tag{5}
$$

特别，$\sum_{d\in\mathcal D_v(X)}d$ 在 $e^{-24}c_vY^2/V$ 与 $C_vY^2/V$ 之间。**素因子区间在此只带来对数级的计数节省**，尽管常数对小 $v$ 很小。

只用 [GROWTH §2「初等素数和」](../n-tail-20261213/GROWTH.md) 和其引用的阶乘估计。对 $t\ge1$，$|\sum_{3\le p\le e^t}(\log p)/p-t|\le6$，且 $\sum_{p\le z}\log p\le 8z/5$。以下 $p$ 均取素数。

上界把 $d$ 写成 $nq$，$q$ 为最大素因子。给定 $n$，因 $\log q>uV$，至多 $8Y/(5nuV)$ 个选择。所有 $n$ 的倒数和至多

$$
 \prod_{X^u<p\le X^{2.15v}}(1+1/p)
 \le\exp((2.15v V+6)/(uV))<e^{27}.
$$

下界取 $w=b/m$，有 $.99v<w\le v$。从

$$
  w-v/(10m)<\frac{\log p}{V}\le w-v/(20m)
$$

取 $m-1$ 个不同素数作积 $n$。小段的两个端点乘 $V$ 之差至少 24，素数倒数和至少 $(vV/(20m)-12)/(vV)\ge1/(40m)$。每次排去已用过的至多 $m$ 个素数，损失至多 $me^{-uV}\le1/(80m)$。确实 $uV\ge40m$，$e^{40m}>(40m)^3/6>80m^2$。故不同 $n$ 的倒数和至少 $(80m)^{-(m-1)}/(m-1)!$。

给定 $n$，取 $Q=Y/n$。$\log Q/V$ 落在 $[w+(m-1)v/(20m),w+(m-1)v/(10m))$。所以 $e^{-24}Q<q\le Q$ 上每个素数的对数坐标都大于 $w$ 且小于 $2.15v$。此段 $\sum(\log q)/q\ge12$，每项至多 $Ve^{24}/Q$，有至少 $12e^{-24}Q/V$ 个选择。所得 $nq$ 均不同，因 $q$ 由最大素因子恢复。又 $(b-1/3-1.5v)V>24$，故 $nq>C$。相加即 (5)。

## 2. 独立模型可以严格做到的事（P-WD3-08 · PROVED）

这里只证明一条**显式和式的上界**。对照 [NUMERICS §3](NUMERICS.md) 的启发式解释，令

$$
 \mathcal M=\sum_{d\in\mathcal D_v(X)}
 \sum_{\ell>L_0,\ \ell\equiv1\bmod 2d\ {\rm prime}}
                  \frac{4\varphi(d)^2}{(\ell-1)^2}.
$$

即使去掉惰性、符号和上截点，仍有

$$
 \mathcal M\le \frac{128 C_v}{(31/20)v}
      \frac{X^{1/2-.8v}}{V^2}\qquad(X\ \text{充分大}).
 \tag{6}
$$

用 M. Ram Murty、François Séguin (2019)，[J. Number Theory 201, 1–22，Theorem 2.4，p.6](https://github.com/mrammurty-ai/mrammurty-ai.github.io/blob/main/murty-seguin-jnt.pdf)，原页已核。其 Brun–Titchmarsh 表述为固定 $\theta<1$，$d'<x^\theta$，$x$ 充分大时

$$
 \sum_{p\le x,\ p\equiv1\bmod d'}\log p\le
      2x\log x/(\varphi(d')\log(x/d')).
$$

对 $L=2^j L_0$，$j=0,1,\ldots$，取 $x=2L,d'=2d,\theta=1-v$。因为 $(1-v)(1/2+2.3v)-b=v(1.05-2.3v)>0$，故 $2Y<(2L_0)^\theta$ 对上述起点成立。$\varphi(2d)=\varphi(d)$，$\log(x/d')=\log(L/d)\ge(31/20)vV$。每段 $(L,2L]$ 至多 $8L/(\varphi(d)(31/20)vV)$ 颗，因 $\log(2L)/\log L\le2$。每项至多 $16\varphi(d)^2/L^2$，甚至用 $\ell-1\ge L/\sqrt2$ 得 $8\varphi(d)^2/L^2$（$L\ge4$）。对段相加，乘因子 2，再用 (5) 与 $Y^2/L_0=X^{1/2-.8v}$ 即得 (6)。本式沿用所引表述“充分大”的起点，未数值化。

若只要幂次，在 $L_0\ge8Y$ 时完全不用分布定理。对每个 $d$ 以 $\ell=2de+1$ 代换，用全体整数 $e>\lfloor(L_0-1)/(2d)\rfloor$，得内和至多 $1/\lfloor(L_0-1)/(2d)\rfloor\le4d/L_0$，故 $\mathcal M\le4Y^2/L_0$。无论哪一式都没有给出真实指示函数被这些小权重控制的依据。

**复核。** 用 `python3 -I -B -S code/window.py` 检验五组参数、(5)–(6) 各段的指数和一个缩小的素因子区间中 298 个不同乘积的最后素数恢复。解析证明覆盖全部 $v$。

## 3. 去掉全部素数截点，保留准确阶（P-WD3-09 · PROVED）

令
$$
 A_d=\gcd(\Phi_d(9),\Phi_{2d}(5)),\quad
 W(d)=\omega_3(A_d),\qquad
 \omega_3(n)=\#\{\ell>3:\ell\mid n,\ \ell\text{ 素},\ \ell\equiv3\bmod4\}.
$$
每颗只算一次。对固定参数和 $X^u>5$，有精确误差界
$$
 0\le \sum_{d\in\mathcal D_v(X)} W(d)-N_v(X)
       \le L_0+44Y^{3/2}/H=o_v(T).                              \tag{7}
$$

**没有混入非本原因子。** 这里 $d>C>X^{4.3v}\ge P^+(d)^2$。若 $\ell\mid d$ 且 $\ell\mid\Phi_d(9)$，写 $d=\ell m$，由无平方因子，$\ell\nmid m$。恒等式 $\Phi_m(t^\ell)=\Phi_m(t)\Phi_{\ell m}(t)$ 来自比较复数根的阶。模 $\ell$ 消去非零多项式 $\Phi_m(t)$，得 $\Phi_{\ell m}(t)\equiv\Phi_m(t)^{\ell-1}$。于是 $\ell\mid\Phi_m(9)$。由 $t^m-1$ 在 $\mathbb F_\ell$ 上无重根，各分圆因子两两互素，9 的阶恰为 $m$。但 $m=d/\ell>\ell$，矛盾。故这样的 $\ell$ 不存在。这一步在小规模上不能省略，如 $d=21$ 时 $7\mid A_d$ 而 $h_7=g_7=3$。

对 $\ell>3$ 惰性，$\ell\nmid2d$ 时用同一无重根判别（亦见 Murty–Séguin 2019，Proposition 2.1，p.5，条件 $p\nmid ma$）。则 $\ell\mid A_d$ 当且仅当 $h_\ell=d$ 且 $\operatorname{ord}_\ell5=2d$，正好等价于 $h_\ell=g_\ell=d$ 且 $5^d=-1$。每颗在不同 $d$ 间自动不重复。因此 $\sum W(d)$ 也等于 $\omega_3(\prod A_d)$。按 [WD3 §4](WD3.md) 只需删去 $\ell\le L_0$ 和 $\log\ell>H$，便得 (7)。尤其此处不用不同 $d$ 的 log-gcd 按素数去重，也不用控制任何高素数幂。

**精确的算术命题 S。** 对每个固定 $0<v\le.001$，当 $X\to\infty$，要求
$$
 \boxed{\quad
 \frac{1}{|\mathcal D_v(X)|}\sum_{d\in\mathcal D_v(X)}
       \omega_3\!\left(\gcd(\Phi_d(9),\Phi_{2d}(5))\right)
       =o_v\!\left(X^{97v/60}\log X\right).
 \quad}                                                        \tag{S}
$$
由 (5)、(7) 以及 $T/Y=X^{(71/30-3/4)v}=X^{97v/60}$，**(S) 与 WD3-count 等价**。命题本身仍是 UNRESOLVED。它去掉了所有素数大小筛选，也不用查斜率、离散对数、阶或判二次特征。对任一固定 $v$，把和式中 $d$ 的下限删去、改取同样素因子条件下的全部 $1<d\le Y$，以其自身项数归一，仍为等价命题。事实上 $d\le C$ 的本原因子按联合阶高度至多 $44 C^{3/2}$ 颗。非本原因子必整除 $d$，一共至多 $C/u$ 项。新增阶的个数至多 $C=o_v(Y/V)$。这里的“本原”专指 $\ell\nmid d$ 的惰性因子。

还可取 $R=X^v$，$B=1/(2v)+3/4$。同一个问题是对每个固定 $B\ge 2003/4$，在 $1<d\le R^B$、无平方因子、素因子全在 $(R^{1/12},R^{43/20}]$ 中求 $W(d)$ 之和，要求 $o_B(R^{B+97/60})$。此写法里的 $R$ 和 $X$ 仍用同一变量代换。若原问题只让 $X$ 取整数，按该子序列读此式即可。

**如果偏好 log-gcd。** 对 $d\in\mathcal D_v(X)$，每个带符号惰性因子至少 $2d+1$，故 $W(d)\log(2d+1)\le\log A_d\le\log B_d$，其中 $B_d=\gcd(\Phi_d(9),\Phi_d(25))$。于是只需
$$
 \frac{1}{|\mathcal D_v(X)|}\sum_{d\in\mathcal D_v(X)}\log B_d
         =o_v(X^{97v/60}V^2).                                  \tag{8}
$$
把 $B_d$ 换成 $A_d$ 或只取 $\ell>L_0$ 的惰性带符号 radical 也充分。题述 $O_v(X^{1.6v})$ 确实足够，比临界幂低 $v/60$。这个 log 条件给大素数额外权重，不能由 (7) 中计数的等式倒推。下文以 (S) 为刻度。

## 4. 仍需处理的较小范围（P-WD3-10 · PROVED）

不附加算术猜想。取 $V$ 充分大，设

$$
 U=V/\log V,\quad Z=(TU)^{1/3},\quad
 E=(T/Y)V U,\quad H_1=(Y^{3/2}/T)\log V .
$$

令 $\lambda_\ell$ 表示非零关系 $9^i25^j=1\bmod\ell$ 的最小 $\max(|i|,|j|)$。在 (S) 的计数中，仅保留下列**同时**成立的素数，删除量仍是 $o_v(T)$。

$$
 \begin{gathered}
 Z<\lambda_\ell\le\sqrt d,\qquad Z^2<d\le Y,\qquad
 \ell>T U,\qquad \log\ell\le H_1,\qquad e=(\ell-1)/(2d)>E .
 \end{gathered}                                                \tag{9}
$$

* 按 [MOMENTS §3](../wall-20261223/MOMENTS.md) 同一清分母估计，$\lambda\le Z$ 的素数总对数至多 $44Z^3$，因为只取半径 $\le Z$ 的关系。已删 $\ell\le L_0$ 后，按颗数至多 $88 Z^3/V=88T/\log V$。方框碰撞给 $\lambda\le\sqrt d$，故同时清掉 $d\le Z^2$。
* $\ell\le TU$ 直接用 $\vartheta(TU)\le8TU/5$，仍只数 $\log\ell>V/2$ 者，至多 $16T/(5\log V)$。$\log\ell>H_1$ 的至多 $44Y^{3/2}/H_1=44T/\log V$。
* 固定 $d$，指标 $e\le E$ 者要求 $\ell\equiv1\bmod 2d$ 且 $\ell\le x=2dE+1$。仍用 §2 的 Theorem 2.4，$\theta=1-v$。因为
  $$
   \frac{x^{1-v}}{2d}\ge\frac{E^{1-v}}{(2Y)^v}
    \ \ge\ 2^{-v} X^{v(97/60-(1/2+71v/30))}>1
  $$
  对充分大 $X$ 成立。$\log(x/(2d))\ge(97/60)v V$，$\log x\le V$，$x\le3dE$。又 $\varphi(d)\ge d/2$ 对充分大 $X$ 成立，因为 $\varphi(d)/d\ge1-\omega(d)X^{-u}\ge1-X^{-u}/u$。每颗的对数 $>V/2$，于是颗数至多 $24E/((97/60)vV)$。用 (5) 求和至多 $24C_v T/((97/60)v\log V)$。

这些估计不要求诸次删除不交。这里 $Z^2=X^{1/3+(71/45)v}U^{2/3}$，$H_1=X^{1/4-(149/120)v}\log V$。分别比原小阶下端和大素数对数上端多清出固定的幂，差值依次是 $(7/90)v$、$(29/120)v$。此外 $TU>T>L_0$，故 (9) 是 WD3 的子范围。若只想去掉外部定理，改取 $U=1$、$E=T/Y$、$H_1$ 不变。利用对每个 $d$ 至多 $E$ 个整数 $e$ 的上界即可，另两组的估计只会更小。

**核验与界限（P-WD3-11 · FINITE COMPUTATION）。** 运行 `python3 -I -B -S code/reduction.py`。对 (7) 中容易出错的 $\ell\mid d$ 逐个核查至 $10^5$ 的 $A_d$，共有 26 个非本原惰性配对，其中 17 个 $d$ 无平方因子。无平方且 $d>P^+(d)^2$ 的 5453 个奇 $d$ 中，共 305 个带符号惰性配对，$\sum W(d)^2=315$。其中再要求所有素因子在 $(7,251]$，1568 个 $d$ 有 120 个配对，$\sum W(d)^2=120$。所有 3615 个本原带符号配对都满足 $\ell<d^2$。对 $\ell\le5000$ 的同阶带符号集合直接检查最短半径、对数总量，另检查 45 组缩小的截点和四组参数的指数。这些数据只检验归约和较小尺度的同类统计。
