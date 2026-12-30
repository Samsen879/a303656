# 47 等分的梯形权与有限三角多项式

## 1. 分裂不等式（P-GRH-03 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [SPLIT §1](SPLIT.md) 的实数 $X\ge2$，奇正整数 $m$，$u,v\mid m$，$d=uv\varphi(m)$，$c=3^{1-1/u}5^{1-1/v}$，$\mathcal P$ 为 $X<p\le2X$ 内满足 $m\mid M=(p-1)/2,\ u\mid M/h_p,\ v\mid M/g_p$ 的惰性素数。对普通列取 $d'=d,\ b=dc$。对 [PARITYEDGE §1](PARITYEDGE.md) 的可解符号列，$3\nmid m$ 时取 $d'=2d,\ b=dc\sqrt{20}$，并将 $\mathcal P$ 限于所需符号；空列直接略去。$3\mid m$ 时用普通列即可。令
$$
 n=47,\quad h=(\ln2)/n,\quad a=e^h,\quad
 U=\frac{(2a-1)(1-1/a)}{2h},\qquad V=\frac{\ln(2a)}2 .
$$
这里的小写 $h$ 只指格宽。则
$$
 \boxed{\begin{split}
  \sum_{p\in\mathcal P}\log p
    &\le \frac1{2d'}+U\frac X{d'}+
                   \sqrt2\cdot 2.243\,\sqrt X\ln(12b),\\
  \sum_{p\in\mathcal P}\frac{X\log p}p
    &\le \frac1{2d'}+V\frac X{d'}+
                       2.243\,\sqrt X\ln(12b).
 \end{split}}                                                           \tag{3641}
$$
有 $U<.51108,\ V<.353948$。在下文的**同一个**权上，极点、$J$ 和零点的三项可分别按式中系数界定。普通列只用两族 $(m,u,v)$ 的 Dedekind zeta 的 GRH。符号列只用第一族 $([60,m],u,v)$ 的 Dedekind zeta 的 GRH，通过 [PARITYEDGE (1220)](PARITYEDGE.md) 传给中间域。特别地
$$
  \boxed{\quad \theta=.99\quad}                                         \tag{3642}
$$
可用于 [CORRECTION §2](CORRECTION.md) 的缩放规则，包括 [EXACTSIEVE (1567)](EXACTSIEVE.md) 的**整份**容斥。此结论并未恢复旧 (1149)。

**方法依据。** 已查 [SPLIT §3](SPLIT.md)、[HATSEAL §2](HATSEAL.md)、[AUTOHAT §§2–3](AUTOHAT.md) 的 explicit formula 与三角权。下面直接证明所需的平移和形式，未用外文献中未经核对的数值常数。

## 2. 将全部频率放在一个圆上

用 [SPLIT §3.2](SPLIT.md) 的 $w$，参数改为 $a=2^{1/47}$。它在对数变量上是梯形，$[0,\ln2]$ 上为 1，两肩宽 $h$。故
$$
  w(e^x)=\sum_{\nu=0}^{n}(1-|x/h-\nu|)_+,\qquad
  W(s)=\frac{((2a)^s-1)(1-a^{-s})}{h s^2}
     =\frac{2(\cosh(hs)-1)}{h s^2}
                 \sum_{\nu=0}^n e^{\nu h s}.                            \tag{3643}
$$
分别以 $w(t)$ 和 $w(t)/t$ 为权，变换为 $W(s)$ 和 $W(s-1)$。$W(1)/2=U,\ W(0)/2=V,\ W(-1)=U$。在临界线上令 $s=1/2+i\gamma$；用 $r=e^{-h/2}$ 和
$$
 S(y)=\sum_{\nu=0}^{n}r^\nu e^{i\nu y},\qquad
 H(x)=\frac{2\sinh((h-|x|)/2)}h\,\mathbf1_{|x|\le h},
 \qquad\widetilde H(z)=\int_{\mathbb R}H(x)e^{zx}\,dx.
