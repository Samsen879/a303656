# 两个指标的乘积在四次根附近有约数时

## 1. 一套同时覆盖所有约数对的上界（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

仍取 [REPORT §§2–4](REPORT.md) 的 (12)、schedule C、一次给定的全体目标、固定 parity 和同一历史。按 [ENVELOPE (2742)](ENVELOPE.md) 和 [ROUGHDIVISOR (2796)–(2799)](ROUGHDIVISOR.md) 记号，包括 $K=\kappa_q I(r)$ 和标量 $Z_p$。本篇 §2 只用第一族 $(m,u,v)$，§3 用这同一三元组的两族，§4 只用第一族 $(1,1,1)$ 的 RH。代回 (12) 时原有各笔的全部域按 ROUGHDIVISOR §1 及其所引完整清单。

对 $p>2^{4096}$ 的每颗惰性素数，按**固定底数顺序**枚举
$$
 \begin{gathered}
      u\mid M/h,\quad v\mid M/g,\quad m=[u,v]\ge p^{1/9},\qquad
      Q=muv,\quad b=\lfloor\lg\lg m\rfloor,\quad B_b=2^b,\quad c=\lfloor\lg b\rfloor,\\
     \sigma_b=\frac{14}{3b(b-1)}+\frac1{bc(c+1)}.
 \end{gathered}                                                     \tag{2805}
$$
故 $b\ge8$，$\sum_{b\ge8}\sigma_b\le1$。第一项合计 $2/3$，第二项的和按 $c$ 计至多 $1/3$。按 $p$ 与 $Q^2$ 的关系定义
$$
 T_p(u,v)=
 \begin{cases}
  \sqrt p\left(\dfrac1{1.4(b+3)}+\dfrac1{(1+.694 k)^2}\right),
                  &p\le Q^2,\quad k=\lceil\lg(3+\lg(Q^2/p))\rceil,\\
  Q,              &p> Q^2 .
 \end{cases}                                                        \tag{2806}
$$
$k$ 是满足 $2^{2^k-3}p\ge Q^2$ 的最小非负整数。这包括刚到分界的完整价格，后一种情形与 $(u,v)$ 的公共因子大小自适应。两边端点不必连续。

取 $x=.694 B_b$，$H_3(x)=1+3x+3x^2/2+x^3/6$，对每个 $\ell\mid m$ 的素因子取 $i_\ell=b-\lfloor\lg\lg\ell\rfloor$，设
$$
 \begin{split}
 A_b(u,v)&=\frac1{H_3(x)}
     +\frac{\mathbf1_{\min(u,v)=1}}x
     +\prod_{\ell^a\Vert m}\left(\frac{.3}{(i_\ell+1)(i_\ell+2)}\right)^a,\\
 W_p^*&=\frac1{45000000}
    \sum_{(u,v)\ {\rm in}\ (2805)}
       \frac{\sigma_b}{m}\frac{\varphi(m)}m A_b(u,v) T_p(u,v).
 \end{split}                                                        \tag{2807}
$$
其余 $p$ 的 $W_p^*=0$。$W_p^*$ 和 (2504) 的 $W_p$ 分开使用。

**定理。** 对每个固定奇数对 $u,v$ 且 $m\ge2^{4096/9}$，取使 (2805) 成立的全部 $p>2^{4096}$，有
$$
    \sum_p\frac{T_p(u,v)}M\le18\,\frac{m}{\varphi(m)}.
    \qquad
    \boxed{\quad5\sum_{p>2^{256}}\frac{W_p^*}M\le .000006 .\quad}     \tag{2808}
$$
因而在上述 GRH 下，下面任一条再给出 (12)、(N)、LP，另加 A2、V 得密度结论。$F_p=\bar L_j(C)+\bar U_j(C)+V_p$ 用 (2765)，桥段为 $(2^{41},2^{256}]$。两条都**未证**。
$$
 \boxed{\quad\sqrt{\mathfrak G_{\rm ax}}+
     5\sum_{p>2^{256}}\frac{[K(f-F_p)-Z_p-W_p^*]_+}M
                                      \le .101275863641 .\quad}      \tag{2809}
