# 只读高度 9/2 内的真零点，同时扣除每一个局部校正

## 1. 结论（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

沿用 [TILTED (4060)–(4064)](TILTED.md) 的全部行、实数 $A,B,L,\sigma$、权 $W_*$、两域次数 $n,2n$、$w,g,H,Z,P$，固定 $U=1$、$R=9/2$。依 [REPORT §§3–4](REPORT.md)，保持同一 schedule C、同一全体历史、每个有限面板、固定 parity 和每颗一次指定的目标。$G_0$ 只含桥段上两端都不属于 $E_0$ 的原有序项，含对角。

本篇给出一行一个数 $\mathcal Y$。它是原两族内若干个域的**高度至 $9/2$ 的零点测度的线性函数**，没有常数项。权只用有理整数、素数幂的整除和实变积分。不用各素数上的分裂型、根式的模幂试验、分歧指数、整环或真阶。所有模数 $M<e^{19A}$，对每个 $a$ 只取 [TILTED (4076)](TILTED.md) 的位置子集，另加一对极点校准域。读的域和 GRH 的使用精确列在 §2。需要测到哪些零点的实用精度未解决。

写 $\Pi,H_{\rm pp}$ 为 (4066)、(4068) 的非负真素数及余下高次幂行和。本篇证明
$$
 \begin{aligned}
 \sum_{\rm rows} W_*\left|\mathcal Y-(Z+P-C_{\rm loc})\right|&<2^{-90},\\
 \sum_{\rm rows} W_*\left|\mathcal Y-\Pi-H_{\rm pp}\right|
                          &<2^{-46}+2^{-90}.
 \end{aligned}                                                       \tag{4720}
$$
于是只需再证一个命题
$$
 \boxed{\qquad
      \sqrt{G_0}+\liminf_{N\to\infty}\sum_{\substack{\rm rows\\a\le N}}
                W_* \mathcal Y \ \le\ .101611277229 .
       \qquad}                                                      \tag{4721}
$$
则有原 (12)、(N)、LP，再加 REPORT §4.2 的 A2 和 V 得 $\operatorname{density}(E)=0$。**(4721) 未证。** 行内必须先按符号合并，不能把几个单独的无限和相减。允许将 $\mathcal Y$ 换成正部，仍有 (4720) 第二行及上述充分性。

**与已有推导的关系。** 比对 [LIFTPOWER §§2–5](LIFTPOWER.md)、[SPHERE §§2–3](SPHERE.md)、[FLATHEIGHT §§1–4](FLATHEIGHT.md)、[TILTED §§2–6](TILTED.md)。这里只在各幂所在的等距序列上插值。通过扩大模数，让其它底数完全退出插值支撑。插值在原高度上进行。另用一对支撑内所有素数幂系数都为 0 的域，给出所有极点项的共同倍率。这样 [LOCALFACTOR (4710)](LOCALFACTOR.md) 的各个发散子列都会被扣除。没有援引外部采样定理。

## 2. 各对域的读法

对一对全虚域 $F_-,F_+$，次数 $n_-,2n_-$，及偶实函数 $f\in C_c^4(\mathbb R)$，$f(0)=0$，定义
$$
 \begin{aligned}
 \widehat f(y)&=\int_{\mathbb R} f(z)e^{iyz}\,dz,\qquad
 p(f)=\int_{\mathbb R} f(z)\cosh(z/2)\,dz,\\
 Y(F_-,F_+;f)
       &=\frac12\sum_{F_+}^{R}\widehat f(\gamma)
                         -\sum_{F_-}^{R}\widehat f(\gamma).
 \end{aligned}                                                       \tag{4722}
$$
总是计重数、中心及两个端点。注意这里**没有**除以次数。加上角标 $\infty$ 表示使用全部非平凡零点。记 $K(M;u,v)=\mathbb Q(\zeta_M,9^{1/u},25^{1/v})$，两根分母均奇且整除模数。

### 2.1 原表、插值表和校准表