$$
由 [AUTOHAT (1383)](AUTOHAT.md)（也可直接积分），
$$
 \frac{|W(s)|}{\sqrt2}=|W(s-1)|
    =\widetilde H(i\gamma)|S(h\gamma)|,\qquad
 \widetilde H(i\gamma)=\frac{2(\cosh(h/2)-\cos(h\gamma))}
                              {h(1/4+\gamma^2)}\ge0 .                   \tag{3644}
$$
第一式也可由 (3643) 倒转求和次序得到。

取 $k=235$。[整数列](code/triangle47.dat) 从第 0 项起除以 $10^{12}$ 定义 $t_0,\ldots,t_k$，$t_{k+1}=0$。取
$$
 T(y)=t_0+2\sum_{j=1}^k t_j\cos(jy),\qquad
 F(x)=\sum_{j=-k}^k t_{|j|}H(x-jh).
$$
本篇 $F$ 只指这个偶函数。以下有限不等式是证明的核心
$$
                   T(y)\ge |S(y)|\qquad(y\in\mathbb R).                \tag{3645}
$$
于是 $\widetilde F(i\gamma)=\widetilde H(i\gamma)T(h\gamma)$ 同时控制 (3644) 中两个模，且非负。$F$ 本身允许变号，后面须保留素理想的项。

### 2.1 有理圆周证书

只需 $0\le y\le\pi$。取 $N=16384$，对 $j=0,\ldots,N$ 取
$$
     (\cos y,\sin y)=
        \frac{(\pm(N^2-j^2),\,2Nj)}{N^2+j^2}.
$$
这些点的相邻角差至多 $2/N$，由 $2\arctan x$ 的导数上界得出。两半圆弧共核 32,770 次，其中正上方重合。程序以 $R=10^{19}$ 为单位，每次乘上述**准确**有理复数后两坐标分别向下取整。每次乘法本身等距，所以第 $j$ 次乘积的复误差至多 $2j/R$。$r^\nu$ 的近似值为 $a_\nu/R$，由
$$
       2^\nu a_\nu^{94}\le R^{94}<2^\nu(a_\nu+1)^{94}
$$
确定。由于 $\sum |t_j|<26$，两近似式的误差之和至多 $(2k\cdot52+(n+1)(2n+1))/R<10^{-10}$。在各点核实计算值满足 $T_{\rm comp}\ge1/2500$ 和 $(T_{\rm comp}-1/2500)^2\ge|S_{\rm comp}|^2$。

任一网格段上实函数或复函数不同于端点线性插值的量至多为二阶导模上界乘段长平方再除以 8（对二阶导积分两次，余项核同号）。这里
$$
  \sup|T''|+\sup|S''|\le2\sum j^2|t_j|+\sum_{\nu=1}^n\nu^2
        \le76059,\qquad 76059/(2N^2)+2\cdot10^{-10}<1/2500.
$$
对 $S$ 的线性插值用复三角不等式即得 (3645)，没有在 $|S|$ 的极小处求二阶导。

## 3. 对整个正三角多项式用一次原点公式

