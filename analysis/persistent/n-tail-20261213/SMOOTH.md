# T 对真实大阶的必要条件

仅用每轮正价的一个下界，就能从 T 推出关于两个阶的强断言。本篇证明用来检验该断言的素数确实大量存在，而且全在 [DIRECT.md (C1)](DIRECT.md) 的截点之外。证明不引用未核实的光滑移位素数、素数定理或 Bombieri–Vinogradov 的外部版本。步骤为对一个小模数作精确估计，再只对单素数大模数作平均。下文所有对数都是自然对数。

## 1. 小模数和单一例外（P-NTAIL-193 · PROVED）

取整数 $Q\ge10^8$，正整数 $X$ 满足
$$
       Q^8\le V=\log X\le Q^{12},\qquad
       d\ \text{奇正整数},\quad d\le e^{Q/100},\quad B=4d .
$$
以下均可同时对全部这些 $X,d$ 使用。存在一个只依赖 $Q$ 的奇无平方因子整数 $f>1$，当 $f\nmid d$ 时，对任意单位类 $a\bmod B$，
$$
 \left|\sum_{\substack{X<p\le2X\\p\equiv a\bmod B}}\log p
               -\frac{X}{\varphi(B)}\right|
                   \le e^{-Q/10}\frac X{\varphi(B)} .              \tag{P1}
$$
所有 $p$ 是素数。如果没有例外，可随便取 $f=3$。尤其 $d=1$ **总是**可用。后文的 $a$ 取 $a=1\bmod d,\ a=3\bmod4$。

### 1.1 把小圆盘移到不同的虚部

