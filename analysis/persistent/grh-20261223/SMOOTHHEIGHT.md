# 光滑共同阶上四次矩扣款的适用范围

## 1. 用哪一条 GRH，得到哪一段（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

新算术估计只在 [DYADIC (121)](DYADIC.md) 用第一族 $(m,u,v)=(1,1,1)$，即 $\zeta_{\mathbb Q}$ 的 RH。作为 (12) 的充分条件时沿用 [HEIGHTFOUR §2](HEIGHTFOUR.md) 的逐字 GRH、原 schedule C、同一全体历史、固定 parity 与预定目标，和 [REPORT §4](REPORT.md)（含 [USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md)）的全部调用。只用 (3015) 中本来已列的第二笔，不需另扣费用。

取真阶 $D=[h,g],\ q=P^+(D)$。本篇用
$$
 \begin{gathered}
 t=\ln D,\qquad L=\ln t,\qquad b=\lfloor\lg D\rfloor,\qquad
 c=2^{4/3},\qquad J(n)=I(n)^{4/3},\\
 R_b(y)=\sum_{\substack{n<2^{b+1},\ n\ \mathrm{odd}\\P^+(n)\le y}}J(n),
 \qquad \mathcal H(y)=2^{59}(b+1)^3 R_b(y)^{3/4}.
 \end{gathered}                                                        \tag{3022}
$$
$P^+(1)=1$。$c$ 是每个 $\ell>31$ 的素因子的权，和 parity 无关。由 (3017)，若 $p>2^{256}$ 且 $\ln p\ge\mathcal H(q)$，则 (3015) 中这颗的费用为零。这里要求以这一笔独自覆盖 (3014) 的 $H_p$。即使未达此数，依然可以使用 (3015) 的部分扣款。

**明确的两个范围。** 设 $L\ge512$。

* $q\le t$ 时，写 $\alpha=\ln(1+\sqrt c)$，充分条件是
$$
            \ln\ln p\ge\left(\tfrac32\alpha+\frac{10}L\right)\frac tL .
                                                                        \tag{3023}
$$
* 令
$$
 \lambda_\pm=\tfrac12\pm24/L,\qquad
 y_\pm=\left(\frac{t}{3ec}\right)^3\exp(-3\lambda_\pm/L^2).
                                                                        \tag{3024}
$$
这里 $y_+<y_-$。若 $q\le y_+$，则充分条件是
$$
                   \ln\ln p\ \ge\ \frac t2-\frac{t}{L^4}.             \tag{3025}
$$
反过来，$q\ge y_-$ 时，$\ln\mathcal H(q)\ge t/2+t/L^4$。所以没有真素数能在该范围通过整颗测试 $\ln p\ge\mathcal H(q)$。确实 [POWER §1.1](POWER.md) 的方框给 $\ln p\le\sqrt D\ln225$。这只是对指定的 (3017) 与 $H_p$ 的限制；**没有排除** (3015) 的其余项或 $T_p$ 比 $H_p$ 小的可能。另一侧 (3025) 低于方框上限，也不保证实际有素数落入。

下面还给出过渡区的直接数值界。取实数 $y$ 和 $H=\ln y$ 满足
$$
 L+64\ln L\le H\le4L,\qquad
 \frac{e^w}w=\frac{t}{cH},\qquad L-4<w<L .
                                                                        \tag{3026}
$$
由 $1<c<3$ 直接比较两端，$w$ 唯一。则
$$
 \begin{split}
 G(t,H)&=t+\frac tH\left(1-w+\frac1w+\frac2{w^2}\right),\\
 \boxed{\qquad
 \frac{5t}{H w^3}\le \ln R_b(y)-G(t,H)\le\frac{10t}{H w^3}.\qquad}
 \end{split}                                                            \tag{3027}
$$
因此 $q\le y$ 时，只须 $\ln\ln p\ge59\ln2+3\ln(b+1)+\tfrac34(G(t,H)+10t/(H w^3))$。例如任意 $y=t^A$ 在 (3026) 内可直接代入 $H=AL$。在所有较小 $D$ 上不必作渐近代换，可按 §2 的任一指数给 (3022) 取上界。

## 2. 带权光滑数的上、下界

令
$$
 Z(y,\delta)=\prod_{3\le\ell\le y}
       \left(1+\frac{J(\ell)}{\ell^\delta-1}\right),\qquad
 F(t,y)=\inf_{0<\delta\le1}\{\delta t+\ln Z(y,\delta)\}.
