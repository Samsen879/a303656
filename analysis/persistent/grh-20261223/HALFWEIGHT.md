# 共同指标的粗糙约数在四次根两侧的总量

## 1. 严格的二分之一界（P-GRH-03 续，CONDITIONAL）

> 对每个正奇数 $d$，取 $\zeta_d=\exp(2\pi i/d)$ 和正实根。数域 $\mathbb Q(\zeta_d,9^{1/d},25^{1/d})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仅用第一族 $(d,d,d)$。给定一个 $d$ 时只须该域的假设。全篇 $\ln$ 为自然对数。对每颗惰性素数 $p>5$，置 $M=(p-1)/2,\ C_p=M/[\operatorname{ord}_p 9,\operatorname{ord}_p25]$。写 $L=\ln d$。若 $d$ 为奇数，$L\ge40$，$P^-(d)^4>d$，则
$$
 \boxed{\quad
 \sum_{\substack{d\mid C_p\\p^{.24}\le d\le e\,p^{1/4}}}
            \frac{\sqrt p}{M}<\frac12-\frac1{400L}.\quad}            \tag{4030}
$$
若 $L\ge510$，还可取
$$
 \boxed{\quad
 \sum_{\substack{d\mid C_p\\p^{.24}\le d\le e^{1.09}p^{1/4}}}
            \frac{\sqrt p}{M}<\frac12-\frac1{1000L}.\quad}           \tag{4031}
$$
每条都对一个约数的全部窗合计，包括 $C_p>d$。可对不同 $d$ 选不同的一条。粗糙条件的作用是控制 (3780) 中剩余的局部项。比如 $p>2^{256},d\ge p^{.24}$ 时 $L>42$，$p>2^{4096}$ 时 $L>681$。与 [FACTORINTEGRAL (2846)](FACTORINTEGRAL.md) 的第二项相比，粗糙约数的上界从 1.507 降到严格小于 $1/2$，同时允许超过四次根一个固定倍率。

已查 [BANDMASS §1](BANDMASS.md)、[TRACEFIT §1](TRACEFIT.md)、[TRIANGLE47 §3](TRIANGLE47.md)、FACTORINTEGRAL §2 和 [RADICALDISC §§1–6](RADICALDISC.md)。下证直接用其中的显式公式、根判别式和移位核。没有采用未核原文的有效常数。

## 2. 必须保留的 Gamma 项

取 $E=\mathbb Q(\zeta_d,9^{1/d},25^{1/d}),\ n=d^2\varphi(d)$，全虚。$P^-(d)>e^{L/4}$，故至多有三个素因子（含重数），均超过 5。用 (3780) 得
$$
 \ln\operatorname{rd}(E)
   \le L+\ln15+\sum_{\ell\mid d,\ \ell\text{ 素}}\frac{\ln\ell}{\ell-1}
   \le L+\ln15+\frac{L}{e^{L/4}-1},\qquad
       \frac d{\varphi(d)}<(1-e^{-10})^{-3}<1.001.                  \tag{4032}
$$
末行首个严格小于号在 $L=40$ 也成立，因为各个因子严格大于 $e^{10}$。

以下对两种参数分别使用同一证明。

|$N$，要求 $L\ge N$|$t$|$h$|$c$|$b$|$a$|
|---:|---:|---:|---:|---:|---:|
|40|4|2.5|1.071|1.077|400|
|510|4.36|4.36|1.09|1.093|1000|

令 $T=4L-h,\ H=2L+h$，则 $T>H$，$T+H=6L$。取
$$
 \begin{aligned}
 f(x)&=\mathbf1_{0\le x\le H}\sin(\pi x/H),\qquad
 k(x)=\frac2H\int f(y)f(y+x)\,dy,\\
 g(x)&=k(x)+\frac{k(x-T)+k(x+T)}2,\qquad
 \widehat g(v)=\frac2H|\widehat f(v)|^2(1+\cos(Tv)).
 \end{aligned}                                                       \tag{4033}
$$
这里 $\widehat f(v)=\int f(x)e^{ivx}dx$。$g,\widehat g\ge0$，$g(0)=1$，支撑在 $[-6L,6L]$。因 $f$ 连续、分段光滑、在端点为零，分部积分两次得 $\widehat f(v)=O(|v|^{-2})$，此处只用于取限。第一族 $(d,d,d)$ 的 GRH 使 [TRACEFIT (355)](TRACEFIT.md) 左边非负。按 BANDMASS §1 先卷积六次短区间均匀密度，舍去零点和，取限。右边的 Fourier 积分可用 $1+v^2$ 乘 $\widehat g(v)$ 控制。所需的两项积分为
$$
 \int\widehat g(v)\frac{dv}{2\pi}=1,\qquad
 \int v^2\widehat g(v)\frac{dv}{2\pi}=-g''(0)=\pi^2/H^2 .
