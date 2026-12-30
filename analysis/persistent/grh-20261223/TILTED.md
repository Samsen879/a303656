# 不恢复单颗素数，直接用高度 9/2 的两族零点给远段定价

## 1. 一个同时处理零与非零目标的输入（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保持 [REPORT §§2–4](REPORT.md) 里的原 schedule C、D-CRIT (12)、每个有限面板、固定 parity 和每颗已选定的目标、同一新旧全体历史。继承用域限于该报告证明 (3900) 所需的清单。这里另用奇数 $a,\ u,v\mid a$ 的两族 $(a,u,v)$，精确的行集见 (4060)–(4061)。下标 $a$ 在本篇是圆分模数。零点要计重数、中心和高度端点。高度外的估计也使用这两族的 GRH。

以下给出一个**充分条件**。它与 (4100) 不需合用。$G_0$ 仍是 REPORT 中 $2^{41}<p\le2^{256}$ 的真素数有序对，含对角、去掉两端任一落在 $E_0$ 的项。远段将不再逐颗读取两个真阶。

### 1.1 正权行表

一行由 $\iota\in\{0,1\}$ 和正奇数 $u,v,d$ 指定，$d$ 平方自由（可为 1）。两根分母 $u,v$ 分别对应 9、25。置
$$
 \begin{gathered}
    m=[u,v],\quad b=(u,v),\quad t=m/b,\quad a=md,\quad L=\ln a,\\
    A=\max(256\ln2,\ \ln(2md^2)),\\
    K_a=\mathbb Q(\zeta_a,9^{1/u},25^{1/v}),\quad K'_a=K_a(i),\quad
    n=mb\varphi(a).
 \end{gathered}                                                      \tag{4060}
$$
用 $[\, ,\,]$ 表示 lcm，$(\, ,\,)$ 表示 gcd。$\zeta_a$ 和两个正根按开头定义。行表为
$$
 \begin{array}{c|c|c|c|c}
 \iota&\text{限制}&B&\sigma&W_*\\ \hline
 0&u=v=m\ge2^{42}&\ln(2m^6)&1/2&21m/A\\
 1&m\ge2^{63}&\ln(3m^2 b^2)&5/6&56 I(t)(mb)^{2/3}/A .
 \end{array}                                                        \tag{4061}
$$
只取 $A\le B$。$I(t)=\prod_{\ell\mid t}\gamma_\ell$，乘不同素数，$\gamma_\ell$ 在 $\ell\le31$ 取 $4/3$，其余取 2。每行有 $L<A\le B<6.1L$，不要求 $(d,m)=1$。

### 1.2 只读低零点的数

置 $R=9/2,\ T=A/2-1>0,\ h=1/4$。在单位球面 $\mathbb S^2$ 上用总质量 1 的均匀面积元，将 $e^{RTx}$ 乘到点 $(x,y,z)$ 上，再投影到 $Tz$。将所得测度与四个 $[-h,h]$ 的均匀概率测度卷积，记为 $\nu$。置
$$
 \begin{split}
 \Omega(s)&=\int e^{s x}\,d\nu(x)
   =\frac{\sinh(T\sqrt{R^2+s^2})}{T\sqrt{R^2+s^2}}
                   \left(\frac{\sinh(hs)}{hs}\right)^4,\\
 d\mu_\sigma(x)&=\frac{e^{\sigma x}}{\Omega(\sigma)}\,d\nu(x),\\
 w(x)&=(\mathbf1_{[A/2,B+A/2]}*\mu_\sigma)(x),\\
 g(x)&=\tfrac12\{e^{-\sigma x}w(x)+e^{\sigma x}w(-x)\},\\
 H(y)&=\Re\left(\frac{\Omega(iy)}{\Omega(\sigma)}
               \int_{A/2}^{B+A/2} e^{(iy-\sigma)x}\,dx\right)
               \quad(y\in\mathbb R).
 \end{split}                                                        \tag{4062}