* 原表用 $K(a;u,v)$ 和其加 $i$ 域。$Z=Y(g)/n,\ P=p(g)/n$。
* 插值位置 $\mathcal X$ 取 (4064) 中 $\mathcal E$ 满足 $x=s\ln\ell\le A+B$ 的位置，若 $\ell=2$ 就要求 $a\mid2^s-1$。若 $\ell$ 奇就要求 $\ell^s\equiv3\bmod4$。由 (4704) 不漏任何非零项。对每个这样的位置置
$$
 T=2A+x,\qquad J=T+x+1,\qquad
 k=\min\{j\in\mathbb Z_{>0}:\ell^j>e^J\}.                             \tag{4723}
$$
  当 $\ell$ 奇时用 $K(a\ell^k;u,v)$ 和其加 $i$ 域。当 $\ell=2$ 时用第一族 $K(a2^k;u,v)$ 和 $K(a2^{k+1};u,v)$。均记为 $F_{\ell,s,-},F_{\ell,s,+}$，相应的 (4722) 记为 $Y_{\ell,s}$。
* 校准表取 $T_0=6A$，令 $k_r$ 是满足 $r^{k_r}>e^{T_0+1}$ 的最小正整数，$r=3,5$。使用两族 $(3^{k_3}5^{k_5},1,1)$，记为 $F_{\circ,-},F_{\circ,+}$，相应的 (4722) 记为 $Y_\circ$。

本篇用 GRH 只对上述三组域的 Dedekind zeta 函数用 (355)、(6) 及 TILTED 中原表域的 (4068)。它们都是开头假设的特例。为推出 (12) 另继承 REPORT 中 (3900) 所列用途。特别 2 处是两个不同的第一族域。若在 $4\mid M$ 时仍取同一 $M$ 的两族，会得到同一个域。

### 2.2 取样函数