$$
乘积只取奇素数。对所有 $D>1,\ y\ge1,\ \delta>0$ 直接以 $(2^{b+1}/n)^\delta$ 放大，
$$
                      R_b(y)\le2^{(b+1)\delta}Z(y,\delta).
                                                                        \tag{3028}
$$
这里不用 GRH，若取有理指数，有限上界只需代数数的单侧比较。以下假设 $L\ge512,\ L\le H\le4L$。

### 2.1 用 RH 控制素数和

令 $\theta(x)=\sum_{\ell\le x}\ln\ell$，含 2。由上述 $\zeta_{\mathbb Q}$ 的 RH 在 (121) 的第一式，逐个指数去高幂，得
$$
  |\theta(x)-x|\le.45x^{3/4}+\frac{\sqrt x(\ln x)^2}{\ln2}
                    \le\frac{x}{(\ln x)^6},\qquad \ln x\ge160.         \tag{3029}
$$
第二步除以最右项后两项都递减，在 160 核验即可。本篇其余素数估计均用这一式。特别 $\theta(y)-\ln2\ge y/2$。

### 2.2 一个直接的乘积概率

有
$$
          F(t,y)-3t^{3/5}\le\ln R_b(y)\le F(t,y)+\ln2 .               \tag{3030}
$$
上界来自 (3028)。下界在所有奇的 $y$ 光滑数上按 $J(n)n^{-\delta}/Z(y,\delta)$ 设概率。各指数独立，记 $V=\ln n$。固定素数 $\ell$，$x=\ell^{-\delta}$，指数 $e_\ell$ 在正整数上的质量正比于 $J(\ell)x^{e_\ell}$，在 0 处未归一化的权为 1。故
$$
 \frac{x}{1-x}\le E e_\ell\le\frac{3x}{(1-x)^2},\qquad
 E e_\ell^2=\frac{1+x}{1-x}\,E e_\ell.
$$
取使 $E V=t-t^{3/5}$ 的 $\delta\in(0,1)$。存在性由连续性、在 $0^+$ 发散及在 1 处上界 $8H^2$ 给出（用调和和）。$x_y=y^{-\delta}$ 满足 $x_y y/(2(1-x_y))\le t$，故 $x_y\le2/3$。于是 $\delta H\ge\ln(3/2)>.4$，各 $(1-x)^{-1}\le1+1/(\delta\ln\ell)\le4H$。得
$$
 \operatorname{Var}(V)\le8 H^2 t,\qquad
 \Pr(t-2t^{3/5}<V<t)\ge1-\frac{8H^2}{t^{1/5}}\ge\frac12 .
$$
最后用 $256L^2\le e^{L/5}$。此事件使 $n<D$，在其上乘回 $n^\delta Z$ 即得所需。这里没有假定光滑数的质因数在原截断下仍独立。

## 3. $y=t$ 的端点

对 $\ln x=T\ge512$，由 (3029) 分部求和，
$$
 (1+.5/T)x/T\le\pi(x)-11,\qquad
 \pi(x)\le(1+2/T)x/T .                                                \tag{3031}
$$
细节如下。$\pi(x)=\theta(x)/T+\int_2^x\theta(u)/(u\ln^2u)\,du$。在 $[\sqrt x,x]$ 只须给 $\int du/\ln^2u$ 外乘 $(1\pm64/T^6)$。该积分在 $(x-\sqrt x)/T^2$ 与 $x/(T^2(1-4/T))$ 之间，后者由 $u/\ln^2u$ 的导数得到。前段的积分至多 $\pi(\sqrt x)\le\sqrt x$。代入即得。

写 $f(v)=\ln(1+c/(e^v-1))$。$v+f(v)$ 在 $\alpha$ 处达到最小值 $2\alpha$，由导数的符号与 $(e^v-1)^2-c$ 相同可见。注意 $.9<\alpha<.96$。在 $\delta=v/L$，只取 $\ell>31$ 即有
$$
 \frac L t(\delta t+\ln Z(t,\delta))
      \ge v+(1+.5/L) f(v)\ge 2\alpha+.125/L .
$$
当 $v\le2$ 用 $f(2)>.25$，其余用 $v>2$。反向取 $v=\alpha$。$\ell\le\sqrt t$ 单项至多 $\ln(5L)$；对于 $\lambda=(\ln\ell)/L\in[1/2,1]$，$|d f(\alpha\lambda)/d\lambda|\le4$，$f(\alpha)=\alpha$。故
$$
 \ln Z(t,\alpha/L)
 \le\sqrt t\ln(5L)+\alpha\pi(t)+4(\pi(t)-\theta(t)/L)
 \le(\alpha+11/L)t/L .