$$
$$
 \boxed{\quad\sqrt{\mathfrak G_{\rm ax}}+
       5\sum_{p>2^{256}}\frac1M
     [K(\max_{i=0,1} f_i\chi(t_i)-F_p)-W_p/16-Z_p-W_p^*]_+
                                      \le .101264331841 .\quad}      \tag{2810}
$$
这由 $[s]_+\le W_p^*+[s-W_p^*]_+$ 分别代入 (2798)、(2799) 即得。也可以只用 (2807) 的非负子和。

## 2. 到达分界的正定核

固定 (2805) 的 $u,v$，记
$$
   L=\log Q\ge630,\quad H=2L+2,\quad e=uv\varphi(m),\quad
   R=m/\varphi(m).
$$
$Q/e=R$，$m^2\le Q\le m^3$。在 $[0,H]$ 上令 $s(t)=\min(t,H-t)$。对 $a=0,1$，取
$$
 f_a(t)=(1+s(t))^{-1/2}(1+\log(1+s(t)))^{-a},\qquad
 g_a(y)=\int_\mathbb R f_a(t)f_a(t+y)\,dt,
 \qquad g(y)=g_1(y)+\frac{g_0(y)}{1.4(b+3)}                         \tag{2811}
$$
其中 $f_a$ 在区间外延拓为 0。按 [BANDMASS §1](BANDMASS.md) 的 Fourier 约定，$\widehat{g_a}=|\widehat{f_a}|^2\ge0$。有
$$
  g_0(0)=2\log(1+H/2)\le1.4(b+3),\qquad
  g_1(0)\le2,\qquad 0\le g(y)\le g(0)\le3 .
$$
第一式用 $2+L<8\cdot2^b$，第二式换元 $z=1+\log(1+t)$ 后放至无穷。又 $f_a$ 的全变差至多 4，故
$$
        \widehat g(\xi)\le 16(1+1/15.4)/\xi^2 .
$$
Gamma 部分用 BANDMASS 的 $P(\xi)\le3+\log^+|\xi|$，得到
$$
    \frac1{2\pi}\int_\mathbb R P(\xi)\widehat g(\xi)d\xi
                    \le9+\frac{16(1+1/15.4)}\pi<15 .
$$
极点项 $(2/e)\int g(x)\cosh(x/2)dx\le12\exp(H/2)/e<33R$。

当 $y=\log p\le2L$ 时，$d=H-y\ge2$。对 $0\le t\le d$，$s(t)\le t,\ s(t+y)\le d-t$，且 $\sqrt{(1+t)(1+d-t)}\le1+d/2$。因此
$$
     g_a(y)\ge \frac{2d}{d+2}\frac1{(1+\log(1+d))^{2a}},\qquad
     \sqrt p\, g(\log p)\ge T_p(u,v).                              \tag{2812}
$$
最后一步用 $1+d=3+\log(Q^2/p)\le 2^k$。这一估计在 $p$ 极靠近 $Q^2$ 时仍有固定下界，不以到端点的距离为因子。

现在用第一族 $K_{m,u,v}$ 的 Dedekind zeta 的 GRH。次数 $e$，对数根判别式至多 $L+\log15$，$p\nmid30m$ 且完全分裂。按 BANDMASS §1 在 [TRACEFIT (355)](TRACEFIT.md) 用上述 $g$，同样先卷积六个短区间密度，平滑后 Fourier 仍非负。$g$ 紧支撑连续，$\widehat g$ 在原点有界、在无穷远有上述二次衰减，因此素数侧、极点、Gamma 积分均可取限，不必交换无限零点和。得到
$$
  2\sum_{p\le Q^2}\frac{\log p}{\sqrt p}g(\log p)
               \le 3(L+\log15)+15+33R .
$$
$\log p\ge L/3,\ p/M<2.001$，故
$$
 \sum_{p\le Q^2}\frac{T_p(u,v)}M
       \le\frac{3\cdot2.001}{2L}\{3(L+2.71)+15+33R\}
       <9.28R .                                                      \tag{2813}
$$

## 3. 分界以外的主项

其余 $Q^2<p\le m^9$。按两个域 $(m,u,v)$ 的 GRH 用 [LOGSPLIT (1144)](LOGSPLIT.md) 第二行，令 $X_i=Q^2 2^i$，从 $i=0$ 到 $X_i<m^9$，包含最后不足一窗的情形。每窗
$$
  \sum_{X_i<p\le 2X_i}\frac Q M
  \le 2.001\left\{
        \frac{(.35056+1/(2X_i))R}{\log X_i}+
        \frac{2.221(L+6.87)2^{-i/2}}{\log X_i}
                  \right\}.