允许模数 $M$ 为一个 $B$ 或两个 $B$ 的最小公倍数，$\log M\le Q/30$。令 $\chi$ 为模 $M$ 的 Dirichlet 字符，主字符取 $b=1$，其它取 $b=0$。令 $h=Q^{-3},\ T=e^Q$。取 $r=h$ 或 $1000h$，$|t|\le2T$，$s_0=1+r+it$。按 [HIGH.md §2.1](HIGH.md) 的圆盘证明，有以下精确式。$R=1/100$，$\rho$ 遍历 $|s-s_0|\le R/2$ 中 $F(s)=(s-1)^b L(s,\chi)$ 的零点（计重），数目至多 $102 Q$，$\Re\rho\le1$，且在 $|s-s_0|\le R/4$，
$$
       -\frac{L'}{L}(s,\chi)=\frac b{s-1}
              -\sum_\rho\frac1{s-\rho}+E(s),\qquad
                     |E(s)|\le10^5 Q .                            \tag{P2}
$$

这里只用有理数域，不需 [NORM.md](NORM.md) 的大常数。具体地，在 $\Re s>1$ 用绝对收敛 Euler 乘积；其对数导数负值的级数系数是 $\chi(n)\Lambda(n)$，其中 $\Lambda(p^k)=\log p$，其余为 0。若字符非主，部分和绝对值至多 $M$，故用 $s\int_1^\infty(\sum_{n\le y}\chi(n))y^{-s-1}dy$ 延拓且有界于 $|s|M/\Re s$。主字符由
$$
       \zeta(s)=s/(s-1)-s\int_1^\infty\{y\} y^{-s-1}dy
$$
乘 $\prod_{p\mid M}(1-p^{-s})$ 给出。积分在 $\Re s>0$ 的紧集上连同各阶导数一致收敛。于是整盘 $|s-s_0|\le R$ 上 $|F|\le e^{50Q}$，因有限积绝对值至多 $M$。中心 $|F(s_0)|\ge r/\zeta(1+r)\ge r^2/2>e^{-Q}$，由 Euler 乘积和积分界。故 HIGH §2.1 的数值假设完全相同。为核实系数，除去每个盘内零点的因子 $R(z-u)/(R^2-\bar u z)$，$z=s-s_0,\ u=\rho-s_0$，边界模 1，中心至多 $1/2$。最大模给至多 $51Q/\log2$ 个。余下函数除以中心值后在半径 $R/2$ 的开盘有中心为零的全纯对数，其实部至多 $51Q$。用非负差的 Fourier 系数，其第 $j\ge1$ 个 Taylor 系数模至多 $102Q(2/R)^j$。半径 $R/4$ 的导数至多 $816Q/R$，加上至多 $102Q/R$ 的因子修正得 (P2)。

### 1.2 实例外及高处

写 $D_\chi(t)=\Re(-L'/L)(1+r+it,\chi)$。每个零点项非正。先取 $r=1000h,\ t=0$。在 $|s-1|\le100h$ 若有零点，(P2) 至少减去 $100/(121r)$。主字符在这个圆盘没有零点，因 $(s-1)\zeta(s)$ 与 1 的差至多 $|s-1|(1+|s|/\Re s)$，有限 Euler 因子也非零。对 $\chi^2$ 非主，逐素数幂用 $3+4\cos u+\cos(2u)\ge0$，得
$$
       3D_1(0)+4D_\chi(0)+D_{\chi^2}(0)\ge0 .
$$
所以这种零点不可能有，因 $400/121>3+8\cdot10^5 Qr$。对非主实字符，$D_1(0)+D_\chi(0)\ge0$，故至多有一个，且只能是单实零点。若两个不同的实字符在公倍数上各有一个，取 $(1+\chi)(1+\chi')$ 在 Euler 项上的非负性，四项之和给矛盾，因 $200/121>1+4\cdot10^5 Qr$。改变模数只删去有限 Euler 因子，在这里不影响零点。

实字符在奇素数幂上通过模该素数分解，因为提升核阶为奇数；每个奇素域乘法群有唯一的非主实字符。可由乘法群的有限子群循环性证明：各元素阶的 lcm 可由分别取各素数部的元素相乘实现，而域中多项式的根数限制使该阶等于群阶。故实字符的非平凡奇分量的素数集确定一个奇无平方因子数 $f$。若 $f=1$，非主实字符来自模 4，在正实轴以交错级数 $1-3^{-s}+5^{-s}-\cdots>0$ 排除。这样所有 $B$ 同时至多有一个需要排除的 $f>1$。

再取 $r=h$。若某个零点 $\rho$ 满足 $1-h/10\le\Re\rho\le1,\ 10h\le |t|=|\Im\rho|\le T+1$，用相同的逐项恒等式
$$
       0\le3D_1(0)+4D_\chi(t)+D_{\chi^2}(2t).
$$
(P2) 允许把中心虚部范围放到 $2T+2$（上面 $e^{50Q}$ 的检验仍成立）。$\rho$ 至少使第二项减去 $40/(11h)$，而三个极点项之和至多 $(3+4/101+1/401)/h$。余项绝对值至多 $8\cdot10^5 Q$，矛盾。更低的 $|t|$ 落入前面的小圆盘。于是，当 $f\nmid d$ 时，对 $B$ 的所有字符，
$$
 \left|-\frac{L'}{L}(s,\chi)-\frac b{s-1}\right|\le3000Q/h,\quad
   1-h/20\le\Re s\le1+1/V,\quad |\Im s|\le T .                  \tag{P3}
$$
在极点按消去理解。因为以同一虚部作 (P2)，各零点的水平距离至少 $h/20$，而 $102\cdot20+10^5 h<3000$。

### 1.3 去平滑

对 $X\le y\le3X,\ c=1+1/V$，逐项积分有
$$
 \sum_{n\le y}\chi(n)\Lambda(n)(1-n/y)
  =\frac1{2\pi i}\int_{c-i\infty}^{c+i\infty}
       -\frac{L'}{L}(s,\chi)\frac{y^s}{s(s+1)}\,ds .
$$
单项核见 [SYMBOLS.md §3.1](SYMBOLS.md) 的矩形积分。$(y/n)^s$ 在 $y>n$ 时向左闭合得 $0,-1$ 两留数，$y\le n$ 时向右得 0，水平及远端用分母二次衰减。右线级数绝对值之和至多 $10V^2$，按 $\log n/n^c$ 积分即可。

截至高度 $T$ 后移到 $\Re s=1-h/20$。唯一可能留数为 $b y/2$。两尾、两水平段、新竖段合计的误差分别至多
$$
         1000 y V^2/T,\qquad 10^6 y Q^4/T^2,\qquad
                    10^6 y Q^4 e^{-Vh/20}.
$$
因 $y^c\le4y$，移线时 (P3) 加上至多 $20/h$，且 $|s(s+1)|^{-1}\le2/(1+|\Im s|^2)$。三者之和至多 $y e^{-3Q/4}$，由 $Vh\ge Q^5,\ \log V\le12\log Q,\ 12000\log Q<Q/100$。最后一条在 $10^8$ 成立且其后看导数。

乘回 $y$，在 $y=X,2X$ 两处分别用步长 $\Delta=Xe^{-Q/4}$ 的前向差商。新添区间的项绝对值总计至多 $(\Delta+1)\log(3X)$，主项差商为 $b(y+\Delta/2)$，两端误差合计至多 $18 X e^{-Q/2}$。故各个 $\sum_{n\le y}\chi(n)\Lambda(n)$ 与 $by$ 之差小于 $X e^{-Q/6}$。丢掉高次素数幂至多再花 $20\sqrt X V^2$。按所有模 $B$ 字符取正交平均即得 (P1)，因为 $\varphi(B)\le4e^{Q/100}$。正交性也可由 [HIGH.md §2.3](HIGH.md) 的 CRT 循环分量上几何和直接得出，奇素数幂的提升核由二项式展开知 $1+\ell$ 生成。整个论证没有使用 GRH 或未给起点的素数定理。

**检验。** `python3 -I -B -S code/smooth_bounds.py` 核对 $Q=10^8,10^9,10^{11}$ 及 $V=Q^8,Q^{10},Q^{12}$ 的零点排除、移线常数。在 3 个实际小区间和 9 个 $d$ 上核 CRT 筛，与单素数模数的主字符扣除共 1281 组。实际大参数的保证来自上述不等式。

## 2. 一个大素数因子的平均（P-NTAIL-194 · PROVED）

仍用 §1 参数，令 $\xi=10^{-6},\ \alpha=1/2-\xi$。本节甚至不需 $f\nmid d$。对奇素数 $\ell$ 令
$$
 A_\ell=\sum_{\substack{X<p\le 2X\\p\equiv a\bmod B}}
            \log p\left({\bf1}_{p\equiv1\bmod\ell}-\frac1{\ell-1}\right).
$$
则
$$
                 \sum_{X^\xi<\ell\le X^\alpha}|A_\ell|
                           \le X^{1-\xi/10}.                       \tag{P4}
$$
由于全部此类 $\ell$ 均大于 $B$，其中没有与小模数相交的问题。

**证明。** 按 $R<\ell\le2R$ 分段（末段可截短），$X^\xi\le R\le X^\alpha$。用模 $B$ 的字符 $\chi$ 乘单位类的共轭字符值作平均。对每个 $\ell$ 去掉主字符，模 $\ell$ 其余字符 $\psi$ 都本原。由 $\ell< X$，只需对每个固定 $\chi$ 估计
$$
      \sum_\ell\frac1{\ell-1}\sum_{\psi\ne1}
               \left|\sum_{X<p\le2X}\chi(p)\psi(p)\log p\right|.
$$
一次换成全部 von Mangoldt 项多付至多 $40 R\sqrt X V^2$。对系数用 [WINDOWS.md §1.2 (A5)](WINDOWS.md) 的有理数版，$U=X^{\xi/2}$，
$$
 \Lambda=\Lambda_{\le U}+\mu_{\le U}*\log-
           \mu_{\le U}*\Lambda_{\le U}*{\bf1}
                        +(\mu_{>U}*{\bf1})*\Lambda_{>U}.           \tag{P5}
$$
$\mu$ 为 Möbius 函数，$*$ 是 Dirichlet 卷积。代入 $\log=\Lambda*{\bf1}$ 与 $\mu*{\bf1}={\bf1}_{\{1\}}$ 即得。首项不出现。第二项的短变量至多 $U$，第三项的短变量是两个各至多 $U$ 的乘积。固定短变量后，内层的 $\chi\psi$ 周期和为零，区间和绝对值至多 $B\ell$；单项带对数时分部求和至多多付 $4V$。因此两项的总价至多
$$
                    100 B R^2 U^2 V^2 .                           \tag{P6}
$$
这里外层每对短变量的系数绝对值至多 $2V$，归一化后的字符总数至多 $2R$。

最后一项的两个变量都大于 $U$。分成至多 $16V^2$ 个二进矩形 $(H/2,H]\times(K/2,K]$，$H,K>U$ 为 2 的幂，$HK\le8X$，系数在不允许的位置填零。第一端 $a_m$ 的绝对值至多 $\tau(m)$，第二端 $b_n$ 的绝对值至多 $2V$，包括各自的 $\chi$ 因子。于是
$$
 \sum|a_m|^2\le H(1+\log H)^3,\qquad \sum|b_n|^2\le4K V^2 .
$$
前者用 $\tau^2\le d_4$，逐素数幂比较 $(k+1)^2\le\binom{k+3}3$，再对前三个因子求调和和。

按 $1\le m\le H$ 作有限 Fourier 展开，把条件 $X<mn\le2X$ 视作随 $n$ 变化的一个区间。零频的系数至多 1，频率 $j\ne0$ 至多 $1/(2\min(j,H-j))$，由几何和。这些系数上界的和至多 $5V$。每一频率的 $m$ 端乘单位模相位，$n$ 端带该系数。使用 Cauchy 及 [WINDOWS.md §1.2 (A4)](WINDOWS.md) 的初等均方，
$$
 \sum_{\ell\le2R}\sum_{\psi\ne1}
        \left|\sum_{n\le N} c_n\psi(n)\right|^2
              \le (N+100 R^2 V)\sum |c_n|^2 .
$$
此处外和仅对素数。该式由本原 Gauss 和、分母不超过 $2R$ 的既约分数间距和 Gram 矩阵逐行界得出，不使用素数分布。一个矩形合计至多
$$
 \frac{10^3 V^4}{R}
 \sqrt{HK(H+100R^2V)(K+100R^2 V)}
 \le 10^7 V^5\left(X/R+X/\sqrt U+\sqrt X R\right).
$$
末步逐项开平方，两个混合项用 $H,K\le 8X/U$。

最后 $B\le X^{\xi/1000}$，故 (P6) 中的 $B R^2 U^2\le X^{1-0.999\xi}$。长项的三个幂至多 $X^{1-\xi/4}$，高素数幂亦然（不含绝对常数和 $V$ 的幂）。乘矩形数和至多 $2V$ 个 $\ell$ 区间，得到至多 $10^{12}V^{10}X^{1-\xi/4}\le X^{1-\xi/10}$。后一个比较由 $V\ge Q^8,\ Q\ge10^8$ 在端点取对数及单调性即得。

**检验。** `python3 -I -B -S code/smooth_bounds.py` 在 $n\le1000$、6 种短变量门槛上逐个 $\log p$ 的形式系数检查 12756 项 (P5)。字符反演和有限 Fourier 区间的独立检查见 §1.3 与 WINDOWS §1.4。

## 3. 两组相反的真实面板（P-NTAIL-195 · PROVED）

取 (P1) 的非例外 $d$，$a$ 为 $1\bmod d,\ 3\bmod4$。置
$$
       \beta=453/1000,\quad t=61/100,\quad
       \mathcal P=\{X<p\le2X:p\ {\rm prime},\ p\equiv a\bmod B\}.
$$
对 $p\in\mathcal P$，$h,g,D,H,q$ 一律为真实阶、lcm、最大阶及 top。定义 $\mathcal S$ 为其中 $p-1$ 的**所有素数幂因子**至多 $X^\beta$ 的素数。定义 $\mathcal F$ 为其中存在素数 $\ell>X^{1/2+\xi}$ 整除 $h,g$ 两者的素数。则
$$
   \boxed{\quad
     |\mathcal S|\ge\frac{0.001 X}{\varphi(B)V},\qquad
     |\mathcal F|\ge\frac{0.48 X}{\varphi(B)V} .\quad}              \tag{P7}
$$
在 $\mathcal F$ 中必有 $q=\ell$，故 $p<q^2$。在 $\mathcal S$ 中所有 $q^\nu\Vert D$ 的幂长都小。整个 $\mathcal S$ 都有 $p>C(q,\nu)$，这里的 $C$ 是 [DIRECT.md (C1)](DIRECT.md) 在真实 top 上的值。事实上，$(9/2)q^2\le5X^{2\beta}$，而 (C1) 中 $Z\le 4 X^{2\beta} V$，因 $4^i\le q^\nu$。二者皆小于 $X$。又 $9^h>p$，故 $D\ge h>300001$。同样 $\mathcal S$ 在 (D8) 的新截点之外。对任意 $M$ 足够大，(Y7)、(C6)、(D8) 的真实剩余集合都确实遇到这一整族。

### 3.1 所需的上筛常数

取偶数 $b$、单位类 $c\bmod b$，$2\le z<X$。由 [WINDOWS.md §2.1](WINDOWS.md) 的单式平方权，
$$
     \#\{p\in(X,2X]:p\equiv c\bmod b\}
                       \le \frac X{\varphi(b)\log z}+z^2.          \tag{P8}
$$
基本计数为 $X/(b[d,e])$ 加至多 1 的误差；取 $d,e\le z$ 与 $b$ 互素的无平方因子数。每个权的绝对值至多 1，取平方后不超过 $z^2$ 的总误差。归一化和 $\sum_{d\le z,(b,d)=1}\mu^2(d)/\varphi(d)$ 至少为 $(\varphi(b)/b)\log z$，按根基分组见 [DIRECT.md (C4)](DIRECT.md)。所有被计素数都超过筛限。这个区间版本没有因从 0 数到 $2X$ 而损失因子 2。

若 $\ell$ 为素数且 $u=\log\ell/V\in(\alpha,t]$，取 $b=B\ell$ 及 $z=X^{(1-u)/2-\xi}$，结合 CRT 得
$$
     \sum_{\substack{p\in\mathcal P\\\ell\mid p-1}}\log p
                  \le\frac{2.001 X}{\varphi(B)(\ell-1)(1-u)} .   \tag{P9}
$$
因为主项系数至多
$2(1+1/V)/(1-2\xi/0.39)<2.0001$，误差相对 $X/(\varphi(B)\ell)$ 至多 $2V B X^{-2\xi}<10^{-8}$。另对任意奇素数幂 $b'=\ell^k\le X^{1/2+\xi}$，$p\in\mathcal P$ 有 $m=(p-1)/(2d)$ 为奇数，$b'\mid m$ 给一个模 $Bb'$ 的单位类（也允许 $\ell\mid d$）。用 $z=X^{1/8}$ 可得
$$
     \sum_{\substack{p\in\mathcal P\\b'\mid m}}\log p
                         \le\frac{100 X}{\varphi(B)\varphi(b')},    \tag{P10}
$$
这里 $\varphi(Bb')\ge\varphi(B)\varphi(b')$。所有小误差的数值比较均可用
$B\le X^{\xi/1000},\ V^{1000}\le X^{\xi/1000}$，后者由端点 $V\ge10^{64}$ 及 $\log V/V$ 递减。

### 3.2 取线性组合计光滑的 $p-1$

令 $W=\sum_{p\in\mathcal P}\log p$。用 $\mathbb E$ 表示在 $\mathcal P$ 上权 $\log p/W$ 的平均。对每个 $p$，以下各个 $\ell$ 只枚举 $p-1$ 的**不同**素因子，$u=\log\ell/V$。有逐点不等式
$$
 {\bf1}_{P^+(p-1)>X^\beta}
 \le \sum_{\beta<u\le\alpha}1+
      \frac1t\left(\frac{\log(p-1)}{V}
                   -\sum_{\xi<u\le\alpha}u\right)
                         +\sum_{\alpha<u\le t}(1-u/t).             \tag{P11}
$$
括号非负。首段若未计到，而存在 $u>\alpha$，则括号含整个 $u$。若 $u<t$ 则末段正好补足 1。故即使有两个较大素因子或重复幂也成立。

由 [GROWTH.md §2](GROWTH.md) 的初等阶乘估计，对
$L(v)=\sum_{3\le \ell\le e^v}\log\ell/\ell$，有 $|L(v)-v|\le6$。对 $\xi\le b_0<b_1\le t$，权 $k$ 为常数 1、$u$ 或 $(1-u/t)/(1-u)$ 时，
$$
 \left|\sum_{X^{b_0}<\ell\le X^{b_1}}\frac{k(u)}{\ell-1}
               -\int_{b_0}^{b_1}k(u)\frac{du}u\right|
                \le \frac{30}{\xi V}+4X^{-\xi}.                  \tag{P12}
$$
把 $1/(\ell-1)$ 换成 $1/\ell$ 的差按全部整数计，剩下对 $k(v/V)/v$ 分部求和。这三个函数均非负不增，上端点和下端点的值加总变差至多 $2/(\xi V)$。由 (P1)、(P4) 对 $b_1\le\alpha$，(P12) 也适用于上述素因子和的 $\mathbb E$，误差另加 $X^{1-\xi/10}/W<10^{-9}$。

因此 (P11) 右边的平均至多
$$
 \log(\alpha/\beta)+\frac{1-\alpha+\xi}{t}
         +2.001\int_\alpha^t\frac{1-u/t}{u(1-u)}\,du+10^{-5}.
$$
这里最后一项和用 (P9)、(P12) 及 $W\ge(1-e^{-Q/10})X/\varphi(B)$，且 $\log(p-1)\le V+1$。积分精确为
$$
       \log(t/\alpha)+(1/t-1)\log((1-t)/(1-\alpha)).
$$
扣掉显式 $10^{-5}$ 前，前面三个量之和小于 $1-0.00156$。见下述有理数检验。该估计的余量取决于 (P8) 的区间常数和 (P11) 的补项；若仅要求有一个大素因子就从总对数扣一个固定的 $\beta V$，不能得出这里的正余量。

排除 $\ell^k>X^\beta$ 且 $k\ge2$ 的素数。对任一 $k\le 2V$，整数 $m\ge2,\ m^k>X^\beta$ 的 $m^{-k}$ 和至多 $2X^{-\beta/2}$，由首项和从 $X^{\beta/k}$ 的积分。对每个 $m^k$ 放宽至 $p\le2X,\ p\equiv1\bmod m^k,\ p>1$ 的全部整数。总损失的 $\log p$ 和至多 $16 V^2 X^{1-\beta/2}<10^{-6}W$。所以 $\mathcal S$ 的对数权大于 $0.0015W$。以每个权至多 $V+1$ 除，得 (P7) 第一式。

### 3.3 大素数确实同时进入两个阶

现按完整重数分解 $\log(p-1)/V\ge1$。先扣 $\log(2d)/V<10^{-8}$，对 $m=(p-1)/(2d)$ 的各个 $\ell^k\mid m$ 各计 $\log\ell/V$。

* $k=1,\ \xi<u\le\alpha$ 的平均按 (P4)、(P12) 至多 $1/2+10^{-7}$，因这些 $\ell$ 都不整除 $2d$。
* $k=1,\ u\le\xi$ 或 $\alpha<u\le1/2+\xi$ 用 (P10)。由 $L(v)$ 上界及相减，$\sum \log\ell/(\ell-1)$ 在这两段合计小于 $3\xi V+30$。替换分母的损失用 $\sum_{n\ge3}2(\log n)/n^2<4$。平均合计小于 $0.001$。
* $k\ge2$ 且 $\ell^k\le X^{1/2+\xi}$ 也用 (P10)，因 $\sum_{\ell\ge3,k\ge2}\log\ell/\varphi(\ell^k)=\sum_{\ell\ge3}\log\ell/(\ell-1)^2<5$，平均小于 $10^{-6}$。余下 $k\ge2$ 的大幂只需用上一小节被排除的素数总量，再乘 $\log(p-1)/V\le2$。

故 $\ell>X^{1/2+\xi}$ 者给出对数份额的平均大于 $0.498$。一颗 $p$ 至多有一个这样的 $\ell$。若它不在两个阶中同时出现，则某个阶至多 $X^{1/2-\xi}$，因两阶均整除 $(p-1)/2<X$。相应素数整除
$\prod_{j\le X^{1/2-\xi}}(9^j-1)(25^j-1)$，总对数至多 $6 X^{1-2\xi}<10^{-6} W$。每颗 $p$ 的份额至多 $1+1/V$，再将对数权改为计数得 (P7) 第二式。特别这里的阶指原底数的真实阶，没有把 $p-1$ 的全部大素因子都当作已经进入两个阶。

**自检。** `python3 -I -B -S code/smooth_bounds.py` 对 $X=10^4,10^5,10^6$ 的 39909 个惰性素数直接查 (P11)。计算上面的三个常数时用 $\log r=2\sum_{j\ge0}z^{2j+1}/(2j+1),\ z=(r-1)/(r+1)$，取 42 项再加绝对尾界 $2|z|^{85}/(85(1-z^2))$。积分上界小于 $0.040001$，未扣 $10^{-5}$ 的余量下界约 $0.0015721468$。更大的实际面板见后。

## 4. T 必需的阶分布（P-NTAIL-196 · PROVED，蕴涵）

取 §3 的 $Q,X,d,\mathcal S$，令 $y=X^\beta$。若 T 成立，或仅 [DIRECT.md (C6)](DIRECT.md) 成立，则
$$
 \boxed{\quad
 \#\left\{p\in\mathcal S:H_p>
            \frac{X^{0.7735}}{10^4\varphi(B)\sqrt{\log X}}\right\}
          \ge \frac{0.0009 X}{\varphi(B)\log X} .\quad}            \tag{P13}
$$
这是对两个阶中较大的一个的结论。尤其这些 $H_p>(2X)^{0.7734}\ge p^{0.7734}$，因 $10^{-4} V>\log(2\cdot10^4 B\sqrt V)$。没有要求两个阶都如此大。结论同时对所有非例外 $d$ 有效。

**证明。** 任取互不相交的有限个此类面板 $\mathcal S_i$，参数各自为 $X_i,V_i,y_i$。同轮的 (9) 有序项逐项至少 $1/(H_p H_{p'})$，包括对角项。对于异素数，两个公因子至少 1，条件分母 $H_{p|d}\le H_p$，而所有乘数至少 1。自项用 $L_p\le H_p$。对 $\mathcal S_i$ 只取其自身配对，按轮平方后用 Cauchy，
$$
  \sum_i\frac{V_i}{16 y_i}
             \left(\sum_{p\in\mathcal S_i}\frac1{H_p}\right)^2
                            \le 0.044 .                            \tag{P14}
$$
确实，$\mathcal S_i$ 全部支撑中两个轴的不同素数位数总和至多
$$
 2\sum_{\ell\le y_i}\left\lfloor\frac{\log y_i}{\log\ell}\right\rfloor
 \le 2\left(\sqrt{y_i}\frac{\log y_i}{\log 2}
                +\frac{16 y_i}{5\log y_i}\right)
             \le16 y_i/V_i .
$$
大于 $\sqrt{y_i}$ 的素数用 [EXCESS.md §3](EXCESS.md) 的 $\theta(y_i)\le8y_i/5$；$32/(5\beta)<15$，较小幂项在 $V_i\ge10^{64}$ 小于 $y_i/V_i$。故这个数上界了非空轮数。取 T 应用于并面板即可。用 (C6) 时，取足够大的一个 $M$，由 (P7) 后的核对知所有这些面板都在其剩余范围中；保留它们的真计数，其余正项可略。即便 (C6) 采用高度上界，也逐项支配真计数。

由 (P14) 单个面板的例外个数至多
$$
 \frac{X^{0.7735}}{10^4\varphi(B)\sqrt V}
                     \sqrt{\frac{16\cdot0.044 X^\beta}V}
      <\frac{0.0001 X}{\varphi(B)V}.
$$
结合 (P7) 得 (P13)。同时，若有无限列不交面板，(P14) 给的是平方可和限制。比如记 $b_i$ 为其中 $H_p\le X_i^{0.7735}/\sqrt{V_i}$ 的个数，则 $\sum_i(b_i V_i/X_i)^2\le0.704$。只用逐窗正比例较弱。

**范围。** 证明同样适用于把两个轴的各个 prime-primary 拆为单个位或将若干位一起揭示的任意次序，前提是每个标签在其支撑的最后一轮付费，同轮仍为包含自项的有序计价且每项至少 $1/(H_p H_{p'})$，总预算至多 $0.044$。每个不交面板在总面板中至多占用上述数量的轮，哪怕次序依赖于总面板。该引理不把这种下界强加于真实并集、(D8) 的 $w,v$ 两部分、依目标取小的权重、不同标签的分数拆分或可在不同低位改变次序的算法。这里不依赖当前或先前 targets，不对低位投影的点数作假设，也未排除零目标。

**检验。** `python3 -I -B -S code/order_need.py` 在 6 个二倍区间、46523 个真实有序项上逐项检验下界、轮数及 Cauchy，并检验 (P13) 的有理常数。小区间只查证明所用的不等式，不冒充 (P1) 的适用范围。

## 5. 到四十亿的检验

### 5.1 取全窗再筛（P-NTAIL-197 · FINITE COMPUTATION）

`code/smooth_panel.cpp` 以与 [SHAPES §3.1](SHAPES.md) 相同原理筛 $p=4i+3$ 及分解 $(p-1)/2$，计算真实两阶和 (C1)。列出 $d=1$，$X<p\le2X$；下表 $R$ 表示其中同时满足 $p>C(q,\nu),D>300001$ 的剩余素数集，$\mathcal S$ 按 §3，$U=(2X)^{0.7734}$。

|$X$|全部|$\#\mathcal S$|$\mathcal S$ 内 $H\le X^{0.7734}$|$\mathcal S$ 内 $H>U$|$\#R$|$\#(R\cap\mathcal S)$|$R$ 内 $H>U$|
|---:|---:|---:|---:|---:|---:|---:|---:|
|10000|517|65|1|60|0|0|0|
|1000000|35194|6366|32|6276|0|0|0|
|100000000|2659166|521138|472|520022|0|0|0|
|2000000000|45870088|9185292|2377|9179499|10927673|9185292|10921422|

这一区间不在 (P7) 的起点内，后两种 $H$ 测试中间留有间隔。程序取整数幂后用二分求下整，包含等号和严格不等号按整数比较，无浮点边界。`code/receipts/smooth4.csv` 各窗首行列 $X,2X,\lfloor y\rfloor,\lfloor X^{0.7734}\rfloor,\lfloor U\rfloor$，下八行按 $d=1,3,5,7,9,15,21,105$ 另限 $d\mid p-1$。各行列 $d$、全部、只要求最大素因子 $\le y$、$\mathcal S$、$q^2>2X$ 且 $q\mid(h,g)$、表中最后五列，最后两个整数是分别在 $\mathcal S,R$ 上求和的
$$
      \sum_p \left\lfloor 2^{64}
                       \frac{\lfloor\log_2 p\rfloor^2}{D_p}\right\rfloor .
$$
其中 $q^2>2X$ 是有限诊断，和 (P7) 的 $\mathcal F$ 条件不同。末窗最后两个数除以 $2^{64}$ 后约为 $8.0376434,9.4449108$，**这些数并非 (9) 的费用**。

筛的平方 $\ell^2$ 用 uint32，$\ell\le63245$；$h,g,D<2\cdot10^9$，幂模相乘小于 $(4\cdot10^9)^2<2^{64}$，阶 lcm 先除公因子。$q^\nu\le D,\nu\le19$；(C1) 用 $a/b=\rho_\nu$ 分子至多 3，分母至多 $2000\cdot16\cdot4\cdot5$，$4^i\le L$ 给 $i\le15$。程序在 `z*b<=L*a` 内计算 $4L(q-1)693 i(La-zb)$，上界 $4(2\cdot10^9)^3\cdot693\cdot15\cdot3<2^{128}$，另一端 $2q\cdot1000bp$ 同样安全，故与整数下整后的截点比较一致。最后两列和各小于 $2^{64}\cdot31^2\cdot 4\cdot10^9$。独立检查取 6 个小窗全部 68、517、867、957、931、901 个惰性素数对照 fibrekit 及 Python 分数截点，完整核对各列及 $R$ 文件，末三窗 $R$ 大小分别 220、234、200。

从本目录重放。末窗 106.633 s，峰值 178612 KiB。二进制的 SHA-256 见 LOG，字节顺序同 SHAPES §3.1。

```sh
mkdir -p .work
export TMPDIR="$PWD/.work"
g++ -std=c++17 -O3 -Wall -Wextra code/smooth_panel.cpp -o .work/smooth_panel
python3 -I -B -S code/smooth_panel.py test .work/smooth_panel
timeout 1200 python3 -I -B -S code/smooth_panel.py run .work/smooth_panel .work/res4.bin >.work/smooth4.csv
cmp .work/smooth4.csv code/receipts/smooth4.csv
sha256sum .work/res4.bin
```

### 5.2 仅在截点外计价（P-NTAIL-198 · FINITE COMPUTATION）

本节固定末窗 $R$。按 [SHAPES.md §3](SHAPES.md) 算得 3227 轮、10927673 个标签、62529881841 个同轮有序项（含自项）。计费时用了 43385 个大组、991574330 个反演约数格、265722729 个直接半阵项。总额及按 top 分段的区间如下。$\mathcal D$ 是 [COMPRESS.md (K9)](COMPRESS.md)。端点统一乘 $10^{-18}$，总计行先合并有理数再外取整。

|top|有序项数|$B$ 下|$B$ 上|$\mathcal D$ 下|$\mathcal D$ 上|
|---|---:|---:|---:|---:|---:|
|3|0|0|0|0|0|
|5–31|1312959|1044698808164|1044698808625|1572243181884|1572243182753|
|37–97|162447122|10836200604731|10836200611573|20224599972541|20224599985771|
|101–997|17484871456|61237494785062|61237494837778|108005224472168|108005224570902|
|1009–9973|37645620974|17148870464398|17148870482848|21341214584179|21341214616764|
|大于 9973|7235629330|1143626339497|1143626340873|1244686132361|1244686134668|
|总计|62529881841|91410891001854|91410891081696|152387968343134|152387968490856|

这是 (9) 对 $R$ 自身的计价。将其作为 (C6) 的一段时还要计交叉项。不能把上表当作这个区间全部惰性素数的费用。

**范围扩充。** `code/rays.cpp` 的 `RESIDUAL4` 扩大了最小素因子表、约数数组、哈希表和搜索范围，不改计价公式或取整网格。$D,H\le2\cdot10^9$，剥去 top 后 $r=1$ 或 $r\le4\cdot10^8$，仍至多 8 个不同奇素因子。$u_l v_l\le(4\cdot10^8)^2$，$2^{64}u_lv_l$ 在 $2^{122}$ 以内，超过 $2^{120}$ 的整数 $n$ 先取 $2\lfloor\sqrt{\lfloor n/4\rfloor}\rfloor$，再比较是否补一，末尾断言两边。矫正幅度至多 1，因对整数 $k$ 有 $(2k)^2\le n\iff k^2\le\lfloor n/4\rfloor$。$J$ 枚举的候选上限扩大到 $(2\cdot10^9)^4<2^{128}$，(9) 的整数分子至多 $2^{60}(2\cdot10^9)^2$。其余比较和溢出检查同 SHAPES §3.1。

**检验。** `code/res_check.py` 重取上节末三窗 654 个真实 $R$ 项，加一项 $h=g=5\cdot 3^{18},p=2h+1$ 的形式记录，特意触发 120 位以上的开方。仅在检验中添加，不进任何实际收据。三个门槛 1、16、100000 的 572 个轮、845 个有序项均包含独立有理数区间。另对未开新选项的程序重放 SHAPES §3.2 的 5 窗。主计算用时 283.847 s，峰值 501108 KiB。

```sh
export TMPDIR="$PWD/.work"
g++ -std=c++17 -O3 -Wall -Wextra -DRESIDUAL4 code/rays.cpp -o .work/rays4
python3 -I -B -S code/res_check.py .work/rays4
timeout 3500 .work/rays4 .work/res4.bin 4000000000 16 >.work/rays4.csv
cmp .work/rays4.csv code/receipts/rays4.csv
python3 -I -B -S code/rays_check.py summary .work/rays4.csv
```

### 5.3 补齐真实双前缀和所有交叉项（P-NTAIL-204 · FINITE COMPUTATION）

仍取 [SHAPES.md §3.3](SHAPES.md) 的 $A,A_*$。在 $A\cup R$ 共 59707901 个标签、8972994 轮、378364492809 个同轮有序项。将各窗分别计算的下上端点**交叉相减**，得到 $A,R$ 间两个方向合计的 178516211314 项，其 (9) 费用满足
$$
      0.000635898656395240\le 2B(A,R)\le0.000635898657856240 .
$$
这里 $B(A,R)$ 表示只算从 $A$ 到 $R$ 的双线性项。下界已超过 §5.2 中 $B(R)$ 上界的 6 倍。因此跨窗项不能忽略。

$D\le300001$ 的额外素数仍只有 $5415470351,8705089891$。重读 HEIGHT 与 COMPRESS 的原生收据，把素数截点改为 $4\cdot10^9$，核实 $(2\cdot10^9,4\cdot10^9]$ 没有这种惰性素数；因而可以用该截点取出这两颗素数。它们的 top 分别是 701、109，在 $A\cup R$ 有 29912、21271 个同轮项。两方向与两个对角共 102368 项，按 SHAPES §3.3 同一有理数与开方算法得两种费用增量的上端点
$$
         (112728736495115794482647,\ 141148512065519866474579)
                           \cdot10^{-30}.
$$
每种下端可各减 $102368\cdot10^{-30}$。于是对 $A_*'=A_*\cup R$ 有 378364595177 个有序项，
$$
 \begin{split}
    0.005178761398963819&\le B(A_*')\le0.005178761399875227,\\
    0.007219470693200500&\le \mathcal D(A_*')\le0.007219470695124401 .
 \end{split}                                                     \tag{P15}
$$
实际核算 $A\cup R$ 需 868.861 秒、峰值 512672 KiB。`merge4.cpp` 按 $(q,p)$ 双指针归并分离窗的排序表，检查各自严格递增与边界。大窗的定点估计同 §5.2，另两颗素数不经 32 位的记录。`price4.py` 读取原生收据，不代替其生成过程。

```sh
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/merge4.cpp -o .work/merge4
.work/merge4 .work/rays2b.bin .work/res4.bin .work/mres4.bin
sha256sum .work/mres4.bin
timeout 3700 .work/rays4 .work/mres4.bin 4000000000 16 >.work/mres4.csv
cmp .work/mres4.csv code/receipts/mres4.csv
python3 -I -B -S code/rays_check.py summary .work/mres4.csv
python3 -I -B -S code/price4.py .work/mres4.bin .work/mres4.csv 59707901
```

**替换 (C6) 的方法。** 真计数中只需把剩余的素数下限换成 $\max(4\cdot10^9,C(q,\nu))$，交叉端点用 $A_*'$，右端改为 $0.038821238600124773$，其它定义不变。或以同一下限重算 (H1)–(H3) 作上包络，或进一步只要求剩余 (K9) 至多 $0.016797072523$。最后一个值用 (P15) 的 $\mathcal D$ 上界代入 [SHAPES §4](SHAPES.md) 末式的完全平方检验。任一新输入仍只需在原 (C7) 中先用 (C2) 再对剩余统一计价，分段只在数值上进行，不重置实际历史。这里仅陈述有限替换，**没有**证明任一新的无穷输入。

### 5.4 不免去任何标签的完整 T 前缀（P-NTAIL-208 · FINITE COMPUTATION）

令 $A_4$ 为 $10^7<p\le4\cdot10^9$ 的**全部**惰性素数，$A_{4,*}$ 为再加入 $D\le300001$ 全部大于此截点的惰性素数。与 §5.3 的 $A_*'$ 不同，这里把 (C1) 内的所有标签都按原价保留。按升序 top、schedule C、$\bar w_p=1/H_p$，自配对和异素数两方向均计。$A_4$ 共 **94650316** 个标签、16882949 个非空轮、最大轮 32151 个，400820586648 个有序项，分别合并 479320 个大组、3344897337 个反演约数格、1089280094 个直接半阵项。结果为

|top|有序项|$10^{18} B$ 下|上|$10^{18}\mathcal D$ 下|上|
|---|---:|---:|---:|---:|---:|
|3|4|1279|1280|1279|1280|
|5–31|28288237|194192894680913|194192894691704|330637664208537|330637664232333|
|37–97|1984098843|1044371221941598|1044371222055032|1609986936474639|1609986936727477|
|101–997|123569553667|3328321075023790|3328321075638524|4533314099532344|4533314100842525|
|1009–9973|207347402218|575039347619862|575039347780514|703697084101683|703697084417148|
|大于 9973|67891243679|39442742766847|39442742781332|44817223935296|44817223961372|
|$A_4$|400820586648|5181367282034292|5181367282948384|7222453008253780|7222453010182131|
|$A_{4,*}$|400820689020|5181480010835031|5181480011749123|7222594156830090|7222594158758441|

和 §5.3 同样的额外两颗素数，在 $A_4$ 中同 top 的标签分别有 29912、21273 个。两方向及其对角共 102372 项。两种费用增量的上端点为
$(112728800739406906048013,141148576309810978039945)\cdot10^{-30}$，各减 $102372\cdot10^{-30}$ 可作下端。最后一行按合计的有理数再外取整。

**另一路全量核实。** `code/raydata.cpp` 仅扩大允许的上端点，用 SHAPES §3.1 的分段筛和约减得 $(2\cdot10^9,4\cdot10^9]$ 的全表，分段平方仍不超过 uint32。按 §5.3 的归并产生 $A_4$ 表。`code/audit4.cpp` 不包含生成器的代码。从 3 开始对所有奇数用连续位图 Eratosthenes 筛，第二张位图标记输入，逐个 $4i+3$ 核素性与出现一次等价。对每一行核 $h,g\mid M=(p-1)/2$，用从高位到低位的平方乘检验 $9^h=25^g=1$。对声称的 top $q$ 核素性、$q\mid D$，并独立试除余部。对每个不同的 $\ell\mid D$ 核 $\ell\le q$，按适用方向检验 $9^{h/\ell}\ne1$、$25^{g/\ell}\ne1$。共做 542500144 个后一类检验。与分段算法的 (9) 收据独立核人数、轮数、同轮人数平方和。这里没有声称用另一算法又算了全部 $4\cdot10^{11}$ 个价格。

附加诊断用 [SPLITTING.md §2](SPLITTING.md) 的 $J=M/H$。各窗以下限 $X=2^{\lfloor\log_2p\rfloor}$ 定义，首尾均依实际 $A_4$ 边界截断。$D=M$ 共 88025785 个，$h=g$ 共 60354031 个，最大 $J=45795$ 在 $p=2094938071$ 取到。

|条件|个数|其中 $D=M$|其中 $M/D>X^{1/k}$|其中 $h=g$|
|---|---:|---:|---:|---:|
|$J>X^{1/12}$|1298516|365562|821327|541809|
|$J>X^{1/6}$|62590|14190|30719|20445|
|$J>X^{1/4}$|2730|501|1098|737|
|$J>X^{1/3}$|119|25|39|23|

$k$ 为各行分母。`audit4.csv` 首行依次为开闭端点、标签数、轮数、有序项数、删因子检验次数。其后 $j=23,\dots,31$ 按上述二进窗，32 为合计；每行开头是 $j$、人数、等阶数、$D=M$ 人数、最大 $J$、一个取到它的 $p$，随后顺序放上表四行的四个数。幂比较用乘法，首次超过 $X$ 即停，最后一次前不超过 $X\le2^{31}$，乘数不超过 $2\cdot10^9$，在 uint64 内。`audit4.py` 对 6 个区间共 6058 个素数用 fibrekit 重算整张统计表和行序，再核大表每窗的最大值见证。

**重放。** 先依 SHAPES §3.2 取得 `rays2b.bin`，按本篇 §§5.2、5.3 编译 `rays4`、`merge4`。两段大文件的 SHA-256 见 LOG。依次生成上窗 99.7281 秒、724552 KiB，计费 857.127 秒、512596 KiB，核实 219.796 秒、367872 KiB。

```sh
export TMPDIR="$PWD/.work"
g++ -O3 -std=c++17 -Wall -Wextra code/raydata.cpp -o .work/raydata
g++ -O3 -std=c++17 -Wall -Wextra code/audit4.cpp -o .work/audit4
timeout 1600 .work/raydata 2000000000 4000000000 .work/upper4.bin
.work/merge4 .work/rays2b.bin .work/upper4.bin .work/full4.bin
sha256sum .work/upper4.bin .work/full4.bin
timeout 4300 .work/rays4 .work/full4.bin 4000000000 16 >.work/full4.csv
cmp .work/full4.csv code/receipts/full4.csv
python3 -I -B -S code/rays_check.py summary .work/full4.csv
python3 -I -B -S code/price4.py .work/full4.bin .work/full4.csv 94650316
timeout 3000 .work/audit4 .work/full4.bin 10000000 4000000000 >.work/audit4.csv
cmp .work/audit4.csv code/receipts/audit4.csv
python3 -I -B -S code/audit4.py .work/audit4 .work/raydata code/receipts/audit4.csv
```