$$
由 (3030) 得
$$
      (2\alpha+.1/L)t/L\le\ln R_b(t)\le(2\alpha+12/L)t/L .
                                                                        \tag{3032}
$$
用 $59\ln2+3\ln(b+1)\le4L\le t/L^2$，得 (3023)。

## 4. 过渡区乘积的显式估计

用 (3026)，置 $z=(1-\delta)H,\ \mathcal I(z)=\int_1^z e^u/u\,du$。在
$L/2\le z\le L+3\ln L$，有
$$
       |\ln Z(y,\delta)-c\mathcal I(z)|
                \le(500/L^6)c\mathcal I(z).                         \tag{3033}
$$

### 4.1 素数和与低端

在大素数段 $\sqrt y<\ell\le y$，先对 $f(x)=x^{-\delta}/\ln x$ 用 (3029) 分部求和。$f$ 递减；记 $J_*=\int_{\sqrt y}^y f(x)dx=\int_{z/2}^z e^u/u\,du$。两端和导数项合计给
$$
 \left|\sum_{\sqrt y<\ell\le y}\ell^{-\delta}-J_*\right|
 \le\frac{64}{H^6}\left(J_*+2y f(y)\right)
 \le\frac{320}{L^6}J_* .
$$
用到 $J_*\ge e^z/(2z)$ 且 $z\le H$。每个 $x=\ell^{-\delta}\le e^{-(H-z)/2}\le L^{-30}$。所以
$$
       \left|\ln\frac{1+(c-1)x}{1-x}-cx\right|\le 6x^2 ,
$$
由对数幂级数或一次积分即可。这里 $c>2$，不能用 $cx$ 作为逐项下界。

小素数段以 $(1-3^{-\delta})^{-1}\le L$ 和
$\sum_{2\le n\le\sqrt y}n^{-\delta}\le(H/z)e^{z/2}\le8e^{z/2}$ 给出对数上界 $24Le^{z/2}$。另有 $0\le\mathcal I(z)-J_*\le e^{z/2}$。由 $128L^2e^{-L/4}\le L^{-6}$ 合并得 (3033)。

### 4.2 取最小及误差

令 $\epsilon=500/L^6$。在上述 $z$ 区间上比较
$$
 g_\pm(z)=t-zt/H+(1\pm\epsilon)c\mathcal I(z),\quad
 g_0(z)=t-zt/H+c\mathcal I(z).
