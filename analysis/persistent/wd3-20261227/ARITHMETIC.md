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