给 $r=3$ 或 4、$t>100$，用 $\Psi_{r,t}$ 表示下列卷积密度。把单位球面上的概率面积元乘 $e^{rt X}$，投影 $(X,Y,Z')\mapsto t Z'$，再与六个 $[-1/6,1/6]$ 上的均匀概率测度卷积。它偶、非负、支撑在 $[-t-1,t+1]$，**不除以总质量**。置
$$
 c(z)=\Psi_{4,T_0}(z)(1-\cos(z/4)),\qquad
 \eta=-Y_\circ(c)/p(c).                                              \tag{4724}
$$
对插值位置取
$$
 D_\ell=\begin{cases}
      2\ln\ell,&\ell\ \text{奇},\\
      f_2\ln2,\quad f_2=\min\{i\ge1:a\mid2^i-1\},&\ell=2 .
 \end{cases}
$$
第二行只须在 $1\le i\le s$ 内找，因为该位置已通过整除。置 $\operatorname{sinc}(y)=\sin(y)/y$，零点处按连续延拓。令
$$
 \begin{aligned}
 b_x(z)&=\frac{\Psi_{3,T}(z-x)}{\Psi_{3,T}(0)}
          \operatorname{sinc}\!\left(\frac{\pi(z-x)}{D_\ell}\right)
                       \frac{\sin(z/(32x))}{\sin(1/32)},\\
 f_x(z)&=\tfrac12 e^{-\sigma x}w(x)\{b_x(z)+b_x(-z)\}.
 \end{aligned}                                                       \tag{4725}
$$
$T,D_\ell$ 依位置取。定义本行的读数为
$$
 \boxed{\quad
  \mathcal Y= Z+\eta P-
       \frac1n\sum_{(\ell,s)\in\mathcal X}
                  \big\{Y_{\ell,s}(f_x)+\eta p(f_x)\big\}.
  \quad}                                                             \tag{4726}
$$
$\eta$ 是零点的线性函数。$P,p(f_x)$ 仅为显式权。以下先验算全高度的式子，再查截断。

## 3. 全高度下的逐项消元（P-GRH-60 续，CONDITIONAL）

### 3.1 次数、支撑及分歧

(4061) 给 $L<A,\ A\ge256\ln2>176,\ A\le B\le6A$。最后一式在第二型用 $b\le m,\ \ln 3<4\ln2$。所有位置均有 $\ell<a$，$\ln 2\le x\le7A$。故 $T\le9A,\ J\le16A+1$，且
$$
 \ell^k\le\ell e^J\le e^{3A+2x+1}\le e^{17A+1},\qquad
  3^{k_3}5^{k_5}\le15 e^{2T_0+2}\le128 e^{2T_0}.                      \tag{4727}
$$
特别所有读入的圆分模数（包括加 $i$ 时再乘 4）小于 $e^{19A}$。次数一律为圆分模数的 $\varphi$ 乘两个根分母的积，因分母均为奇数，见 [SPLIT §2.1](SPLIT.md) 和 [P98 (Z2)](../n-tail-20261213/ZEROSETS.md)。同一整阶判别式估计给 $\operatorname{rd}(F)\le15 [F:\mathbb Q]$，对偶圆分模数亦然，迹矩阵仍为同样三个基的张量积。插值对中 $n_-/n\le\ell^k$，校准对中 $n_-\le128e^{2T_0}$。因此每个域 $\ln[F:\mathbb Q]<21A$。

$\Psi_{r,t}$ 支撑的断言由投影和六个平滑区间的长度给出。投影的密度有界，在任一点两侧分段连续。每个均匀平滑将导数化为两个平移之差除以全宽，故卷积后至少 $C^5$。于是 $c$、$f_x$ 满足 (4722) 的条件，支撑半径分别不超过 $T_0+1,J$。两者在 0 都等于 0，(4725) 的正弦因子在这里有用。分母严格正的下界见 §4.1。

本节使用 §2 所列相应两域的 GRH。对这两个域各用 [TRACEFIT (355) 与 §1.1](TRACEFIT.md)，得
$$
 Y_\infty(f)+p(f)=
  \sum_{Q\ \mathrm{prime\ power}}
       \big\{c_{F_-}(Q)-\tfrac12 c_{F_+}(Q)\big\}
              \frac{2f(\ln Q)}{\sqrt Q}.                             \tag{4728}
$$
这里 $Q$ 遍历有理素数的正整次幂，每个数只计一次。两域全虚，Gamma 项以 $n_+-2n_-=0$ 的次数关系消去，判别式项用 $f(0)=0$ 消去。极点系数由 $1/2-1$ 乘 2 得到负 1，在 (4728) 左端为正号。

若域含 $b$ 次单位根且 $(b,Q)=1$，则 $c_F(Q)\ne0$ 必有 $b\mid Q-1$。确实由 (4705) 或理想的剩余域，在 $\mathbb F_Q$ 中须仍有 $b$ 次本原单位根，因模该素数的 $X^b-1$ 可分。校准对在支撑内任一底数至少要通过 $3^{k_3}$ 和 $5^{k_5}$ 中的一个整除条件，但两者都大于支撑内的 $Q$。故
$$
                       Y_{\circ,\infty}(c)=-p(c).                   \tag{4729}
$$
对插值对，用大于 $e^J$ 的 $\ell^k$ 排除一切不以 $\ell$ 为底的幂。

对余下的 $\ell^j$，有
$$
 c_{F_{\ell,s,-}}(\ell^j)-\tfrac12 c_{F_{\ell,s,+}}(\ell^j)
                             =n D_a(\ell^j).                         \tag{4730}
$$
奇素数处，放大后的圆分模数去掉全部 $\ell$ 幂仍与原先相同，根分母未变。(4702) 的 $E$ 与次数按同一倍率增加，而 $r_\ell$ 和 (4703) 的条件均不变。因此**未除次数**的系数在两域各自不变，包含 $\ell=3$ 或 $\ell$ 已整除根分母的情形。

在 2 处，$K(a;u,v)$ 不分歧。$\mathbb Q(\zeta_{2^j})$ 在 2 处有分歧指数 $2^{j-1}$，因为 $j\ge2$ 时 $1-\zeta_{2^j}$ 的 $2^{j-1}$ 个共轭互为单位倍，乘积为 2，且分歧指数不超过次数。这些单位倍关系由两个互逆的奇指数和等比求和可见。故添入后分歧指数正好乘上整个相对次数，剩余次数不变。取 $j=k,k+1$，由 (4705) 得两个未除次数的系数都与 $K(a;u,v)$ 相同，即 $(\ln2)n\mathbf1_{a\mid2^i-1}$ 在 $2^i$ 处的值。代入 (4701) 即为 (4730)。

### 3.2 各条等距序列

若 $\ell$ 奇，非零项只有奇次，由 (4704)。$s$ 也是奇数。故对每个可能非零的 $j$，$j\ln\ell-x$ 和 $-j\ln\ell-x$ 都是 $D_\ell$ 的整数倍。$\ell=2$ 时，(4701) 给 $j,s$ 均为 $f_2$ 的倍数，也有这两个整除关系。公式 (4725) 的 sinc 在每个非零倍数处为零，而 $b_x(x)=1$，所以在这些 $j$ 上
$$
                2 f_x(j\ln\ell)=
                  e^{-\sigma x}w(x)\mathbf1_{j=s}.
$$
即使 $D_a(\ell^s)=0$ 也适用 (4728) 的下一结论，不要求先做其根式试验。
$$
       \frac{Y_{\ell,s,\infty}(f_x)+p(f_x)}n
        =D_a(\ell^s)e^{-(1/2+\sigma)x}w(x).                         \tag{4731}
$$
这就证明 (4726) 在**仅对插值表和校准表**恢复全高度时等于 $Z+P-C_{\rm loc}$。原表仍取 $R$，不必在本次校正中再付 (4068) 的误差。

## 4. 所有新域在高度 $9/2$ 外的代价

### 4.1 平滑密度的上下界

以下的实变估计不用 GRH。由 [SPHERE (2275)](SPHERE.md) 的球面旋转，设 $\operatorname{sinhc}(v)=\sinh(v)/v$ 并在 0 取 1，则
$$
 \widehat\Psi_{r,t}(y)=
     \operatorname{sinhc}\big(t\sqrt{r^2-y^2}\big)\operatorname{sinc}(y/6)^6 .
                                                                    \tag{4732}
$$
这里可直接用商的偶幂级数，$|y|\ge r$ 时第一个因子模至多 1。下面用
$$
 \begin{aligned}
  0\le\Psi_{r,t}(z)&\le e^{rt}/(2t),\\
   |z|\le1\quad&\Longrightarrow\quad
        \Psi_{r,t}(z)\ge e^{rt}/(16t^2).
 \end{aligned}                                                       \tag{4733}
$$
确实投影前的面积元为 $d\theta\,dZ'/(4\pi)$，$X=\sqrt{1-(Z')^2}\cos\theta$。卷积前在 $|z|\le2$ 处用 $Z'=z/t$ 和 $|\theta|\le1/t$，得 $X\ge1-5/t^2$，故指数至少 $e^{rt}/2$，因为 $t>100,\ r\le4$。只用这一段方位角已给下界 $e^{rt}/(4\pi t^2)$。六个区间的位移共至多 1，故 (4733) 成立。上界直接对全部角度积分。由 $1-\cos(z/4)\ge1/256$ 在 $1/2\le z\le1$ 成立（用至四次项），得
$$
                   p(c)\ge \frac{e^{4T_0}}{2^{13}T_0^2}.           \tag{4734}