$$
$g_0$ 在 $w$ 取最小；$g_-$ 的极小点 $w'$ 满足 $w\le w'\le w+4\epsilon$，因为 $\ln(e^z/z)$ 的导数至少 $1/2$，$-\ln(1-\epsilon)\le2\epsilon$。故该段上原最小值在 $g_0(w)\pm 5\epsilon t/H$ 之内。确实上界在 $w$ 取，下面用 $g_0(w')\ge g_0(w)$，且 $\mathcal I(w')\le 3e^{w'}/w'$（在 $w'/2$ 处分开）。在 $z<L/2$ 仅用 $t-zt/H$ 已高于上界。在 $z>L+3\ln L$，仅用 $\ln Z$ 按 $z$ 递增及 (3033) 的右端点就超过 $2t$，故无须加入其它段。

最后把 $\mathcal I(w)$ 分部积分四次，得
$$
 \mathcal I(w)=\frac{e^w}w
     \left(1+\frac1w+\frac2{w^2}+\frac6{w^3}\right)-10e
                          +24\int_1^w\frac{e^v}{v^5}\,dv .
$$
最后两项的和相对于 $e^w/w$ 至少为 $-10w e^{1-w}$，至多 $24w e^{-w/2}+768/w^4$。再用 (3030)，由 $w>L-4\ge508$ 及 $H\le4L$，
$$
 w^3\!\left(5\epsilon+
       \frac{H(3t^{3/5}+\ln2)}{t}+10w e^{1-w}+24w e^{-w/2}\right)<.1,
       \qquad 768/w<1.52 .
$$
即得 (3027)。

## 5. 在 (3024) 处判定两侧

取 $y=y_\pm,\ U=H/3,\ s=w-U,\ \lambda=\lambda_\pm$。$0<\lambda<1$，$3(L-4)<H<3L$，满足 (3026)。由鞍点等式，
$$
 s=1+\lambda/L^2-\ln(1-s/w),\qquad
           1+1/w\le s\le1+1/w+4/w^2 .                              \tag{3034}
$$
说明如下。$s=w-U$ 在 $(-4,4)$，$x+\ln(1-x/w)$ 在此区间严格递增。代 1 与 $1+2/w$ 将解夹在两者之间（用 $x\le-\ln(1-x)\le x+x^2/(2(1-x))$，$0\le x<1$）。再把这对界代回等式右边，得 (3034)。沿用同一余项界，
$$
 \frac1{2w^2}-\frac{\lambda}{L^2}-\frac7{w^3}
 \le 1-s+\frac1w+\frac2{w^2}
 \le \frac1{2w^2}-\frac{\lambda}{L^2}.
$$
实际上 $-\ln(1-s/w)\ge s/w+s^2/(2w^2)$，反向用 $s/w\le1/w+1/w^2+4/w^3$ 且 $s^2/(1-s/w)\le1+6/w$。

左中右三式的中项加上 (3027) 的余项 $[5,10]/w^3$ 就给 $H(\ln R_b(y)-2t/3)/t$ 的界。由 $L-4<w<L$，$0<1/(2w^2)-1/(2L^2)\le5/L^3$，$10/w^3\le11/L^3$。在 $y_+$ 上端至多 $-8/L^3$，在 $y_-$ 下端至少 $16/L^3$。所以
$$
     \ln\mathcal H(y_+)\le t/2-t/L^4,\qquad
     \ln\mathcal H(y_-)\ge t/2+t/L^4,                               \tag{3035}
$$
这里用到 $59\ln2+3\ln(b+1)\le4L\le t/L^4$。对第一项严格核算，$8\cdot(3/4)/3=2$，足够再扣一份。$R_b$ 单调，故 (3025) 和相反方向的断言都成立。

## 6. 核查

查阅了基线 GROWTH、SMOOTH 和本次 DYADIC、SUPPORT、RADICAL、ORDERRESERVE 中的计数与乘积。此处从 (121) 求局部乘积的两端，没有用未经核实的 smooth number 渐近定理。

~~~sh
python3 -I -B -S code/smoothheight.py | cmp - code/receipts/smoothheight.txt
~~~

[收据](code/receipts/smoothheight.txt) 用分数核验单调比较的起点。凡 $L^j e^{-a L}$ 用于以后各点，均有 $j\le512a$；上界可以用 $(10/27)^{\lfloor512a\rfloor}$ 乘 $512^j$。对 (3034) 的比较以 $1/w\le1/508$ 核验，$s^2/(1-s/w)$ 的界清分母后只需 $12/w+12/w^2\le1$。对 $b+1=6,10,14$，枚举全部正奇数 $n<2^{b+1}$，在 $y=1,3,7,17,31,53,181$ 和 $\delta=1,1/2,1/4,1/8$ 上直接核 (3028) 的上界（对截点的有理幂向上到 2 的整数幂），共 84 次。初等端点的对数用 moments 的 atanh 级数有理包围。

**不枚举所有 $n$ 的计算。** 对格宽 $1/m$，用每个素数的重量单位数 $j_\ell=\lfloor m\lg\ell\rfloor$ 算上界，$\lceil m\lg\ell\rceil$ 算下界。该数可从 $\ell^m$ 的位长取得。数组初始 $W_0=1$，其它为 0。每个新素数用旧数组求 $T_i=W_{i-j_\ell}+T_{i-j_\ell}$（负下标为零），把 $W_i$ 换成 $W_i+J(\ell)T_i$。正指数只乘一次 $J(\ell)$，保留 $0\le i<m(b+1)$。向下取整重量时必保留所有 $n<2^{b+1}$，向上取整时不可能引入更大的 $n$。乘数和更新都在 $2^{-64}$ 格向相应的外侧舍入，故两边的和夹住 $R_b$。

取 [ORDERRESERVE §3](ORDERRESERVE.md) 的实阶 $D=3^{1278}\cdot2802785,\ b+1=2048,\ q=181$。$m=8,32$ 两次包围，细格给
$$
 230.866\le\lg R_b(181)\le231.222,\qquad
 265.149\le\lg\mathcal H(181)\le265.417 .
$$
该 $p$ 自身的 $\ln p<2^{11}$，不满足这次整颗测试。这里的 $L$ 也未达到 512；表只核对 (3022) 和离散算法。
