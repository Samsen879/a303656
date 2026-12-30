# 用同一颗素数的全部已付额度限制同阶重数

## 1. 合并三份后再扣（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [POWERDUAL §1](POWERDUAL.md) 的整个接口和全部量词。即原 schedule C、(12)、固定的一列 parity 和事先选定的各目标、同一新旧全体历史，桥段 $(2^{41},2^{256}]$ 取 $\mathfrak G_{\rm ax}$。每颗惰性 $p>2^{256}$ 按 (2851) 记
$$
 M=(p-1)/2,\quad D=[h,g],\quad C=M/D,\quad q=P^+(D),
 \quad Q=q^a\Vert D,\quad r=D/Q,\quad K=\kappa_q I(r).
$$
$\delta_p$ 用 [STAIRCREDIT (2851)](STAIRCREDIT.md)，$i,b_i,G_i,T_i,u_{pi},\phi_u$ 取 [DUALORDER (2532)–(2536)](DUALORDER.md)、POWERDUAL (2867) 的保留类型及各量。也可放开 (2532)。以下对任一列均须成立，可逐列选择参数。新增的素数求和只用第一族 $(1,1,1)$ 和各奇 $d\ge p^{.18}$ 的 $(d,d,d)$。其余继承 POWERDUAL §1 的逐项清单，含 [USEFIELDS](USEFIELDS.md)。

### 1.1 对大素因子组成的指标不限制上端

对 $p>2^{4096}$ 取
$$
 Z'_p=2^{-31}\sqrt p\!
    \sum_{\substack{d\mid C,\ d\ge p^{.18}\\ P^-(d)^4>d}}
                   \frac{\pi_{b(d)}}d,\qquad
 \delta'_p=\delta_p+\frac{Z'_p}{KC}.                                 \tag{2920}