$$
双曲正弦商在 0 取 1。这里分母是 $\Omega(\sigma)$，一般不同于总质量 $\Omega(0)$。令 $c_F(k)$ 为 $-\zeta_F'/\zeta_F$ 的 Dirichlet 系数，
$$
 \begin{split}
 D_a(\ell^s)&=c_{K_a}(\ell^s)/n-c_{K'_a}(\ell^s)/(2n),\\
 Z&=\frac1n\left(\frac12\sum_{K'_a}^{R}H(\gamma)
                                  -\sum_{K_a}^{R}H(\gamma)\right),\\
 P&=\frac1n\int_{\mathbb R}g(x)\cosh(x/2)\,dx .
 \end{split}                                                        \tag{4063}
$$
零点写为 $1/2+i\gamma$，和取 $|\gamma|\le R$。每个模数取 $1\le U\le L^4$，例如一律取 $U=1$。定义这行要读的一小组局部因子
$$
 \begin{split}
 \mathcal E={}&\{(\ell,s):\ \ell\mid30a,\ s\ge1\}\\
       &{}\cup\{(\ell,s):\ \ell\nmid30a,\ \ell<Ua,\ s\ge3\ \text{奇},
                                \ \ell^s\equiv1\bmod a\},\\
 C_{\rm loc}={}&
       \sum_{\substack{(\ell,s)\in\mathcal E\\s\ln\ell\le A+B}}
          D_a(\ell^s)\ell^{-s(1/2+\sigma)} w(s\ln\ell),\\
 \mathcal Z={}&\sum_{\rm rows} W_*\, [Z+P-C_{\rm loc}]_+ .
 \end{split}                                                        \tag{4064}
$$
$\ell$ 始终为素数。计算 $C_{\rm loc}$ 的有限步骤及每行所需的不同局部位置上界见 §4。特别是没有用一次素数的全体分裂位来定义它。各行内部先按符号合并，最后的非负和按有限部分和取上确界。

**定理。** 在开头 GRH 下，只需再证这一个命题
$$
       \boxed{\qquad
         \sqrt{G_0}+\mathcal Z\le .101611277229 .
                \qquad}                                            \tag{4065}
$$
就能得到 (12)、(N)、LP，再加 REPORT §4.2 的 A2 和 V 得到 $\operatorname{density}(E)=0$。**(4065) 未证。** 下面证明的是这个蕴涵和 (4068) 的截断精度。相对 [FLATHEIGHT (2312)](FLATHEIGHT.md)，这里没有按每个候选数做点值恢复，不需把圆分模数提高到候选数的幂次以上。相对 [ZEROBAND (4043)](ZEROBAND.md)，这里对全部远段和两个可能的收费类型给同一绝对高度，需要带局部校正。仍没有可行的大域零点计算。

## 2. 用指标的公倍数和一个短约数支付 $K$

对每行只供证明使用，置
$$
 \Pi=\sum_{\substack{p>5\ {\rm prime},\ p\equiv3\bmod4\\
              a\mid M,\ u\mid M/h_p,\ v\mid M/g_p}}
         \frac{\ln p}{p^{1/2+\sigma}}w(\ln p).
                                                                    \tag{4066}
$$
$M=(p-1)/2,\ h_p=\operatorname{ord}_p9,\ g_p=\operatorname{ord}_p25$。不再限 $p>2^{256}$。$w$ 是非负函数，在 $[A,B]$ 恒等于 1，在 $[0,A+B]$ 外为 0，因 $\mu_\sigma$ 是支撑在 $[-A/2,A/2]$ 的概率测度。沿用 REPORT §3 的 $F_0,F_1,f_0,f_1,C,D,K,P_{\rm ind}=M^2/(h_pg_p)$（本文的 $P$ 指极点项）。则
$$
   5\sum_{p>2^{256}}\frac{K}{M}
          [\max(F_0,F_1)-L_j(C)]_+
       \le 5\sum_{p>2^{256}}\frac{K}{M}(f_0+f_1)
       \le \sum_{\rm rows} W_*\Pi .                                \tag{4067}
$$
两侧无穷和均按非负约定。左边两和只取惰性素数。

* **零型。** 只看 $f_0\ne0$。取 $u=v=m=C=M/D$，有 $p<2C^6$ 且 $m\ge2^{42}$。这时 $t=1,\ D=tM/m$。
* **非零型。** 只看 $f_1\ne0$。取 $u=M/h_p,\ v=M/g_p$，有 $b=C$，$P_{\rm ind}=mb$，$D=tM/m$。由 $P_{\rm ind}^2>M$ 得 $p\le3m^2b^2$，$m>2^{63}$，并有 $f_1=2.1(mb)^{2/3}/M^{1/3}$。

两种都用 $Y=M/m$。因 $K\le I(D)\le I(t)I(Y)$，有
$$
 K\le 2I(t)\!\!\sum_{\substack{d\mid Y,\ d\ \mathrm{squarefree}\\ d\le\sqrt{Y}}}\!1 .
$$
确实 $I(Y)\le 2^{\omega(Y)}$，可将 $\operatorname{rad}(Y)$ 的每个因子与其补因子配对，至少一半不超过 $\sqrt Y$，$Y=1$ 单列。对每个这样的 $d$，$a=md\mid M$，$2md^2\le2M<p$，故 $\ln p\in[A,B]$，$w=1$。用 $p/M<2.01$，
$$
       5\cdot2\cdot2.01<21,\qquad
       5\cdot2\cdot2.1\cdot(2.01)^{4/3}<56 .
$$
代回各行给第二个不等式。这里宁可重复计不同收费类型或额外的指标约数，不能将这些重复计数当成原目标真的多收了钱。左式只用 $F_i\le f_i$，因此不借用 (3943) 的新预算。

## 3. 每行只在高度 $9/2$ 内保留符号（P-GRH-60 续，CONDITIONAL）

本节仅用 (4060)–(4061) 的两族 $(a,u,v)$ 的 GRH。先给出**逐行取绝对值以后**的总误差。记
$$
 H_{\rm pp}=\sum_{\substack{\ell\ge Ua,\ \ell\nmid30a,\ s\ge3\ {\rm odd}\\
                     \ell^s\equiv1\bmod a}}
        D_a(\ell^s)\ell^{-s(1/2+\sigma)}w(s\ln\ell).
$$
则
$$
 \boxed{\quad
     H_{\rm pp}\ge0,\qquad
     \sum_{\rm rows}W_*\left|\Pi+H_{\rm pp}-(Z+P-C_{\rm loc})\right|
                        <2^{-46}.
       \quad}                                                       \tag{4068}
$$
把 $Z+P-C_{\rm loc}$ 换成其正部也成立。

### 3.1 完整高度下的恒等式

(4062) 的变换见 [SPHERE §2.1 (2275)](SPHERE.md) 的球面旋转和整函数延拓，这里直接取未归一化的投影测度。已核对该文对 Kaiser–Bessel 窗的说明，外部原始出处仍为 **UNVERIFIED**。这里只用仓库内证明。投影密度有界且分段连续，移动平均四次后至少有三阶连续导数，再乘指数、与区间卷积后 $w$ 至少为 $C^4$，在支撑端点及其外为零。$g$ 偶，$g(0)=0$。作 Fourier 变换时，正半轴分支给
$$
 \int e^{(iy-\sigma)x} w(x)\,dx
      = \int_{A/2}^{B+A/2}e^{(iy-\sigma)x}\,dx
           \frac{\Omega(iy)}{\Omega(\sigma)} .
$$
这是把指数因子先乘在平滑测度上的原因。负半轴给共轭，合起来是 $H(y)$。

由 [SPLIT §2](SPLIT.md) 两域次数为 $n,2n$，均全虚。对各自的真零点用 [TRACEFIT (355)](TRACEFIT.md)，各除自身次数，按 $K'_a$ 减 $K_a$ 取差。Gamma 项相消，判别式项各为 0。以 $Z^\infty$ 表示 (4063) 的全高度版，则
$$
          Z^\infty+P=\sum_{\ell,s\ge1}
                 D_a(\ell^s)\ell^{-s(1/2+\sigma)}w(s\ln\ell).
                                                                    \tag{4069}
$$
左边极点项正是 $P$，系数来自 $2/n-2/(2n)=1/n$。在 $\ell\nmid30a$，(Z1) 或 [EVENSPECTRUM (2325)](EVENSPECTRUM.md) 的真域公式给
$$
 D_a(\ell^s)=(\ln\ell)\,\mathbf1_{\{
 \ell^s\equiv3\bmod4,\ a\mid\ell^s-1,\
      9^{(\ell^s-1)/u}\equiv25^{(\ell^s-1)/v}\equiv1\bmod\ell\}},
                                                                    \tag{4070}
$$
其中幂同余仅在整除条件成立时检查。确实 $u,v$ 均奇，$a\mid\ell^s-1$ 后相应多项式在 $\mathbb F_{\ell^s}$ 的分裂由两个幂条件给出，加入 $i$ 要求 $\ell^s\equiv1\bmod4$。一次项正好给 (4066)，因 $u,v$ 奇且两轴的阶均整除 $M$。其它好底数项都为奇次。故
$$
             Z^\infty+P-C_{\rm loc}=\Pi+H_{\rm pp}\ge0.             \tag{4071}
$$
这里不要求 $\ell\mid30a$ 时的差有特定符号。

### 3.2 高零点的行误差

由两族 $(a,u,v)$ 的 GRH 和 (6)，对 $F=K_a,K'_a$ 有
$$
  \frac1{[F:\mathbb Q]}\sum_F \frac1{1+\gamma^2}
       \le 3+\tfrac12(3L+\ln30)<2L.                               \tag{4072}
$$
同 [ZEROBAND (4044)](ZEROBAND.md)，用 $n\le a^3,\ L\ge42\ln2$。令 $R_\sigma=\sqrt{R^2+\sigma^2}$。若 $|y|>R$，球面因子为 sinc，模至多 1。四个移动平均因子共给至多 $(4/|y|)^4$。另一方面 $\Omega(\sigma)\ge e^{TR_\sigma}/(3TR_\sigma)$，因为 $TR_\sigma>1$。有
$$
  (1+y^2)(4/|y|)^4<16,\qquad
  \left|\int_{A/2}^{B+A/2} e^{(iy-\sigma)x}dx\right|
      \le2e^{-\sigma A/2}.
$$
代入 $T=A/2-1$，用 $R_\sigma<5,\ e^5<150$，得
$$
 \begin{split}
    (1+y^2)|H(y)|&\le36000 A\,e^{-(R_\sigma+\sigma)A/2},\\
  |Z-Z^\infty|&\le 2^{18} A L\,e^{-\beta_\iota A},\qquad
           \beta_0=5/2,\quad\beta_1=27/10 .
 \end{split}                                                        \tag{4073}
$$
第二行使用 $2\beta_\iota\le R_\sigma+\sigma$，两域的 (4072) 各用一次。没有用域间零点的独立性。

### 3.3 按 $b,t,d$ 求和

对 $z=1/256$ 及各正整数 $a$，$L=\ln a\le96 a^z$，由 $256/e<96$。设 $\gamma_0=1,\gamma_1=4/3$（此处是两个指数）。写
$$
    B_0=m,\qquad B_1=I(t)(mb)^{2/3}.
$$
因 $A\ge256\ln2,\ e^A\ge a$，按 (4073) 该型的总误差不超过
$$
 2^{24}\cdot96\cdot
   2^{-256(\beta_\iota-\gamma_\iota-1-2z)}
         \sum_{\text{类型 }\iota\text{ 的行}} B_\iota\,a^{-1-\gamma_\iota-z}.
                                                                    \tag{4074}
$$
对 0 型，放宽求和范围得 $\sum_m m^{-1-z}\sum_d d^{-2-z}\le257\cdot2$。
对 1 型，固定 $b,t$，$(u/b,v/b)$ 互素且乘积为 $t$，有 $2^{\omega(t)}$ 种。用 $2^{\omega(t)}I(t)\le4^{\omega(t)}\le\tau_4(t)$，其中 $\tau_k$ 计乘积为指定数的有序 $k$ 元组（正整数）。最后一个不等式逐素数只需把整个幂分给一个位置。因 $a=btd$，(4074) 的和至多
$$
     \sum_b b^{-1-z}\sum_d d^{-7/3-z}
             \sum_t\tau_4(t)t^{-5/3-z}
       \le 257\cdot 2\cdot(5/2)^4 <257\cdot80.                     \tag{4075}
$$
所有 Dirichlet 和仅用 $1+\int_1^\infty x^{-s}\,dx$ 的初等上界。两型的衰减指数分别为 $126$ 及 $91+13/15$，故 (4074) 合计小于
$$
       2^{24}\cdot96\cdot257(2\cdot2^{-126}+80\cdot2^{-91})<2^{-46}.
$$
结合 (4071) 得 (4068)。没有先在同一 $a$ 上把所有 $W_*$ 换成最大值，否则此处的收敛余量会损失。

### 3.4 回到 (12)

若 (4065) 成立，(4067)、(4068) 给 (3900) 的左边至多 $.101611277229+2^{-46}$。在 REPORT §4.1 中对此左边直接用同一个检验函数 $F$ 取内积。原需支付 $2^{-42}+2^{-46}$，现在连同 (4068) 只需
$$
              2^{-42}+2\cdot2^{-46}
               <256\cdot10^{-15}<423356\cdot10^{-18}.
$$
右端是已将一次价与平方根分别向上取整后的共同余量下界，见 [statement.py](code/statement.py) 的四列比较。仍有严格矛盾，推出 (12)。沿 REPORT §4.2 得其余蕴涵。这里未用 (4100)，也不声称 (4065) 严格推出原 (3900) 的比较数。

## 4. 局部位置表可以有多短

本节是 (4064) 的实际读法，不用 GRH。对 $\ell\mid30a$，用 [FLATHEIGHT (2315)](FLATHEIGHT.md) 在两个整数环的模 $\ell$ 商环上计映到 $\mathbb F_{\ell^s}$ 的保 1 环同态数，各乘 $\ln\ell$ 得相应 $c_F(\ell^s)$。这不要求整环等于三个幂基的积格。给出一种有限做法。从 [SPLIT §2](SPLIT.md) 的整元基生成的阶 $\mathcal O$ 出发，完整整数环在其迹对偶晶格内，因为整元乘以阶内的整元的迹仍属 $\mathbb Z$。在有限商 $\mathcal O^\vee/\mathcal O$ 上逐代表元查乘法矩阵特征多项式是否属于 $\mathbb Z[T]$。整元充要性来自所有共轭均整、以及该多项式首一且在代表元处为零。所得全部整陪集给出完整整数环，随后可在有限环上枚举。$\ell\nmid30a$ 的高幂用 (4070)，不必查整环。

每行用到的不同 $(\ell,s)$ 位置总数至多
$$
    18 L\left(2L+(U+1)\exp\left(\frac{(13+2\ln H_0)L}{H_0}\right)\right),
      \quad H_0=\ln L\ge6.                                         \tag{4076}
$$
小于此起点时可用 $18L(2L+Ua)$。特别该数是 $a^{o(1)}$，不计每个局部因子或求零本身的代价。

事实上 $s\le(A+B)/\ln2<18L$，$\omega(30a)<2L$。好位置必须满足 $\ell^s\equiv1\bmod a$。对奇素数 $r$ 及幂 $r^i\Vert a$，写 $s=r^j w,\ r\nmid w$。模 $r$ 上至多 $w$ 个根。任意两个同余模 $r$ 的根取比，若比为 $1+v$，则
$v_r((1+v)^s-1)=v_r(v)+j$，这里可用不等于 1 的整数提升。由二项展开，取 $w$ 次幂不改赋值，每次取奇素数 $r$ 次幂恰加 1。故每个模 $r$ 根至多有 $r^j$ 个模 $r^i$ 提升。CRT 给至多 $s^{\omega(a)}$ 个模 $a$ 的根。每个根在 $(0,Ua)$ 里至多 $U+1$ 次，直接按大小还有 $\ell\le e^{12.2L/s}$。若 $H_0\ge6$，由 $a\ge \omega(a)!$ 可得 $\omega(a)<2L/H_0$，因为
$$
       (2L/H_0)(H_0+\ln2-\ln H_0-1)>L .
$$
在 $s\le H_0$ 用根数，在 $s>H_0$ 用大小，即证 (4076)。同一个 $a$ 的所有行也可共用这份位置表。这里没有把高幂当作来自同样大的有理素数。

## 5. 余下高幂和极点会不会独自耗尽预算

以下是附加检验。(4065) 的证明只需要 (4071) 的非负性，没有另扣这里的上界。三个不等式均不用 GRH。
$$
 \boxed{\begin{aligned}
 \sum_{\rm rows}W_* H_{\rm pp}&<2^{-19} &&(U\ge1),\\
 \sum_{\rm rows}W_* H_{\rm pp}&<2^{-58} &&(U=L^4),\\
 \sum_{\rm rows}W_* P&<2^{-20}. &&
 \end{aligned}}                                                     \tag{4077}
$$
这里 $P$ 已在 (4064) 加回。选择 $U=L^4$ 时，(4068) 也就能直接比较 $\mathcal Z$ 与 (4067) 右边，误差小于 $2^{-46}+2^{-58}$，若其中一和有限则另一和亦有限。

### 5.1 高幂

记 $\alpha=1/2+\sigma$，取值 $1,4/3$。当 $s=3$，对每个模 $a$ 的根，用长度 $a$ 的左闭右开区间从 $Ua$ 起求和，放宽到全部整数，得
$$
 \sum_{\substack{\ell\ge Ua\\\ell^3\equiv1\bmod a}}\ell^{-3\alpha}
    \le 3^{\omega(a)}a^{-3\alpha}\sum_{i\ge0}(U+i)^{-3\alpha}
    \le 2\cdot 3^{\omega(a)}a^{-3\alpha}U^{1-3\alpha}.
$$
对 $s\ge5$，先求几何尾再积分比较，得至多 $4(Ua)^{1-5\alpha}$。用 $(\ln\ell)/A\le(A+B)/(3A)<3$，(4070) 给每行
$$
          W_* H_{\rm pp}\le 18 c_\iota B_\iota
                    3^{\omega(a)}a^{-3\alpha}U^{1-3\alpha},
                \quad c_0=21,\ c_1=56 .                            \tag{4078}
$$
记 $U_0$ 为所有 $U$ 的共同下界。对 0 型取 $a=md\ge2^{42}$，在 $a^{-2}$ 中先取出 $2^{-39}$，剩下 $a^{-1-1/14}$。对 1 型取 $a=btd\ge2^{63}$，先把 $B_1$ 写成 $a^{4/3}I(t)t^{-2/3}d^{-4/3}$，在 $a^{-8/3}$ 中取出 $2^{-100}$，也可剩下 $a^{-1-1/14}$。按奇数求 Dirichlet 和，用 $\sum_{n\ {\rm odd}}n^{-s}\le1+1/(2(s-1))$，这是按步长 2 从首项以后积分。和 (4075) 一样，逐素数将 $3^{\omega(a)}$ 放宽为 $3^{\omega(m)}3^{\omega(d)}$ 或再分开 $b,t$。$t$ 上 $2^{\omega(t)}I(t)3^{\omega(t)}\le\tau_{12}(t)$。两类贡献分别至多
$$
 \begin{split}
 &18\cdot21\cdot 2^{-39}8^3(3/2)^3 U_0^{-2},\\
 &18\cdot56\cdot 2^{-100}8^3(7/4)^{12}(11/8)^3 U_0^{-3}.
 \end{split}                                                        \tag{4079}
$$
取 $U_0=1,29^4$，即得前两式。

### 5.2 极点

$n=mb\varphi(a)$ 且 $a/\varphi(a)\le1.36(1+L/2)<L$，用 [RESIDUALPRICE §2](RESIDUALPRICE.md) 的奇数界。由 (4062)，
$$
       nP\le\int_0^\infty e^{(1/2-\sigma)x}w(x)\,dx
         \le\begin{cases}
             B&\iota=0,\\
             3e^{-A/6}&\iota=1 .
             \end{cases}                                          \tag{4080}
$$
第二支的平移积分带因子 $\Omega(\sigma-1/3)/\Omega(\sigma)\le1$，由正偶测度取 cosh 即得。第一支 $A\le B$ 给 $d\le m^{5/2}$，故 $L<4\ln m$、$\sum_d1/d\le3\ln m$，用 $B/A<7$ 得总量至多
$$
      1764\sum_{m\ge2^{42}}\frac{\ln^2m}{m^2}
                   <1764\cdot 1000\cdot2^{-42}.                    \tag{4081}
$$
最后用首项加积分，$\ln(2^{42})<30$。第二支逐行至多 $168 e^{-A/6} I(t)b^{-5/3} t^{-4/3} d^{-1}$。用
$e^{-A/6}\le2^{-38}a^{-1/60}$，及 $(bt)^{-1/12}\le2^{-5}$。对 $b,t,d$ 分别以指数 $19/12,5/4,1+1/60$ 作奇数和，$t$ 仍用 $\tau_4$，得到总量至多
$$
            168\cdot2^{-38-5}\cdot 2\cdot3^4\cdot31.               \tag{4082}
$$
把 (4081)、(4082) 相加即得 (4077) 最后一式。

## 6. 完全线性的版本与未证之处（P-GRH-126 续）

在 §1 的假设下，可以把 (4065) 中的 $\mathcal Z$ **替换**为
$$
 \liminf_{N\to\infty}
       \sum_{\substack{\rm rows\\a\le N}} W_*(Z+P-C_{\rm loc}).
                                                                    \tag{4083}
$$
也可以只用下面一条
$$
   \boxed{\quad
       \sqrt{G_0}+\liminf_{N\to\infty}
             \sum_{\substack{\rm rows\\a\le N}} W_*(Z-C_{\rm loc})
            \le .101610323554 .
     \quad}                                                         \tag{4084}
$$
证明时先用每个 $N$ 的有限和。由 (4068) 得
$$
 \sum_{a\le N} W_*\Pi
      \le \sum_{a\le N} W_*(Z-C_{\rm loc})
             +\sum_{a\le N}W_* P + 2^{-46}.
$$
左边单调，取下极限，用 (4077) 及 $.101610323554+2^{-20}<.101611277229$，就可按 §3.4 合账。事实上 (4083) 及 (4084) 内的下极限都是真极限，允许 $+\infty$，因为与非负级数之差绝对可和。**不要把 $Z$ 与 $C_{\rm loc}$ 各自的无限和分开求。** 取 $U=L^4$ 时，(4083) 与完整的真素数行和相差至多 $2^{-46}+2^{-58}$，理解为各自有限时的比较，否则两侧同为正无穷。

(4084) 在远段是低位零点测度的线性检验，校正项只取 §4 的有限位置。它失去的东西是 (4067) 中真阶定位、实际目标的选择和此前已付的逐颗折扣。仅在 (4072) 后对低零点全部取绝对值，$|H(y)|\le2e^{-A\sigma/2}$ 只给 $|Z|\le8L(1+R^2)e^{-A\sigma/2}$。即使限 $\iota=0,d=1$，$A=\ln(2m)$ 的尾段，乘 $W_*$ 的这一上界也随 $m^{3/4}$ 增长。对两族作差以后还须获得相消。这说明单独的绝对值步骤不足，没有证明 GRH 不能蕴涵 (4065) 或 (4084)。

## 7. 数值核验与重放

~~~sh
python3 -I -B -S code/tilted.py | cmp - code/receipts/tilted.txt
~~~

[脚本](code/tilted.py) 对 (4067)、(4072)–(4079)、(4081)–(4084) 的数值比较用分数和有理区间。第二型的衰减指数是 $1378/15$，按 $91$ 算。两型相加的高零点误差乘 $2^{60}$ 向上取整为 $15421<16384$。极点两支乘 $2^{48}$ 上整为 $112896000,26998272$。

* [收据](code/receipts/tilted.txt) 用方位角的偶次矩及 $z$ 积分，与旋转球面公式的 561 个混合矩对照，对指数相消查 136 个系数。
* 对 $7\le p<2^{17}$ 全部 6155 颗惰性素数，分别按两型枚举 19767 和 15179 个短约数。用 fibrekit 的两阶、top 和 $(p-1)/2$ 检查指标变换。11039 次恰有一半平方自由约数入表。为检查代数，本项不施加 (4061) 的大参数起点。
* 对 $3\le a\le399$ 的奇模数与奇数 $s\le25$ 枚举 2587 个根数。再用奇模数 $3\le a\le79$，好素数一次项至 4001，高幂底至 223、幂次至 9，对不同 $u,v$ 共作 33096 次 (4070) 比较，含 16684 个偶次项。差非零的一次项有 975 次，高幂在 $\ell<a$ 与 $\ell\ge a$ 两侧各有 213、1791 次。

这些检查不含真零点或大整环计算，也不验证 (4065)、(4084) 的联合上界。