令 $E$ 为 [SPLIT](SPLIT.md) 的 $L$ 或 [PARITYEDGE §2](PARITYEDGE.md) 的 $F_1$。两者均全虚，$d_E=2d'\ge2$，$\Delta=|\Delta_E|^{1/d_E}\le2b$。如 §1 所列，在 $L$ 上用第二族 $(m,u,v)$ 的 Dedekind zeta 的 GRH，在 $F_1$ 上用第一族 $([60,m],u,v)$ 通过 (1220) 得到的临界线性质，故每个非平凡零点为 $1/2+i\gamma$。令 $c_E(m')$ 为 $-\zeta'_E/\zeta_E$ 的 Dirichlet 系数。由 [SPLIT (6)](SPLIT.md)
$$
\begin{aligned}
 \frac1{d_E}\sum_\gamma\widetilde F(i\gamma)
   ={}& F(0)(\ln\Delta-\ln(2\pi)+\psi(1/2))
         +\frac2{d_E}\widetilde F(1/2)\\
      &+\int_0^\infty\frac{F(0)-F(x)}{2\sinh(x/2)}\,dx
        -\frac2{d_E}\sum_{m'\ge2}\frac{c_E(m')}{\sqrt{m'}}F(\ln m').
\end{aligned}                                                            \tag{3646}
$$
$\psi=\Gamma'/\Gamma$，零点按重数。说明归一化如下。在 $\Re s=2$ 积分 $-\zeta'_E/\zeta_E(s)$ 乘 $\widetilde F(s-1/2)$，再乘 $2/d_E$。左边由 Fourier 反演为 (3646) 末项的相反数。右边常数项为 $F(0)(\ln\Delta-\ln(2\pi))$。核 $1/(s-\rho)$ 积成 $\int_0^\infty F(x)e^{(\rho-1/2)x}\,dx$。零点项先有负号，共轭配对后每个零点各贡献全轴变换的一半，中心零点亦然，乘 2 后移项即所示左边。$s=0,1$ 两个极点合为 $\widetilde F(1/2)$。全虚域的 Gamma 核为 $\psi(s)$，用
$$
 \psi(s)=-\gamma_E+\sum_{j\ge0}\{1/(j+1)-1/(j+s)\}
$$
积分后先提取 $F(0)\psi(1/2)$，其余为
$\sum_{j\ge0}\int_0^\infty (F(0)-F(x))e^{-(j+1/2)x}\,dx$。$\gamma_E$ 在这里为 Euler 常数。常数与 Gamma 级数来自基线 P205 §1.3，逐项换序同 [AUTOHAT (1384)](AUTOHAT.md)。具体地，$F$ 有紧支撑、连续且分段光滑，一阶导数分段有界变差，故竖线变换二次衰减。Gamma 括号绝对和至多按 $1+\ln(2+|s|)$ 增长，按 $j\le2|s|$ 与其余分开即得。零点按 (6) 配对后的换序适用 SPLIT §3.2 的同一积分界，最后的半轴积分在原点分子至多线性，故各项均有定义，求和不必假设单零点。

### 3.1 有限常数

记 $B=2.243,\ A=1.00004$。由 $1\le\sinh z/z\le\cosh z\le A$（$0\le z\le h/2$，在 0 连续延拓），
$$
   2.2428<t_0\le F(0)\le At_0<B,\qquad
   F(x)\ge\min(t_j,t_{j+1})-.0001\quad(jh\le x\le(j+1)h).
$$
第二式用两个相邻权与线性插值权的差，$\max |t_j|(A-1)<.0001$。在 $0<x<h$ 还有 $-F'(x)\le(At_0-t_1)/h<.73/h$，故 (3646) 积分的首格至多 $.73$。因 $2\sinh(x/2)\ge x$，在第 1 至 $k$ 格的积分至多
$$
 \sum_{j=1}^k\{B-\min(t_j,t_{j+1})+.0001\}\ln(1+1/j)<9.33.
$$
再往后 $F(x)=0$，取 $y=e^{-(k+1)h/2}$，积分至多 $2By/(1-y^2)<.87$。由 [AUTOHAT §3](AUTOHAT.md) 的 $\gamma_E>.577$ 和 $\pi>3.14$，有 $\ln(2\pi)-\psi(1/2)=\ln(2\pi)+\gamma_E+2\ln2>3.79$。中间恒等式由上列 Gamma 级数取前 $n$ 项，比较 $2(H_{2n}-H_n)$ 后取极限得到，这里 $H_n$ 为调和数。

极点项至多
$$
     \sum_{j=0}^k(2-\mathbf1_{j=0})|t_j| A h\exp((j+1)h/2)<.86
$$
（每个平移的面积至多 $Ah$）。素理想一项用 $0\le c_E(m')/d_E\le\ln m'$，此式由素理想分解中 $\sum e_i f_i=d_E$ 直接给出。因为 $32^n\le 2^{k+1}<33^n$，只需 $2\le m'\le32$。$\ln m'/\sqrt{m'}\le2/e<3/4$，置 $j=\lfloor\lg((m')^n)\rfloor$，于是该项至多
$$
              \frac32\sum_{m'=2}^{32}
                [.0001-\min(t_j,t_{j+1})]_+ <.67.
$$
综合得
$$
 \boxed{\quad\frac1{d_E}\sum_\gamma\widetilde F(i\gamma)
 \le B\ln(2b)+.73+9.33+.87-3.79\cdot2.2428+.86+.67
    < B\ln(12b).\quad}                                                  \tag{3647}
$$
特别没有将可变号的 $F(\ln m')$ 全数省略。

## 4. 代回一次和与容斥

由 [SPLIT (7)](SPLIT.md)、[PARITYEDGE §2](PARITYEDGE.md) 中两域的零点按重数包含，较小域取同一 §1 所列假设，相应零点误差为 $\sqrt X/d_E$ 乘各个变换的带符号和（每个模外另有相位 $X^{i\gamma}$）。按 (3644)–(3647) 控制绝对值。两种权都非负，反演换序同 LOGSPLIT §2，$w(1/X)=0$ 仍成立。$J$ 用 $W(0)=2V<1,\ W(-1)=U<1$，包括 $K=\mathbb Q$ 的积分式。得到 (3641)。代入
$$
   .99\,U<.506,\quad .99\,V<.35056,\quad
   .99\,B<2.221,\quad .99\sqrt2\,B<3.141
$$
即得缩放后的旧 (1144)、(1145)、(1219)，其中 (1145) 仍取 $60$，直接按原来的 $d\le\sqrt X/(60\ln X)$ 证明。

在 [EXACTSIEVE §2–3](EXACTSIEVE.md) 的 (1567) 改用 $a=2^{1/47}$。注意该文另用的 $a$ 表示容斥约数，下式把该约数记为 $s$。对普通项用两族 $(m_s,Cs,Cs)$，符号项用第一族 $([60,m_s],Cs,Cs)$，$m_s,D_s,\lambda_s,R_g$ 按该文。这里也包括 $3\mid m_s$ 时按 (1565) 需添加二次根的项。此时直接在 $F'_s$ 上用 (3646)，$d'=D_s/\lambda_s,\ b=15D_s\sqrt{20}$；(1565) 下的次数、全虚性、根判别式上界和零点包含正好是 (3647) 的全部数域要求。好素数的 $T(N)$ 非负仍由 (1566)，$w(x)/x$ 支撑比 $2a^2<4$，坏素数最多两幂，权至多 $a<1.015$。故整个乘 $.99$ 后坏素数系数至多 $2\cdot1.015\cdot.99<2.016$。新的主项合计为
$$
           .99\,\frac{XV}{D_1}\mathcal M,\qquad
       \mathcal M=\sum_{s\mid R_g}\frac{\mu(s)\lambda_s}{D_s/D_1}\ge0.
$$
故可照 (1568) 取原主项上界。对每个 $J$ 项和每个零点项分别用绝对值，仍在原误差以内。没有分别对带负号的主项作上界。旧 (1563)–(1564) 的左边换为 $.99$ 倍时，由此已核实其分裂输入。

## 5. 重放

~~~sh
python3 -I -B -S code/triangle47.py | cmp - code/receipts/triangle47.txt
~~~

证书是给定的整数列，无需浮点求解器。最初用离散角网格作线性规划找候选系数，再把常数项增加 $.0005$。证明只用有理列、全圆弧检验和上述有限上界。程序对实函数用 [moments.py](code/moments.py) 的有理级数区间。对数用 $\ln x=2\sum_{i\ge0}t^{2i+1}/(2i+1),\ t=(x-1)/(x+1)$，尾部放大成等比和，先以 2 的幂缩到 $[1,2]$。指数用 Taylor 和，下一项及以后也放到等比和，负自变量取倒数。三角多项式检验不使用浮点运算。