$$
确实在 0 附近只有 $k$，其导数见 (4036) 下的显示式。由 [TRACEFIT §1.1](TRACEFIT.md) 的级数，
$$
 \begin{aligned}
 P(v)&=\Re\Psi(1/2+iv)-\ln(2\pi),\qquad
 P(0)=-\gamma_{\rm E}-\ln(8\pi),\\
 0\le P(v)-P(0)&\le v^2\sum_{m\ge0}(m+1/2)^{-3}
 \le v^2(8+8/27+1/8)<8.5v^2\quad(v\ne0).
 \end{aligned}
$$
尾和用凸性和 $\int_2^\infty x^{-3}dx=1/8$。故 Gamma 积分至多 $-\gamma_{\rm E}-\ln(8\pi)+21.25/L^2$。丢掉常数项就无法在 $4L$ 处得到所需严格余量。

极点恰好给
$$
 \begin{aligned}
 \frac2n\int g(x)\cosh(x/2)\,dx
 &=\frac4{nH}\frac{(\pi/H)^2}{(1/4+(\pi/H)^2)^2}
       (1+e^{H/2})(1+e^{-H/2})(1+\cosh(T/2))\\
 &\le\frac{32\pi^2 d^3}{nH^3}(1+e^{-H/2})^2(1+e^{-T/2})^2
 <\frac{40.04}{L^3}.                                                 \tag{4034}
 \end{aligned}
$$
直接由 $\int_0^H e^{\pm x/2}f(x)\,dx$ 相乘即得首行。末步用 (4032)、$\pi^2<9.88$、$T>H>2L\ge80$。

在未分歧的一次项，$d\mid C_p$ 保证 $d\mid M$ 且 $9,25$ 都是 $d$ 次幂，故 $p$ 完全分裂，$c_E(p)=n\ln p$。取出这批非负项，径直丢掉其余项。由 (4032)–(4034)，
$$
 \begin{aligned}
 2\sum_{d\mid C_p}\frac{\ln p}{\sqrt p} g(\ln p)
 &\le L-\gamma_{\rm E}-\ln(8\pi/15)
          +\frac{L}{e^{L/4}-1}+\frac{21.25}{L^2}+\frac{40.04}{L^3}\\
 &<L-b .                                                            \tag{4035}
 \end{aligned}
$$
这里 $\gamma_{\rm E}>.577$，$\pi>3.14159$，故 $\gamma_{\rm E}+\ln(8\pi/15)>1.09312$。正项都递减，$N=40,510$ 的净节省分别大于 $1.077398,1.093039$。没有使用 $d$ 以外模数的平均误差。

## 3. 跨过四次根

对 $u=\ln p$ 在 $[4L-t,25L/6]$ 中有
$$
          2u\,g(u)\ge u\left(1-5\frac{(u-T)^2}{H^2}\right)
                       \ge4(L-c).                                    \tag{4036}
$$
确实 $|u-T|<H$。在 $0\le z\le1$ 对 (4033) 积分给
$$
 k(Hz)=(1-z)\cos(\pi z)+\sin(\pi z)/\pi
       =1-\pi\int_0^z (1-v)\sin(\pi v)\,dv\ge1-5z^2 .
$$
取 $z=|u-T|/H$。中间的三次多项式关于 $u$ 凹，因为 $3u>2T$。在左端只需 $t/4+5(t-h)^2/(4N)\le c$。在右端只需
$$
       (L/24+c)(2L+h)^2-\frac{125}{24}L(L/6+h)^2\ge0 .
$$
两行作为 $L-N$ 的多项式均有四个正系数，可直接展开。由 $p\ge\exp(4L-t)$，得 $p/(p-1)\le1+2\exp(t-4L)$。于是
$$
   \sum_{\substack{d\mid C_p\\4L-t\le\ln p\le25L/6}}
                 \frac{\sqrt p}{M}
       \le (1+2e^{t-4L})\frac{L-b}{2(L-c)}
       <\frac12-\frac1{aL} .                                         \tag{4037}
$$
末步用 $b-c-2N\exp(t-4N)>2/a$。这给出 (4030) 和 (4031)。这里的 $e$ 表示自然对数的底，和最大素因子幂的指数无关。

## 4. 重放和适用范围

~~~sh
python3 -I -B -S code/halfweight.py | cmp - code/receipts/halfweight.txt
~~~

[脚本](code/halfweight.py) 先用两个反正切的交错级数，$H_{10000}-\ln10001$ 和 [moments.py](code/moments.py) 的对数区间核常数。指数下界取从 0 到 47 次的非负 Taylor 和。(4036) 的右端用三次多项式的四点差分精确重建系数，另外核 2064 个有理端点和内部位置。[收据](code/receipts/halfweight.txt) 还在 $p\le10^6$ 的 39321 个真实惰性位置上略去 $L$ 下限，按 (4030) 的条件找到 17 个不同的 $d$、32 个 $(d,p)$，全部逐个核两轴及模条件。这个缩尺只查取样逻辑，不验证大域的零点假设。

[FACTORINTEGRAL (2848)](FACTORINTEGRAL.md) 仍可按正权使用。对所有 $d$ 无权相加则没有可和性，特别是即使只放入素数 $d$，固定的 $1/2$ 也没有消除 $\sum_d1/d$ 的困难。此处没有给 (3900) 加入无来源的确定扣除。