$$

现在设 $|y|>9/2$。乘 $\operatorname{sinc}(\omega(z-x))$ 是在频域作 $[-\omega,\omega]$ 上的均匀平移平均，带模为 1 的相位。由定义积分即可。乘 $\sin(z/(32x))$ 对应正、负两个平移，系数绝对值之和为 1。总平移幅度不超过
$$
           \pi/D_\ell+1/(32x)<3/2 .
$$
对奇 $\ell$ 用 $D_\ell\ge2\ln3$，对 2 用 $D_\ell\ge\ln(a+1)>29$，且 $x\ge\ln2$。校准函数的幅度至多 $1/4$，系数绝对值之和为 2。故插值频率 $|y'|\ge3$，校准频率 $|y'|\ge4$，均有 $|y|\le1.5 |y'|$，以及
$$
        (1+y^2)(6/|y'|)^6\le (1+(9/2)^2)2^6<2^{11}.
$$
由 $\sin(1/32)>1/64$、(4732)、(4733)，再用位移相位和反射不改模，得
$$
 \begin{aligned}
 (1+y^2)|\widehat f_x(y)|&\le 2^{21} T^2 e^{-3T-\sigma x},\\
 (1+y^2)|\widehat c(y)|&\le 2^{12}.
 \end{aligned}                                                       \tag{4735}
$$

### 4.2 插值和校准分别求和

对 §2 的每个域 $F$ 单独用它的 GRH，以 [SPLIT (6)](SPLIT.md) 在 $3/2$ 取实部，同 [ZEROBAND (4044)](ZEROBAND.md)，
$$
 \frac{1}{[F:\mathbb Q]}\sum_F\frac1{1+\gamma^2}
      \le3+\tfrac12(21A+\ln15)<12A.                                 \tag{4736}
$$
因此 (4722) 中两项合用的零点权不超过 $24 A n_-<2^5 A n_-$，没有预设两域高处零点的相消。

由 (4727)、(4735)–(4736)，每个位置的误差至多
$$
 \begin{split}
 \frac1n |Y_{\ell,s}(f_x)-Y_{\ell,s,\infty}(f_x)|
   &\le 2^{26} A T^2 e^{3A+2x+1-3T-\sigma x}\\
   &\le 2^{35} A^3 e^{-3A}e^{-(1+\sigma)x}.
 \end{split}                                                        \tag{4737}
$$
这里 $T=2A+x\le9A$，并用 $81e<2^9$。不同位置的 $e^x$ 是不同正整数。故末因子之和不超过 $\sum_{n\ge2} n^{-3/2}\le2$，这一步不需要高幂底数的筛法。插值表每行的总误差至多 $2^{36}A^3 e^{-3A}$。

对校准表，用 (4729)、(4734)–(4736) 得
$$
      |\eta-1|\le 2^{12+5+7+13} A T_0^2 e^{-2T_0}
                     <2^{43} A^3 e^{-12A}.                         \tag{4738}
$$
还要估计它乘的全部极点权。$P\le6A$ 由 (4080)。用 (4733)、$|\operatorname{sinc}|\le1$ 得 $\|f_x\|_\infty\le512T e^{-\sigma x}$，于是
$$
 \begin{aligned}
 |p(f_x)|&\le 1024 J T e^{J/2-\sigma x}
          \le 2^{19} A^2 e^{4.5A},\\
 P+\frac1n\sum_{\mathcal X}|p(f_x)|
          &\le 2^{23} A^3 e^{5.5A}.
 \end{aligned}                                                       \tag{4739}
$$
第一行用 $J\le17A,\ T\le9A,\ J/2-\sigma x\le A+x/2+1/2\le4.5A+1/2$。第二行只需 $\ell<a<e^A$，且 $s\le7A/\ln2<11A$。将 (4738) 乘 (4739)，得 $2^{66} A^6 e^{-6.5A}<2^{36} A^3 e^{-3A}$，例如用 $A\ge176,\ A^3\le e^A$。这也解释了为何校准必须同时控制所有极点权，只估计校准倍率本身不够。

### 4.3 所有行、所有域

结合 (4737)–(4739)，每行 (4720) 第一项绝对值小于 $2^{37}A^3 e^{-3A}$。照 (4074) 令 $z_0=1/256,\ \gamma_0=1,\gamma_1=4/3,\ B_0=m,\ B_1=I(t)(mb)^{2/3}$，$\gamma_\iota$ 在此只是一个指数。用 $A\le6.1L\le6.1\cdot96 a^{z_0}$、$(6.1\cdot96)^2<2^{19}$，得
$$
 \begin{split}
 \sum_{\rm rows} W_*\, 2^{37}A^3 e^{-3A}
 &\le 2^{62}\sum_{\iota=0,1}
  2^{-256(3-\gamma_\iota-1-3z_0)}
                 \sum_{\text{该型行}} B_\iota a^{-1-\gamma_\iota-z_0}\\
 &\le 2^{62-167}\cdot257\,(2+80)<2^{-90}.
 \end{split}                                                        \tag{4740}
$$
第二行直接用 [TILTED (4074)–(4075)](TILTED.md) 对两个正和的估计。这里 $A$ 的下界始终是 $256\ln2$，与 $\ln a$ 的下界不同。得 (4720) 第一行，再用原域的 (4068) 得第二行。

### 4.4 充分性

先在 $a\le N$ 的有限表用 (4720) 第二行，将 (4067) 所用的 $\Pi$ 加总，因 $H_{\rm pp}\ge0$，
$$
 \sum_{a\le N}W_*\Pi
       \le\sum_{a\le N}W_*\mathcal Y+2^{-46}+2^{-90}.
$$
左端单调，右端的级数是非负级数加一绝对收敛的级数，故取下极限有效。用 (4067) 以及 [TILTED §3.4](TILTED.md) 在首次越线处的同一 $F$，则 (4721) 足够，因为
$$
       2^{-42}+2\cdot2^{-46}+2^{-90}
          <256\cdot10^{-15}<423356\cdot10^{-18}.                    \tag{4741}
$$
原表、插值及校准共用上述余量。再按 REPORT §4.2 取 (N)、LP 及密度结论。这里没有给任一行的低零点相消作上界。仅把 (4736) 用到 $|y|\le9/2$ 上并取绝对值，会丢掉 (4731) 在有符号和中的抵消。

## 5. 数值检验与重放

~~~sh
python3 -I -B -S code/cardinallift.py | cmp - code/receipts/cardinallift.txt
python3 -I -B -S code/tilted.py | cmp - code/receipts/tilted.txt
~~~

[脚本](code/cardinallift.py) 用分数、幂级数余项和 $22/7-\pi=\int_0^1 x^4(1-x)^4/(1+x^2)\,dx>0$ 复查 §§3–4 的常数，恒等式由脚本所验多项式除法和反正切积分即得。两种指数在 (4740) 取整前是 $253,503/3$。该式末个上界乘 $2^{90}$ 为 $10537/16384$。(4741) 左端乘 $10^{18}$ 后上整是 255796。对 (4732) 比对 231 个球面双偶矩，并将六个均匀测度的卷积用幂级数乘法和端点展开各算一次，比较至 40 次项。

* [收据](code/receipts/cardinallift.txt) 的小表用奇 $3\le a\le51,\ u,v\mid a$，为测试代数取 $A=\ln(2a)$。对 $\ell<a,\ \ell\le47,\ s\le11,\ \ell^s\le (2a)^7$ 入选的位置，核 2089 次放大。在放大后 $1\le j<k$ 的 39736 项中，按 (4704) 非零 3942 项。直接查两个 sinc 自变量除以 $\pi$ 后的整数和零值，留下 2 处的 149 项、奇素数处的 429 项。后者分 $\ell\mid a,\ \ell=3\nmid a$ 和其余，依次 300、16、113。另核校准的 3931 个零、奇素数放大后其他底数的 27672 个零。这里用 LOCALFACTOR 的公式作对照，测试插值和倍率，并未从大域零点反推 (4704)。
* 另取 (4710) 的 17 个大幂，$m>2^{256}$，检查 (4730) 和圆分模数上界。最大的 $4a\ell^k$ 有 6200 个二进位。校准和插值中遇到最小 $k$ 的查找都以 $e$ 的有理上下界夹住阈值。

小表没有验证大域零点之和。特别是即使 (4720) 的误差极小，(4721) 当中的有符号量仍可能很大。