$$
其余 $Z'_p=0$，$\delta'_p=\delta_p$。按 (2796)，$b(d)=\lfloor\lg\lg d\rfloor\ge9$，$c=\lfloor\lg b\rfloor$，
$\pi_b=16/(3b(b-1))+1/(bc(c+1))$。有
$$
             \boxed{\quad 5\sum_p(Z_p+Z'_p)/M<.0000544 .\quad}       \tag{2921}
$$
$Z_p$ 是 (2796) 的旧额度。由 [FACTORINTEGRAL (2846)](FACTORINTEGRAL.md)，每个 $d$ 在 $1\le\log p/\log d\le50/9$ 的 $\sqrt p/M$ 总和 $<2.758$，只用第一族 $(d,d,d)$。用该文 (2848) 的 $\alpha=1$（第一族 $(1,1,1)$）、(2850)，左边至多
$$
  .000054386747083+
  \frac{5\cdot2.758\cdot1.556693}{2^{31}}(1/12+.8079)
                 < .000054396 .
$$
因此保留原 (2858) 的全部数值。新增部分尤其包括 $d=C$ 为大素数且 $C>p^{1/4}$ 的情形。

### 1.2 新的单颗函数

定义 $y=G_i x,\ u=u_{pi},\ m=b_i\min(1,u)$，在 $0\le x\le1$ 取
$$
 \begin{split}
 A_{pi}(x)&=\min_{0\le s\le1}\{b_i\phi_u(s)+y(1-s)\}\\
 &=\begin{cases}
   y-y^2/(2b_i u),& y\le m,\\
   b_i\phi_u(1),&y>m ,
 \end{cases}\\
 \Psi_{pi}(x)&=[A_{pi}(x)-\delta'_p]_+,\qquad
 \Psi_p(x)=\max_i\Psi_{pi}(x).
 \end{split}                                                        \tag{2922}
$$
无保留类型取零。$b_i>0,\ u>0$，解为 $s=y/(b_i u)$ 或 1，分界两值相同。全行按 (2868) 取 $H_{qr},\epsilon_q,\rho_{qr}$，包括 $B\ge\sqrt{\mathfrak G_{\rm ax}}$ 和 $0\le\epsilon\le\epsilon_0=.000001845$，写
$$
 \begin{split}
 R^{\rm net}_{qr}=\sup_{0\le x\le1}
  \left(\sum_{a\ge1}q^{1-a}\sum_{p:D=q^ar}\Psi_p(x)
                   -H_{qr}x-\rho_{qr}x^2\right),\qquad
 \rho_{qr}=\frac{5q\epsilon_q}{2\mathcal L_q(r)},\quad
 \epsilon_q=\epsilon+B\mathbf1_{q\ge2^{255}}.
 \end{split}                                                        \tag{2923}
$$
**定理。** 在所列 GRH 下，以下一条仍未证明的算术条件蕴涵原 (12)、(N)、LP，再加 A2、V 得 [REPORT §3](REPORT.md) 的密度结论，
$$
 \boxed{\quad B+5\sum_{q,r}\frac{K}{qr}R^{\rm net}_{qr}
            \le .101275996229+(\epsilon_0-\epsilon)/2 .\quad}         \tag{2924}
$$
$q,r$ 取全部奇素数 $q$ 和 $P^+(r)<q$ 的正奇数，含 $r=1$。可逐个有限面板核验，先逐组取最大值再求和。超额非负，有限部分和的上确界与全式等价，见 POWERDUAL §1 的有限解释和 $H_{qr}$ 单边逼近。

**证明。** 在 POWERDUAL (2871) 中，按一个共同的 $x=x_{qr}$，对每颗依实际类型选三份
$$
       z=\min(s,1/u),\qquad s-z,\qquad1-s.
$$
第一份已与所有其它颗的第一份和原已付第二类一起用 (2871) 线性化，逐颗只须付 $(5K/D)b_i u z^2/2$；第二份按均值付 $(5K/D)b_i(s-z)$；第三份在同一检验向量上付 $(5K/D)G_i x(1-s)$。三笔相加才使用 (2921) 和其余 (2851) 额度。因此可在所选面板上逐颗用
$A_{pi}(x)\le\delta'_p+\Psi_p(x)$。对 $s$ 的选择允许依赖 $x$，因为 (2871) 与低位投影对任意份额同时有效；各颗的实际目标从未改变。这样 $H_{qr}$ 的费用与 (2872) 的平方扣项保持原样。由 (2858) 得 (2924)。

逐个 $s$ 有 $[c+t-\delta'_p]_+\le[c-\delta_p]_++t$ 对 $t\ge0$ 成立。取最小值得 $\Psi_p\le\Phi_p$，故 (2869) 蕴涵 (2924)。真正的区别是对小 $x$ 有一段**完全免费**的区间 $G_i x\le\delta'_p$。例如局部取 $b_i=G_i=u=1$，$\delta_p=\delta'_p=1/8$，$x=1/10$，(2867) 为 $1/20$ 而 (2922) 为 0。这个例子仅比较函数。

### 1.3 一次算出恰好的二次上界

写 $\Delta=\delta'_p$，对每个保留类型取
$$
 \lambda_{pi}=
 \begin{cases}
  0,&\Delta\ge b_i\phi_u(1),\\
  +\infty,&\Delta=0,\\
  G_i^2(1/(4\Delta)-1/(2b_i u)),&0<2\Delta\le m,\\
  G_i^2(b_i\phi_u(1)-\Delta)/m^2,&\text{其余}.
 \end{cases}                                                        \tag{2925}
$$
行序优先。则 $\lambda_{pi}=\sup_{0<x\le1}\Psi_{pi}(x)/x^2$，$\Delta>0$ 时至多 $G_i^2/(4\Delta)$。在未截断的第一段将比值除以 $G_i^2$，得 $1/y-\Delta/y^2-1/(2b_i u)$，在 $2\Delta$ 处转为递减，第二段的正部在分界后不增。因 $G_i\ge b_i\ge m$，分界在所求范围。粗界由 $[y-\Delta]_+\le y^2/(4\Delta)$。

若挑出任意一些 $(p,i)$，逐个 $q,r$ 满足
$$
    \sum_{a\ge1}q^{1-a}\sum_{p:D=q^ar}
       \max_{i:\,(p,i)\ {\rm 挑出}}\lambda_{pi}\ \le\ \rho_{qr},
                                                                    \tag{2926}
$$
可从该行移走挑出的类型，代价是在 (2923) 将 $\rho_{qr}$ 减去左边（空集最大值为 0）。确实对所有 $x$，原最大值不超过余下最大值加被移走各型的最大值。只按真实保留的标签收一次，若该行清空，$R^{\rm net}_{qr}=0$。也可直接在原行核 (2923)，不用减款后的版本。

### 1.4 有限检验

~~~sh
python3 -I -B -S code/netdual.py | cmp - code/receipts/netdual.txt
~~~

额外支付上整至 $10^{-18}$ 为 $.000000008908996626$，合计至多 $.000054395656079626$。程序核了 12241 个有理实例，逐项比较三个份额的直接目标值、(2922)、(2867) 和 (2925)；582 个有限的最小二次常数均在所给的点上取等。8130 次函数值严格减少，5421 次由正变零。这是对函数的检验，不是关于真素数被删比例的抽样。

## 2. 固定共同阶后筛一次（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本节只用 §1 的 GRH 和各自已列的适用域。两个整数筛均无 GRH。与 [TWOINDICES (542)](TWOINDICES.md) 和 [ARITHROW (617)](ARITHROW.md) 相比，本节直接使用所有窗共用的 $x_{qr}$，不逐窗分 $j^{-6}$。在 $C$ 的最小素因子很大时可越过只比较幂次产生的临界点。

对每个 $D$ 任取非负非减函数 $G_D(C)$，可以取常数 1，$J(D)=D/\varphi(D)$，$b=b(C)$。在
$p>2^{4096},\ C\ge p^{.18}$，令
$$
       T(C)=\max\{2^{-22},\
                 2^{-35}(\log C)^2\mathbf1_{P^-(C)^4>C}\}.
$$
允许在 (2926) 中同时挑出所有满足下式的类型，
$$
 \boxed{\quad
  G_i\le G_D(C),\quad
  a(a+1)KJ(D)\mathcal L_q(r)G_D(C)^2 C^3
          \le\epsilon_q Q\sqrt{p-1}\,\pi_b T(C).
       \quad}                                                       \tag{2927}
$$
代价最多为 (2923) 的整项 $\rho_{qr}$。可以只给一个、或多个 $q,r$ 做，亦可在 (2927) 右边给特定组加因子 $\theta\in[0,1]$，将该组的代价上界降为 $\theta\rho_{qr}$。代价只在有挑出项时才需扣。$\epsilon_q=0$ 的行须另行处理。

### 2.1 双式筛的短证明

对 $H\ge2^{512}$，取奇数 $D$，有
$$
 \#\{1<C\le H:\ 2CD+1\text{ 素},\ P^-(C)^4>C\}
        \le 75 J(D) H/(\log H)^2 .                                 \tag{2928}
$$
查过 [PRIMEINDEX (515)](PRIMEINDEX.md)、[PRICE (43)](PRICE.md) 和基线 [P135 §2.1](../n-tail-20261213/WINDOWS.md)。这里使用 (515) 证明的筛恒等式，改变截断和左端点，不对 $C$ 本身要求素数。取 $z=H^{.24},\ b'=2D$。$C\le H^{.96}$ 直接收 $H^{.96}$。其余合格的 $C$ 使 $C(b'C+1)$ 的全部素因子严格大于 $z$。故仍按 (515) 的平方权在 $1\le C\le H$ 上计，主项上界及误差分别为
$$
   \frac{2b'H}{\varphi(b')\log^2 z}
     =\frac4{.24^2}\frac{J(D)H}{(\log H)^2},\qquad
       z^2(1+\log z)^2 .
$$
确实该证明中的 $G\ge\varphi(b')\log^2 z/(2b')$ 没有对 $z$ 加下限，每个模数的一类计数误差仍至多 1。令 $w=\log H\ge350$，$w^2(e^{-.04w}+e^{-.52w}(1+.24w)^2)<1$，两项递减。于是 (2928) 成立。

### 2.2 逐行求和

固定 $q^a r=D$。将选出的素数按 $T$ 由哪项给出分两部分，平手任选。每一部分取 $H$ 为选出的最大 $C$，无项则省去；可先对有限面板做。每个 $C$ 至多对应一个位置。用 $d=C$ 的 (2796) 第一项，及 (2920)，由 (2925) 有
$$
 \max_i\lambda_{pi}\le
 \frac{K G_D(C)^2 C^{3/2}}{\pi_b\sqrt{2D}}
 \begin{cases}
    720000\cdot2^b &\text{第一部分},\\
    2^{29}          &\text{第二部分}.
 \end{cases}                                                       \tag{2929}
$$
这里最大值只取挑出的类型，$\sqrt p>\sqrt{2CD}$。两上界在各自部分都可用最大 $H$ 代 $C$，因 $\pi_b$ 不增。对第一部分用 (43) 的 $4J(D)H/(1+\log H)$，对第二部分用 (2928)。再在该部分的 $H$ 用 (2927)，其中 $C^3/\sqrt{p-1}=C^{5/2}/\sqrt{2D}$。乘 $q^{1-a}$ 后两部分合计至多
$$
       \frac{q\epsilon_q}{a(a+1)\mathcal L_q(r)}
       \left\{\frac{2880000}{2^{22}\log 2}+\frac{75}{64}\right\}
           <\frac{5q\epsilon_q}{2a(a+1)\mathcal L_q(r)}.
$$
用到 $2^{b(H)}\le(\log H)/\log 2$。和遍 $a\ge1$ 得 (2926)。这里保留 $C$ 的素因子限制到计数那一步；只取 (2846) 而把同一阶的所有 $C$ 看成整数，会失去 (2927) 的两个对数。

### 2.3 一个显式的 $3/8$ 边界

给出不用算大乘积的范围。对所有 $q,r$，
$$
             K J(D)\mathcal L_q(r)< 2^9 r^{3/2}.                    \tag{2930}
$$
在 [LOWDIAGONAL (2863)](LOWDIAGONAL.md) 只取 $A=1$，其概率为 $63/(64\cdot33)+1/128$。先取 $r=1$。奇素数 $\ell<256$ 的第零因子相乘小于 $1.88$，见下方有理核验。$h\ge9$ 时 $(2^{h-1},2^h]$ 中每个素数都整除中间二项式 $\binom{2^h}{2^{h-1}}<2^{2^h}$，个数至多 $2^h/(h-1)$，故其 $1/(\ell h)$ 和至多 $2/(h(h-1))$。每个第零因子的对数至多 $(12/5)/(\ell h)$。因此其余乘积小于 $e^{.6}<1.83$，给出 $\mathcal L_q(1)<100$，这里实际得到 $U_1(q,1)/\theta_1<100$。

令 $U_i=U_{\ell,i}(1)$。从零次改到 $i\ge1$，含 $KJ$ 的局部比为 $I(\ell)J(\ell) U_i/U_0$。$\ell=3$ 时 $U_i=2^{i+1}-.8,\ U_0=19/15$，$i=1$ 比值 $96/19<3^{3/2}$，以后相邻比 $<3$。$\ell\ge5$ 时 $h=\lceil\lg\ell\rceil\ge3$，$U_i\le(3/2)h^i$，因为 $U_0$ 中的几何和在 $i>0$ 时改为 $1/(1-z)\le h/(h-1)$，然后加 $h+\dots+h^i$。$\ell=5$ 的比值至多 $(5/2)3^i<5^{3i/2}$。$\ell\ge7$ 时 $I(\ell)J(\ell)\le7/3$，用 $h\le\ell/2$ 得同样的 $\ell^{3i/2}$ 上界。另有 $\kappa_q J(q)\le 2$。相乘得 (2930)。

令 $\epsilon_q\ge 1/16$，例如 $q\ge2^{255}$ 且 $B\ge1/16$。取 $G_D=1$。零型和满足 $16k^2\le D$ 的所有保留类型均有 $G_i\le1$。在本节范围内，由 $Q=(p-1)/(2Cr)$，以下任一式足以使它们满足 (2927)，
$$
 \boxed{\quad
  a(a+1)r^{5/2}C^4\le
      \pi_b(p-1)^{3/2}
      \max\{2^{-36},\ 2^{-49}(\log C)^2\mathbf1_{P^-(C)^4>C}\}.
 \quad}                                                            \tag{2931}
$$
特别若 $D=q$ 本身是素数，$P^-(C)^4>C,\ b(C)\ge30$，则
$$
       C\le(p-1)^{3/8}\left(\frac{\pi_b(\log C)^2}{2^{50}}\right)^{1/4}
                                                                        \tag{2932}
$$
已足够。括号内严格大于 2，且随 $b$ 趋向无穷而趋向无穷，因 $\pi_b\ge 5/b^2,\ \log C\ge .69\cdot2^b$，在 $b=30$ 核左端即可。故已包含 $C\le p^{3/8}$ 并越过该点。若同一阶中还有未挑出的其他类型或指标，只按 (2926) 一次占用平方项，仍须核余量，不能据此删去整个阶。

### 2.4 检验

~~~sh
python3 -I -B -S code/netcut.py | cmp - code/receipts/netcut.txt
~~~

两部分的常数合计向上取到 $10^{-12}$ 为 $2.162495068970$。在 (2930) 第零因子乘积核到 $1.876692575793$，除概率并加尾部后上界 $91.237002990387$。固定 $b=30,32,36,40$，(2932) 括号的四次根下界分别为 $1.399,2.666,10.097,38.484$。另对 $5<p\le400000$ 的惰性素数按同阶和两个筛条件分开，核 $C>1$ 的 1172 个位置，包含 6 个重复行。放开真分裂后候选共 1335。小表用于核整除和单调放大，未对它使用 $4096$ 或 $512$ 的起点结论。