$$
确实 $\log(64ec_*)\le L+\log960$，$c_*$ 如 (1144)。将第一项的倒数对数和用首项及积分估计，
$$
   \sum_i(\log X_i)^{-1}\le\frac1{2L}
          +\frac{\log(9/4)}{\log2}
$$
因 $9\log m/(2L)\le9/4$。第二项用 $2^{-1/2}<.708$、$\log X_i\ge 2L$，合计 $<8.6R$。与 (2813) 相加得 (2808) 第一式。

## 4. 各对的总额

固定 $b$，$Y=2^{B_b}$。以下和在 $Y\le [u,v]<Y^2$ 的全部正奇数对上。证明
$$
              \sum_{u,v}\frac{A_b(u,v)}{[u,v]}\le3.                 \tag{2814}
$$
第一项至多 1，用 [ALLINDICES (2771)](ALLINDICES.md) 的 $d=3$、上端 $Y^2$。第二项至多 1，因奇数倒数和至多 $1/Y+(\log Y)/2$，有两个轴，且 $\log 2<.69315$。

第三项令 $t_\ell=.3/((i_\ell+1)(i_\ell+2))\le.15$。每个 $h\ge0$，
$$
  \sum_{\substack{\ell\ {\rm odd\ prime}\\2^{2^h}\le\ell<2^{2^{h+1}}}}
           1/\ell<.71 .                                             \tag{2815}
$$
前四组直接核验，后面在第一族 $(1,1,1)$ 的 RH 下用 [DYADIC (121)](DYADIC.md) 作 (2509) 的分部积分，得 $\log2+.017<.71$。同一方法对任意 $y>2^{16}$ 有
$$
       \sum_{2^{16}<\ell\le y}1/\ell
          \le\log(\log y/(16\log2))+.017 .
$$
对固定 $m$，有序对的数量为 $\prod_{\ell^a\Vert m}(2a+1)$，每个素数上两指数之最大值为 $a$。放宽 $m$ 的大小，仍要求 $\ell<Y^2$，第三项之和至多
$$
     \prod_{3\le\ell<Y^2,\ \ell\ {\rm prime}}
         \left(1+\sum_{a\ge1}(2a+1)(t_\ell/\ell)^a\right)-1<1 .
$$
事实上 $z=t_\ell/\ell\le1/20$ 时，二次起的级数为 $z^2(5-3z)/(1-z)^2\le6z^2$。由 (2815) 与 $\sum_{n\ge3,\ n\text{ odd}} n^{-2}\le\sum_{k\ge1}1/(4k(k+1))=1/4$，积的对数至多
$3\cdot.71\cdot.3+6\cdot.15^2/4=.67275<\log2$。减去的是 $m=1$，不在原区间内。这证明 (2814)。按 $u,v$ 应用 (2808) 第一式，消去 $\varphi(m)/m$，对 $b$ 加总得到 $5\cdot18\cdot3/45000000=.000006$。不需要对不同 $(u,v)$ 的真素数表作独立性假设。

### 4.1 以后把 $\varphi$ 消去时的常数

对 $j\ge4096,\ m<p<2^{j+1}$，$m$ 奇，取 $y=\max(2^{16},\lg m)$。则
$$
            \frac m{\varphi(m)}\le\log y\le\lg j .                  \tag{2816}
$$
确实 $3\le\ell<2^{16}$ 的 6541 个素数的 $\ell/(\ell-1)$ 之积 $<9.89$。之后至 $y$ 用上述 (2815) 后的和，对数高次再加至多 $\sum_{n>2^{16}}1/(n(n-1))<1/65535$。大于 $y$ 的素因子的对数贡献至多 $(\log m)/((y-1)\log y)<1/11$。用
$9.89\exp(.017+1/65535+1/11)<16\log2$
得到第一式，第二式由 $j\ge4096$ 直接比较。本项只用同一 $(1,1,1)$ 的 RH。

## 5. 一个只看 $P=AB$ 的应用

设 $j\ge4096$，$K\le j^2$。若 $P$ 有一个约数
$$
                     p^{.24}\le d\le p^{.26},                      \tag{2817}
