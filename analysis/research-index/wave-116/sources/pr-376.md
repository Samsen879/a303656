# Explicit reciprocal-order tail and omitted Gaussian energy

### 显式阶数尾与遗漏能量

令 $A\in\{3,7\}$，把 $d=A^e d_0$ 且 $(A,d_0)=1$，约定 $\operatorname{ord}_1(A)=1$。对实数 $T\ge1$，置
$
w=\max\left(1,\frac{\log T}{2\log A}\right).
$
则 #197 的阶数尾满足
$
\boxed{\displaystyle
R_A(T)=\sum_{d>T}\frac{1}{d\,\operatorname{ord}_{d_0}(A)}
\le R_A^*(T):=
35\,\frac A{A-1}\left[
\frac{3+\log4+2\log w}{w}
+\frac{3+\log4}{\sqrt T}
\right].}
$

证明从低阶累积和开始。若 $\operatorname{ord}_m(A)\le x$，则 $m\mid D_x=\prod_{j\le x}(A^j-1)$，且 $\log D_x\le4x^2$。对 $y\ge4$，取 $s=1+1/\log y$。由阶乘估计 $\sum_{p\le y}\log p/p\le2\log y$，以及 $\zeta(s)\le1+1/(s-1)$，得到
$
\sum_{p\le y}\frac1p\le2+\log(1+\log y).
$
对数 Euler 乘积的高次项至多 $\sum_{n\ge2}1/[2n(n-1)]=1/2$。对 $D_x$ 的 $p>y=4x^2$ 素因子，对数乘积额外至多 $\log D_x/[(y-1)\log y]\le1$。因此
$
\sum_{\operatorname{ord}_m(A)\le x}\frac1m
\le e^{7/2}(1+\log4+2\log x)
<35(1+\log4+2\log x).
$
将 $1/r=\int_r^\infty t^{-2}\,dt$ 代入并对 $r\ge w$ 求和，阶至少为 $w$ 的加权和至多 $35(3+\log4+2\log w)/w$。最后，$A^e d_0>T$ 蕴含 $d_0>\sqrt T$ 或 $A^e>\sqrt T$。前者迫使阶超过 $\log(\sqrt T)/\log A$，后者由几何级数界控制。 [#197 冻结证明](https://github.com/Samsen879/a303656/blob/9fdecea0dffc32192dba31318407beedea1d32eb/analysis/r9_actual_gaussian_correlation/README.md)

若 $\operatorname{lcm}(1,\ldots,T)\mid q$（此处 $T$ 为正整数），则遗漏分母均大于 $T$。按 #208 的记号，$E_d\le d\rho(d)$，而将整模标签推到 $d_0$ 后，由 $A$ 轴均匀周期可得 $\rho(d)\le1/\operatorname{ord}_{d_0}(A)$。因此
$
0\le L/\pi^2-\|H_q\|_q^2\le4R_A^*(T).
$
这是 **Haar 傅里叶能量**的尾界。乘 $ \pi^2 $ 后才能代入实际均方误差的量纲。 [#208 冻结能量公式](https://github.com/Samsen879/a303656/blob/44bbb5b97bad5ff75649cb48895be9ed92d0f390/analysis/r10_actual_gaussian_growing_profile/README.md)


The standalone `replay.py` checks the increment in Fourier energy on an actual native finite modulus using two independent computations (primitive decomposition and norm convolution), along with separate raw actual moment and exact slice-TV controls. A numerical X0 still requires the shifted correlation constant; a finite replay does not give that constant. Compare [#374](https://github.com/Samsen879/a303656/pull/374).
