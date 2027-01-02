# 两族高度不超过 1/2 的零点和稀疏局部表

## 1. 远段两个目标一起取价（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [REPORT §§2–4](REPORT.md) 的 schedule C、全部真实历史、任意有限面板、固定 parity、每颗一次选定的目标及 (4400) 的四个 $\mathbf B_c,a_c$。本篇给出另一条**充分**输入。远段不需要真阶和逐颗素数表。保留的低零点只到绝对高度 $1/2$，含实零点和两个端点，计重数。需要局部校正。继承的 (4400) 用域仍见 REPORT。本篇为新上界所加的用途仅有下列 $([a,e],u,v)$ 的两个 Dedekind zeta 函数，包括在截断以上用它们的 GRH。没有扩大假设。

### 1.1 行、域与符号

行集、$W_*$ 用 [TILTED (4060)–(4061)](TILTED.md)。逐行取正奇数 $u,v,d$，其中 $d$ 平方自由，允许 1。记
$$
 m=[u,v],\quad b=(u,v),\quad t=m/b,\quad a=md,\quad L=\ln a,\quad
 A=\max(256\ln 2,\ln(2md^2)),\quad S=\ln m+\tfrac16\ln 2.
$$
取 $A\le B$，其余限制与权见表。$I(t)$ 仍在 $\ell\le31$ 的不同素因子各取 $4/3$，其余取 2。
$$
\begin{array}{c|c|c|c|c}
 \iota&\text{限制}&B&\sigma&W_*\\\hline
 0&u=v=m\ge2^{42}&6S&1/2&21m/A\\
 1&m\ge2^{63}&\ln(3m^2b^2)&5/6&56 I(t)(mb)^{2/3}/A .
\end{array}                                                        \tag{5000}
$$
每行 $S\le A\le B\le6S$，$L>29$。写 $[e]$ 代表下标 $e$ 上的单位权。按目标选带符号的权 $\nu_e$，$e$ 只在 $1,3,5,15$ 中取。
$$
 \begin{array}{c|cccc}
   &00&01&10&11\\\hline
 \iota=0&0&[1]-[5]&[3]&[1]-[5]+[15]\\
 \iota=1&[1]&[1]&[1]&[1]
 \end{array}                                                       \tag{5001}