$$
取 $u=(d,M/h),v=d/u$。即使 $M/h$ 和 $M/g$ 不互素，也有 $v\mid M/g$。于是 $p^{.12}\le\sqrt d\le m\le d$，符合 (2805)。其实只须 (2805) 中某对满足 $uv\ge p^{.24},\ m\le p^{.26}$，下文对这一较宽条件也成立。由 (2806)，
$$
  \frac{T_p(u,v)}m
     \ge\frac{\min(uv,\sqrt p/m)}{1.4(b+3)}
     \ge\frac{p^{.24}}{1.75\lg j}.
$$
这里 $b\le\lg j$。置 $t=\lg j$，按 (2816)、$\sigma_b\ge14/(3b^2)$ 有
$$
     \frac{W_p^*}K\ge
       \frac{p^{.24}}{45000000\,(3/14)\,1.75\,t^4 j^2\,V}.           \tag{2818}
$$
$V$ 可在下列合格列中任选。

|条件|全部|$u=1$ 或 $v=1$|$P^-(m)^4>m$|$m$ 素|
|---|---:|---:|---:|---:|
|$V$|$.00104j^3$|$.182j$|64000|7|

第一、二列用 $x\le.694\cdot.26(j+1)<.182j$，$H_3(.182j)/j^3\le H_3(.182\cdot4096)/4096^3<.00104$。第三列至多三个因子且 $i_\ell\le2$，故每个 $t_\ell\ge1/40$。最后一列 $t_m=.15>1/7$。若不想限制 $K$，(2818) 分母中的 $j^2$ 直接改为 $K$ 即可。

下表是从 $j\ge J$ 起可用的 $W_p^*/K\ge X^\gamma$，各列填 $10^9\gamma$ 的下整，$X=2^j$。对任一列，(2818) 分母的对数除以 $j$ 递减，因为分母取对数后大于 $5+4/8$，而其对 $\log j$ 的导数至多 $5+4/\log j$。

|$\lg J$|全部|单轴|少因子|素数|
|---:|---:|---:|---:|---:|
|12|218408439|222448670|220880366|224092873|
|13|228537482|230801739|230139657|231745910|
|14|233937463|235191661|234921655|235724782|
|16|238320019|238694604|238657620|238858402|
|20|239874699|239905740|239907243|239919792|
|23|239982453|239987048|239987594|239989162|
|32|239999954|239999967|239999971|239999974|
|64|239999999|239999999|239999999|239999999|
|128|239999999|239999999|239999999|239999999|

特别在 $K\le j^2$、$P^+(P)\le p^{.02}$ 时，非零型要在 (2809) 或 (2810) 中还有剩余正费，先须 $P^2>MX^{3z}$，故 $P>p^{.24}$。从 1 开始乘入 $P$ 的素因子即可取得 (2817)，因而还必须
$$
         9.261 P^2>M X^{.655225317},\quad j\ge4096 .                \tag{2819}
$$
从 $j\ge2^{23}$ 起，指数可换成 $.719947359$。这与 (2773) 的比较限在有 $K$ 上界的素数。$P^+(P)$ 可以换成仅要求 (2817)，并且仍然须独立处理零型。若 $P$ 为一个远大于 $p^{.26}$ 的素数的平方，没有保证 (2817) 的理由。

## 6. 检索与复核

查过 (1144)、(2507)、(2509)、(2771)、(2779)、(2800)，以及 [TRACEFIT (355)](TRACEFIT.md)、[LOGGRID](LOGGRID.md) 和本地的各式自相关权。这里只证明适用于上述分界的常数，不使用未核原文的外部引理。

~~~sh
python3 -I -B -S code/edgekernel.py | cmp - code/receipts/edgekernel.txt
~~~

两个区间的上界系数逐项向上取九位为 $9.271919358,8.514177018$。$m<2^{14}$ 奇数核 140202 个约数对，另核 (2815) 的四个小区间和 (2816) 的有限乘积。以 fibrekit 取 $7\le p\le10^6$ 的全部 39321 颗惰性素数，985 颗有 (2817) 的见证，993 个见证中 502 个分在两轴，384 个有非平凡公共因子。逐颗核两幂剩余和 $m$ 的边界。此处只校验约数选择，不用小区间替代 $j\ge4096$。