$$
用 $a_e=[a,e]$，$K_e=\mathbb Q(\zeta_{a_e},9^{1/u},25^{1/v})$，$K'_e=K_e(i)$，$n_e=mb\varphi(a_e)$，$n=n_1$。相同域在同一行可先合并。令
$$
 D_e(\ell^k)=\frac{c_{K_e}(\ell^k)}{n_e}
                   -\frac{c_{K'_e}(\ell^k)}{2n_e},\qquad
 D^\nu=\sum_e\nu_eD_e .                                             \tag{5002}
$$
$c_F$ 是 $-\zeta'_F/\zeta_F$ 的系数。只在 §1.3 的少数位置取值，公式见 [LOCALFACTOR (4701)–(4704)](LOCALFACTOR.md)，底数 $\ell$ 总为素数，$k$ 为正整数。

### 1.2 每行至多两个球面投影

令 $\mathcal X$ 含 $A$，若 $.8A+3S<B$ 则再含 $.8A+3S$。逐个 $x\in\mathcal X$ 置
$$
 \delta=.8/x,\quad r=1/2-\delta,\quad w=.4x+1.5S,\quad
 T=\sqrt{x^2+(w/r)^2},\quad D_x=80T\sqrt w\,e^{-w-\sigma x}.          \tag{5003}
$$
$D_x$ 为标量，区别于 (5002)。在单位球面的均匀概率面积元上乘 $e^{rT X}$，按 $(X,Y,Z)\mapsto TZ$ 投影，再与六个 $[-1/6,1/6]$ 上的均匀概率测度卷积，所得密度记为 $\Psi_x$。不另作归一。置
$$
 \begin{split}
 \Omega_x(s)&=\frac{\sinh(T\sqrt{r^2+s^2})}{T\sqrt{r^2+s^2}}
                       \left(\frac{\sinh(s/6)}{s/6}\right)^6,\\
 g(z)&=\sum_{x\in\mathcal X}\tfrac12D_x(1-\cos(\delta z))\Psi_x(z),\\
 H(y)&=\sum_{x\in\mathcal X}\tfrac12D_x\left(\Omega_x(iy)
        -\tfrac12\Omega_x(i(y+\delta))-\tfrac12\Omega_x(i(y-\delta))\right).
 \end{split}                                                       \tag{5004}
$$
商在 0 取连续值。$\delta,r,w,T$ 都随 $x$ 变。高度预算中恰给两个平移各留 $\delta$。这里用的是压住区间内指数所需的**下界**，不要求函数在该区间近似常数。

### 1.3 一个带符号的输入

设 $\mathcal E$ 包括 $\ell\mid30a$ 的全部 $(\ell,k)$，以及
$$
  \ell\nmid30a,\qquad \ell<aL^{24},\qquad
  k\ge3\text{ 奇},\qquad \ell^k\equiv1\bmod a
$$
的位置。统一只留 $k\ln\ell\le11L$。以 $\sum_F^{1/2}$ 表示开头规定的零点表，对每行定义
$$
 \begin{split}
 Z_c&=\sum_e\frac{\nu_e}{n_e}
            \left(\tfrac12\sum_{K'_e}^{1/2}H(\gamma)-\sum_{K_e}^{1/2}H(\gamma)\right),\\
 P_c&=\sum_e\frac{\nu_e}{n_e}\int_{\mathbb R}g(z)\cosh(z/2)\,dz,\qquad
 C_c=\sum_{\mathcal E} D^\nu(\ell^k)\frac{2g(k\ln\ell)}{\ell^{k/2}},\\
 Y_c&=Z_c+P_c-C_c .
 \end{split}                                                       \tag{5005}
$$
对每个 $a$，局部位置数至多
$$
  18L\left(2L+(L^{24}+1)
       \exp((13+2\ln H_0)L/H_0)\right),\qquad H_0=\ln L\ge6.         \tag{5006}
$$
$H_0<6$ 时可用 $18L(2L+aL^{24})$。将 TILTED §4 的 $U$ 取成 $L^{24}$，该计数证明只用长度 $Ua$ 和 $k\ln\ell<12.2L$，无须该文其它估计的 $U\le L^4$。位置数随 $a$ 为 $a^{o(1)}$。没有承诺单个局部位置或求零点的实用代价。

**定理。** 加上以下一个输入即得 (4400)，从而 (12)、(N)、LP，加上 REPORT §4.2 的 A2 和 V 即得 $\operatorname{density}(E)=0$。
$$
 \boxed{\quad\max_{c}\frac{\displaystyle
   \mathbf B_c+\liminf_{N\to\infty}
       \sum_{\rm rows:\ a\le N} W_*Y_c+2^{-49}}{a_c}
          \ \le\ 1 .\quad}                                         \tag{5007}
$$
**(5007) 未证。** 也可删去各行 $P_c$，同时把 $2^{-49}$ 换成 $2^{-20}$。不同输入均先在同行内按符号相加，再作部分和。与 [CARDINALLIFT (4721)](CARDINALLIFT.md) 的用法不同，(5007) 只在原模数及与 $3,5,15$ 的最小公倍数上取零点，不再用幂次提升来读取局部项。低高度并未解决带符号和本身的大小。以下还核对未扣高次幂的费用，排查其单独导致发散的可能。

**已核对的来源。** 比较 [SPHERE §2](SPHERE.md)、[ZEROBAND §§1–2](ZEROBAND.md)、[TILTED §§1–5](TILTED.md)、[CARDINALLIFT §§2–4](CARDINALLIFT.md) 和 [TRACEFIT §1](TRACEFIT.md)。球面投影和显式公式均用本库证明。这里为高度 $1/2$ 配两个带指数的区间，另作平移和权的计算。没有引用外部未核实的极值或采样定理。

## 2. 真素数的下界及截断（P-GRH-60 续，CONDITIONAL）

### 2.1 在需要的位置逐点下界

由 (5003) 得
$$
 \begin{gathered}
 x\ge A>176,\quad 1/6\le S/x\le1,\quad .65x\le w\le1.9x,\qquad
 .495<r<.5,\\
 T<4x,\quad w\le3.9S,\quad T+1<11L,\qquad
                    D_x<450x^{3/2}e^{-w-\sigma x}.                \tag{5008}
 \end{gathered}
$$
支撑界用 $x\le6S,\ T/S\le\sqrt{36+(3.9/.495)^2}$，以及 $S\le L+(\ln2)/6$。球面直接给 $\int\Psi_x(z)e^{s z}dz=\Omega_x(s)$，先对实 $s$ 旋转，再用整函数的幂级数延拓，见 SPHERE (2275)。未平滑的投影在 $|z|<T$ 的密度为
$$
 \frac1{2T}\frac1{2\pi}\int_{-\pi}^\pi
              \exp(F(z)\cos\theta)\,d\theta,\qquad F(z)=r\sqrt{T^2-z^2}.
$$
它偶且随 $|z|$ 不增，正负角余弦配成 cosh 即见。六次移动平均后至少 $C^5$。故 $g$ 为非负偶函数、$g(0)=0$、支撑在 $[-11L,11L]$，其 Fourier 变换正是 (5004) 的 $H$。

令 $y=.8x+3S=2w$。对 $x\le z\le y$，有 $y< T$，且
$$
     F(z)^2=w^2-r^2(z^2-x^2)
        \ \ge\ w^2-(z^2-x^2)/4
        \ \ge\ (w-(z-x)/2)^2 .
$$
末步两边相减为 $(z-x)(w-z/2)$。因此 $w\ge F(z)\ge x/2$。在角积分只取 $|\theta|\le1/\sqrt{F(z)}$，用 $e^{-1/2}/\pi>1/6$ 得角平均至少 $e^{F(z)}/(6\sqrt w)$。六次移动平均的总平移有一半质量在 $[0,1]$，此时从 $z$ 减去平移只会增加原密度，故
$$
          \Psi_x(z)\ge \frac{e^{w-(z-x)/2}}{24T\sqrt w}.
$$
又 $.8\le\delta z\le3.04<\pi$，$1-\cos(.8)>.3$，由余弦级数至四次即可。代 (5003) 得该项的 $2g$ 贡献至少 $e^{-\sigma x-(z-x)/2}\ge e^{-\sigma z}$。第二个区间若存在，右端为 $.64 A+5.4S>6S$。所以
$$
                   2g(z)\ \ge\ e^{-\sigma z}\quad (A\le z\le B).   \tag{5009}
$$

### 2.2 四列的符号与真价

只供证明用，令
$$
 \Pi_c=\sum_{\ell\nmid30a}D^\nu(\ell)\frac{2g(\ln\ell)}{\sqrt\ell},
 \qquad H_{{\rm pp},c}=\sum_{\substack{\ell\nmid30a,\ \ell\ge aL^{24}\\k\ge3\ {\rm odd}}}
                    D^\nu(\ell^k)\frac{2g(k\ln\ell)}{\ell^{k/2}} .
$$
两和中 $\ell$ 均为素数。按 [TILTED (4070)](TILTED.md)，$D_1(\ell^k)$ 或为 0 或为 $\ln\ell$。非零时必有 $\ell^k\equiv3\bmod4$，$a\mid\ell^k-1$，两个根式幂条件均成立。$D_e$ 只再要求 $e\mid\ell^k-1$。令 $b_e$ 为此条件的指示函数。则 $\iota=0$ 四列的 $D^\nu/D_1$（在分母非零时）分别为
$$
             0,\quad 1-b_5,\quad b_3,\quad 1-b_5+b_3 b_5 .          \tag{5010}
$$
$\iota=1$ 为 1。两和均非负。一次项上，(5010) 逐列不小于 (4457) 的 $\varepsilon_{\ell,c}$。事实上，$\ell\equiv3\bmod4$，有限域中 $-3$ 是平方恰当 $X^2+X+1$ 有根，等价于 $3\mid\ell-1$。所以 $3$ 是非平方恰当 $b_3=1$。若 $b_5=1$，取五阶元 $\xi$，$\xi+\xi^{-1}$ 满足 $Y^2+Y-1=0$，故 5 为平方。这证明 01、11 的排除以及 10 的精确指示。对 $\ell\mid30a$ 无须用此比较，相关项全在 (5005) 中逐项扣回。

于是
$$
                   \mathcal R_c\le\sum_{\rm rows}W_*\Pi_c .          \tag{5011}
$$
确实，(4400) 远段逐颗先放大到 $5K(\varepsilon_{p,c}f_0+f_1)/M$。用 TILTED §2 的同一选行，$m=C$ 或 $(u,v)=(M/h_p,M/g_p)$，并取 $d\mid M/m$ 平方自由且 $d\le\sqrt{M/m}$。这些行有 $a\mid M$，$\ln p\in[A,B]$，且 $p\nmid30a$。按 (5009)、(5010)，各行在 $p$ 处所得至少为 (4067) 证明所需的 $\ln p/p^{1/2+\sigma}$ 乘该型指示。余下各项非负，故结论对无穷和也成立。

### 2.3 高度以外的绝对误差

本节逐一使用 (5001) 选中的 $K_e,K'_e$ 两个 Dedekind zeta 的 GRH。次数 $n_e,2n_e$ 由 [SPLIT §2](SPLIT.md) 给出，根判别式均至多 $30\cdot15a^3$。两域全虚。将 [TRACEFIT (355)](TRACEFIT.md) 分别除以次数，按 $K'_e$ 减 $K_e$ 相减，再乘 $\nu_e$ 合并。Gamma 项相消，判别式项用 $g(0)=0$。极点合计为 (5005) 中的 $P_c$，见 [TILTED (4069)](TILTED.md) 的符号约定。由 (5008) 和好底数只有奇幂，
$$
   Z_c^\infty+P_c-C_c=\Pi_c+H_{{\rm pp},c} .                         \tag{5012}
$$
这里上标 $\infty$ 取完整高度。各域 $F$ 用 (6) 在 $3/2$ 取实部，得
$$
  \frac1{[F:\mathbb Q]}\sum_F \frac1{1+\gamma^2}
      \le 3+\tfrac12(3L+\ln450)<2L
$$
同 TILTED (4072)。不要求不同域的零点独立。

对 $|y|>1/2$，$y'=y,y+\delta,y-\delta$ 均有 $|y'|>r$。球面因子为 sinc，模至多 1。由 $\delta<.005$，
$$
    (1+y^2)|\Omega_x(iy')|\le
          (1+(|y'|+.005)^2)\min(1,(6/|y'|)^6)<38 .
$$
右边在 $|y'|=6$ 最大。于是每个 $e$ 的两域误差合计至多 $4L\cdot38\sum_x D_x$。写 $B_0'=m,\ B_1'=I(t)(mb)^{2/3}$。由 $x\le3.8A$，每个 $e$ 的误差乘 $W_*$ 不超过
$$
 \begin{split}
  2^{25} A^{3/2}B'_\iota\exp(-.4A)\,
                      m^{-2-\iota/3}d^{-1-2\iota/3}.                \tag{5013}
 \end{split}
$$
这里 $4\cdot38\cdot450\cdot56(1+3.8^{3/2})<2^{25}$，且
$w+\sigma x\ge .4A+(1/2+\iota/3)A+1.5S$，再用 $A\ge\ln m+2\ln d$。

取 $\eta=1/128$。从 $e^{-.4A}$ 取出 $a^{-\eta}$，再用 $A^{3/2}e^{-(.4-\eta)A}\le178^{3/2}2^{-100}$。按奇数用 $\sum n^{-s}\le1+1/(2(s-1))$。如 (4075)，每个 $b,t$ 有 $2^{\omega(t)}$ 对根分母，乘 $I(t)$ 后可用 $\tau_4(t)$，即有序四因子数。两型求和分别给 $65^2$ 和 $65(7/4)^5$，因为第二型留下 $b^{-1-\eta}$ 及 $t,d$ 的指数至少 $5/3$。考虑至多三个 $e$，得
$$
 \begin{split}
 \sum_{\rm rows} W_*|Y_c-\Pi_c-H_{{\rm pp},c}|
   &\le 3\cdot 2^{25}178^{3/2}2^{-100}
                         (65^2+65(7/4)^5)<2^{-49}.                \tag{5014}
 \end{split}
$$
按有限部分和应用 (5011)、(5014)，$N\to\infty$ 取下极限，便证 (5007) 的第一种用法。无需任何和的预先收敛假设。

## 3. 极点项的合计（P-GRH-47 续，PROVED）

本节及 §4 不用零点假设。对每个 $c$，
$$
          0\le P_c,\qquad \sum_{\rm rows}W_*P_c<2^{-21}.             \tag{5015}
$$
先看 $\nu$ 的符号。由 $a\mid a_5\mid a_{15}$，$\sum_e\nu_e/n_e$ 在 0 与 $1/n$ 之间，包括 11 列。因此只需估 (5005) 的单个积分。取
$$
  \Delta=T\sqrt{r^2+1/4}-w-x/2,\qquad u_*=S/x.
$$
有
$$
 \begin{split}
 \Delta&=\sqrt{(w+x/2)^2+(w/(2r)-rx)^2}-(w+x/2),\\
 0&<w/(2r)-rx
   =1.5S-.1x+.8+\frac{.8w}{rx}
   \le1.5S-.1x+1.45+2.43u_*\\
 &\hspace{39mm}\le(1.514u_*-.091)x,\\
 \Delta&\le .456 S-.064 x.                                          \tag{5016}
 \end{split}
$$
最后一步是对
$\sqrt{(.9+1.5u_*)^2+(1.514u_*-.091)^2}-(.9+1.5u_*)$
在 $[1/6,1]$ 取弦。函数凸，因根式是仿射向量长度。两端分别不超过 $.012,.392$，直接平方即可。

$\Omega_x(1/2)\le1.2 e^{T\sqrt{r^2+1/4}}/T$，因六个移动平均的乘积至多 $e^{1/2}$，且 $\sqrt{r^2+1/4}>.7$。用 $0\le1-\cos\le2$，每个 $x$ 的积分至多 $96\sqrt w\,\exp(\Delta-\iota x/3)$。合计给出
$$
      nP_c\le384\sqrt S\exp(.456S-(.064+\iota/3)A).                 \tag{5017}
$$

### 3.1 平均的初等界

写 $R(v)=v/\varphi(v)$，对奇数有
$$
 R(v)=\sum_{h\mid v}\frac{\mu(h)^2}{\varphi(h)},\qquad
 \sum_{h\ {\rm odd}}\frac{\mu(h)^2}{h\varphi(h)}
 =\prod_{\ell>2}\left(1+\frac1{\ell(\ell-1)}\right)
 \le\exp\left(\sum_{k\ge1}\frac1{(2k)(2k+1)}\right)
 = e/2<1.36 .
$$
两式按素因子展开，末和用 $1-\ln2$。以下和均限奇数，$z>1$，$N\ge1$。先对 $h$ 求和得
$$
 \begin{split}
  \sum_{N\le v<2N} R(v)&\le2.72 N,\qquad
  \sum_{v\le N}R(v)/v\le1.36(1+\tfrac12\ln N),\\
  \sum_v R(v)/v^z&\le1.36(1+1/(2(z-1))).
 \end{split}                                                       \tag{5018}
$$
首项放宽到所有 $v<2N$ 后每个 $h$ 至多 $2N/h$ 项。又 $R(cd)\le R(c)R(d)$。因两型都有 $d\le m^{5/2}$，在 $1/n$ 中先把 $R(a)$ 放成 $R(m)R(d)$，则 $d$ 的和因子最多 $1.36(1+1.25S)$。

### 3.2 两个行集

对 $\iota=0$，$W_*/n=21R(a)/(Am^2d)$。令 $s_j=(j+7/6)\ln2$，按 $2^j\le m<2^{j+1}$ 取 $j\ge42$。(5017)–(5018) 给每组上界
$$
     21\cdot384\cdot2.72\cdot1.36
          \frac{(1+1.25s_j)\sqrt{s_j}}{176}
                  \ 2^{.456(j+7/6)-.064\cdot256-j}.                 \tag{5019}
$$
首项用 $s_{42}<30$ 后小于 $8.1\cdot10^{-8}$，相邻比不超过 $2^{-.544}(1+1/(42+7/6))^{3/2}<.72$。总和小于 $2.9\cdot10^{-7}$。

对 $\iota=1$，$W_*/n=56R(a)I(t)/(A b^{5/3}t^{4/3}d)$。取 $\xi=1/40$。从 $b,t$ 同时提取 $m^{-1/3+\xi}$。用 $S\le A$，
$$
   .456S-(.064+1/3)A-(1/3-\xi)\ln m
     \le -\beta A+(\ln 2)/18,\qquad
               \beta=2/3-.392-\xi>0 .
$$
因 $(1+1.25S)/A\le1.3$，$\sqrt S e^{-\beta A}\le14\cdot2^{-256\beta}$，用 (5018) 对 $b$ 取 $z=4/3+\xi$，对分解 $\tau_4(t)$ 的四个奇因子各取 $z=1+\xi$，得总价至多
$$
    56\cdot384\cdot1.36\cdot1.3\cdot14
       \cdot(1.36\cdot2.5)(1.36\cdot21)^4
          \,2^{1/18-256\beta}<8\cdot10^{-8}.                        \tag{5020}
$$
合并即得 (5015)。由 (5014) 也就得到 (5007) 删去极点的一版。

## 4. 剩余高次幂的合计（P-GRH-47 续，PROVED）

尽管 (5012) 只用到剩余高次幂的非负性，下面还证明
$$
               \sum_{\rm rows}W_* H_{{\rm pp},c}<2^{-56}.           \tag{5021}
$$
写 $z=k\ln\ell\ge3L$。由投影密度上界及平滑距离至多 1，$2g(z)$ 的单个 $x$ 项至多
$$
   80\sqrt w\,\exp\left(-\sigma x
        -\frac{r^2}{2w}((z-1)^2-x^2)\right).                        \tag{5022}
$$
确实在支撑内 $z-1\le T$，未平滑时角平均至多 $e^{F(z-1)}$，对平方根用切线界
$F(z-1)\le w-r^2((z-1)^2-x^2)/(2w)$。在支撑以外直接为零。

在 (5022) 的负指数中再加入 $1.5L$，得到
$$
 \sigma x+\frac{r^2}{2w}((z-1)^2-x^2)+1.5L
           \ge (2+\iota/3)\ln m+\ln d+x/4 .                         \tag{5023}
$$
为证此式，仍用 $u_*=S/x$，则 $z-1\ge3S-1-\tfrac12\ln2\ge (3u_*-.008)x$，$.244<r^2<.25$。用 $L\ge\ln m$，$x\ge S$，只须
$$
      .5-.5u_*+\frac{.244(3u_*-.008)^2-.25}{.8+3u_*}\ge.25 .
$$
移项乘正数 $.8+3u_*$，所得二次式在 $1/6$ 为正，导数在其右侧为正。

取 $U=L^{24}$。在 $k=3$ 按模 $a$ 的根数至多 $3^{\omega(a)}$，在每个 $[(U+j)a,(U+j+1)a)$ 各取一次，按整数 $j\ge0$ 求和得
$$
   \sum_{\ell\ge Ua,\ \ell^3\equiv1\bmod a}\ell^{-3/2}
                       \le3\cdot3^{\omega(a)} a^{-3/2}U^{-1/2}.
$$
$k\ge5$ 奇时先取几何尾 $\ell^{-5/2}/(1-1/\ell)$ 再对所有整数 $\ell\ge Ua$ 积分比较，至多 $2(Ua)^{-3/2}$。又 $\ln\ell/A<6$，$\sqrt w\le2\sqrt A$。代入 (5022)、(5023)，每行余价至多
$$
 2\cdot56\cdot6\cdot80\cdot5\cdot2\,
   \sqrt A\,e^{-A/4} B'_\iota\,3^{\omega(a)}
                     m^{-2-\iota/3} d^{-1} U^{-1/2}.                \tag{5024}
$$
从指数项取出 $a^{-1/40}$，余下连 $\sqrt A$ 不超过 $14\cdot 2^{-57}$。如 (5013) 后的求和，对 $m,d$ 或 $b,d$ 分别用 $3^{\omega}\le\tau_3$，另对 $t$ 用 $2^{\omega(t)}I(t)3^{\omega(t)}\le\tau_{12}(t)$。两型合计上界为
$$
 2\cdot56\cdot6\cdot80\cdot5\cdot2\cdot14\cdot 2^{-57}
          \cdot21^6(1+(7/4)^{12})29^{-12}<2^{-56}.
$$
证毕。特别 $Y_c$ 与 $\Pi_c$ 在全表加权绝对差上至多损失 $2^{-49}+2^{-56}$，不对其正负子列分别取无穷和。

## 5. 数值核对（P-GRH-84 续，FINITE COMPUTATION）

[halfstrip.py](code/halfstrip.py) 用有理数上整平方根到 $2^{-80}$，另对 $\ln 2$ 和 $2^x$ 的小数部分用 [moments.py](code/moments.py) 的级数余项。$\pi$ 所需的 $3.14<\pi<22/7$ 见 [LOGSPLIT §4](LOGSPLIT.md) 的 arctan 计算与 [CARDINALLIFT §5](CARDINALLIFT.md) 所列正积分。将 (5014)、(5021) 放大 $2^{72}$ 并将最后的有理上界进位，分别得 4712690、49381。极点两型直接用 (5019) 首项上界除以 $.28$ 和 (5020)，乘 $2^{48}$ 上整为 80461488、20256910。

对 $x=176,177,256,65536,2^{40}$，$S/x=1/6+i/120$，$0\le i\le100$，逐个测试极点上界，另取区间两端与 19 个等距内点验 (5009) 的平方比较共 10605 次，对 (5023) 验 2525 次。用 fibrekit 的 $5<p\le2^{17}$ 惰性素数 6155 颗，仅缩尺看 (5001)、(5010) 及 TILTED §2 的 $d$ 选法。19767 个零型行中，四列按真实平方性得 $0,8393,12663,10256$ 个活跃项，上方指示给 $0,12558,12663,17149$ 项。对 74 个奇模数的极点比例和 4798 个好底数幂也作了同余核对。这些收据没有实测任何 Dedekind zeta 零点，也没有在小素数上使用 $p>2^{256}$ 的上界。

~~~sh
python3 -I -B -S code/halfstrip.py | cmp - code/receipts/halfstrip.txt
~~~
