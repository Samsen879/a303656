# 在 $C=D$ 附近按共同指标的素因子个数计费

## 1. 一组允许 $C>D$ 的阶（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

在 [HEIGHTFOUR §2](HEIGHTFOUR.md) (3015) 的基础上，与 [ROUGHORDER §1](ROUGHORDER.md) 同时使用。固定 parity、逐颗预定目标、同一个新旧全历史、原 schedule C，沿用 [REPORT §§2–4](REPORT.md)、[USEFIELDS](USEFIELDS.md)、[MIXPLAN §1](MIXPLAN.md)、[TOPCUT §1](TOPCUT.md) 的调用。本篇仅在 §2.1 和 §4 对素数计数使用第一族 $(1,1,1)$（$\zeta_{\mathbb Q}$ 的 RH），见 [DYADIC (121)](DYADIC.md) 和 ROUGHORDER (3047)。没有对具体 $C$ 假设素因子分布。

真惰性素数 $p>2^{256}$ 的 $D=[h,g]$，$C=(p-1)/(2D)$，$K=\kappa_q I(r)$ 与 [REPORT §3.1.1](REPORT.md) 相同。两个费用 $H_{0p},H_{1p}$ 如 (3036)。本篇用
$$
 t=\ln D,\quad L=\ln t,\qquad
 n=\min\{\omega(C),\lfloor4L\rfloor\},\quad \rho=n/L,\qquad
 F(\rho)=1-\rho+\rho\ln\rho,\quad F(0)=1 .                            \tag{3052}
$$
$\omega$ 数不同的素因子，$\omega(1)=0$。$t\ge128$。$J(v)=v/\varphi(v)$。

**结论。** 取 $t\ge1024$，设存在任意一个奇素数 $\ell$ 使
$$
   \ell^a\Vert D,\quad a\ge1,\qquad w=D/\ell^a,\qquad \ell w\le t^3 .
$$
这里 $\ell$ 不必是 top。非零项可以全部移走。零型也可移走，条件是
$$
 \boxed{\qquad
    C\le \frac{D\,t^{F(\rho)}}{2^{70}\ell w(1+L)^3(1+\ln w)^4}.
        \qquad}                                                       \tag{3053}
$$
也就是说，满足全部这些条件的素数可从 (3015) 中整颗删除，右侧仍为 $.101430127144$。

当 $\ell w\le t$，下表给更直观的 $C\le D t^\gamma/(\ell w)$ 的充分指数 $\gamma$。每行在起点及其后都成立，符合多列时可以选最大的。第二数列允许 $C$ 为任意素数幂。

|$L$ 起点|不限 $\omega(C)$|$\omega(C)\le1$|$\omega(C)\le L/2$ 或 $\ge 3L/2$|$\omega(C)\le L/4$ 或 $\ge2L$|$\omega(C)\ge3L$|
|---:|---:|---:|---:|---:|---:|
|512|−.181|.805|−.073|.205|1.115|
|2048|−.050|.945|.058|.336|1.245|
|65536|−.002|.997|.106|.384|1.293|

例如 $L\ge512,\ \ell w\le t^{.1}$，第四数列覆盖到 $C=D t^{.105}$，等于 $C/D$ 可以超过 1。**不能**把这一点用于 $\omega(C)\sim L$ 的一般共同指标。表中无限制那列未达到 $C=D$。这也没有判定任何近处窗口的总费用。

## 2. 固定阶以后同时筛两种因子数偏差（P-GRH-110 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本节只用第一族 $(1,1,1)$。对任意奇数 $D,\ t\ge128,\ \sqrt D\le H\le D^2$，把所有奇数 $C\le H$ 按 (3052) 的 $n$ 归类。**不要求阶正确**。每个 $n=0,\ldots,\lfloor4L\rfloor$ 有
$$
 \boxed{\quad
  \#\{C:\,1\le C\le H,\ C\text{ 奇},\ 2DC+1\text{ 素},\
      \min(\omega(C),\lfloor4L\rfloor)=n\}
   \le 2^{14}\frac{J(D)H}{t^{1+F(n/L)}} .
        \quad}                                                       \tag{3054}
$$

### 2.1 两个素数和

本节只在这里用 $\zeta_{\mathbb Q}$ 的 RH。设 $x_0=2^{16},\ u=\ln x_0$。有
$$
 \sum_{\ell\le x}\frac{\ln\ell}{\ell}\le\ln x+1.3\quad(x\ge2),\qquad
 \sum_{3\le\ell\le H}\frac1{\ell-1}\le L+.85.                        \tag{3055}
$$
首式到 $x_0$ 已验过各跳跃点。其后
$\sum_{n\le x}\ln n\ge\sum_{\ell\le x}\lfloor x/\ell\rfloor\ln\ell$
且 (121) 给 $\theta(x)\le x+.45x^{3/4}$，所以除以 $x$ 即得。次式在 $x_0$ 前的和小于 $2.441$。之后用 $1/\ell$ 代 $1/(\ell-1)$ 的差额至多 $1/x_0$。在 $(x_0,H]$ 对 $1/(x\ln x)$ 用 $\theta$ 分部求和，去掉负的起点边界。主项是 $\ln\ln H-\ln u+1/u$。余项的右端点至多 $.45/(16u)$，积分用
$$
  .45\int_{x_0}^\infty x^{-5/4}\bigl(1/u+1/u^2\bigr)\,dx
       =.45(4+4/u)/(16u).
$$
由 $2.441-\ln u+1/u+.45(5+4/u)/(16u)+1/x_0<.15$，$\ln\ln H\le L+\ln2$ 得次式。

### 2.2 少因子时的随机筛

在 $Y=D^{1/32}$ 以内，每个素数 $\ell$ 都筛掉 $2DC+1\equiv0\bmod\ell$ 的根类（可能为空）。独立地以概率 $1-v$ 再筛掉 $C\equiv0\bmod\ell$，其中 $0\le v\le1$。对每个确定选择，记根数为 $b_\ell\le2$，且 $b_2\le1$，保留 $b_\ell>0$ 的模数。取 $Z=Y^4$ 及由这些素数组成的 $\le Z$ 的平方自由数集，含 1。按 [PRIMEINDEX §2.1 (515) 的平方权恒等式](PRIMEINDEX.md) 有
$$
 G=\sum_d\prod_{\ell\mid d}\frac{b_\ell}{\ell-b_\ell},\qquad
 \#\{\text{未筛去的 }1\le C\le H\}
      \le H/G+Z^2(1+\ln Z)^2 .                                     \tag{3056}
$$
具体用 $g(\ell)=b_\ell/\ell,\ h(\ell)=g(\ell)/(1-g(\ell))$，$g(d)\lambda_d=G^{-1}\sum_{d\mid e}\mu(e/d)\mu(e)h(e)$，$g,h$ 积性。集合对约数封闭，$\lambda_1=1,\ |\lambda_d|\le1$（保留 $af$，$a\mid d,\ f\le Z/d,\ (f,d)=1$，并对允许 $f$ 求和）。未筛去时只贡献 $d=1$。对两项根类同时命中的计数，模 $[d,e]$ 有 $[d,e]g([d,e])$ 类，故误差至多 $(\sum_{d\le Z}\tau(d))^2$。主项恒等式 $\sum_{d,e}\lambda_d\lambda_e g([d,e])=1/G$ 只使用 $1/g((d,e))=\sum_{a\mid(d,e)}1/h(a)$ 与 Möbius 反演。这些条件允许不同素数不同根数，且允许没有根的素数完全不入权。

把 $G$ 的截断去掉后归一化，得到每个素数以概率 $b_\ell/\ell$ 进入的独立选择。由 (3055)，所选数的对数期望至多 $2(\ln Y+1.3)<(2/3)\ln Z$，故保留 $d\le Z$ 后质量至少 $1/3$。因此
$$
 G^{-1}\le3\prod_{\ell\le Y}(1-b_\ell/\ell).
$$
取 $C$ 的筛根与第一种根不重合，故此乘积的期望至多
$$
 \prod_{\substack{\ell\le Y\\\ell\nmid 2D}}(1-1/\ell)
 \prod_{\ell\le Y}(1-(1-v)/\ell)
 \le\frac{2J(D)}{\ln Y}
 \prod_{\ell\le Y}(1-(1-v)/\ell).
$$
第一积来自有限 Euler 积覆盖 $\sum_{n\le Y}1/n>\ln Y$。第二积至少 $1/Y$（放大到所有 $2\le n\le Y$ 作连乘得到下界），而 $Z^2(1+\ln Z)^2\le H/(tY)$，只需在 $t=128$ 检查 $t(1+t/8)^2e^{-7t/32}<1$，以后递减。于是 (3056) 给
$$
 \sum_{\substack{1\le C\le H\\2DC+1\text{ 素}}}
       v^{\#\{\ell\mid C:\ell\le Y\}}
 \ \le\frac{193 J(D)H}t\prod_{\ell\le Y}(1-(1-v)/\ell) .               \tag{3057}
$$
约定 $0^0=1$。这里 $2DC+1>Y$，故通过第一种根的筛。也可逐个素数用不同 $v_\ell\in[0,1]$，左边的幂换成相应的乘积。

若 $n\le L$，取 $v=n/L$，每个被计者在左边的权至少 $v^n$。由同一 Euler 积和
$\sum_{\ell\le Y}(-\ln(1-1/\ell)-1/\ell)\le\sum_{m\ge2}1/(2m(m-1))=1/2$，
得 $\sum_{\ell\le Y}1/\ell\ge L-\ln32-1/2$。代入 (3057)，用 $193\cdot32\sqrt e<2^{14}$，便得 (3054)。

### 2.3 多因子时取小约数

当 $L<n\le4L$，取 $b=\lfloor n-L\rfloor$。对每个合格 $C$，任选其 $n$ 个不同素因子，从中均匀抽出 $b$ 个组成 $d$。对数期望至多 $(b/n)\ln H\le.75\ln H$，故至少有 $\binom nb/7$ 个平方自由约数 $d\le H^{7/8}$。此处允许 $b=0$，也允许 $C$ 还有其它素因子。

对每个这样的奇 $d$，令 $C=dm$，用 [PRICE (43)](PRICE.md) 于奇数 $m\le H/d$，模系数为 $2Dd$。因为 $J(Dd)\le J(D)J(d)$ 且 $\ln(H/d)\ge t/16$，每个 $d$ 的计数至多 $64J(D)H/(t\varphi(d))$。按不同素因子展开并用 (3055)，故总人数至多
$$
 \frac{448J(D)H}t\,\frac{(L+.85)^b}{b!\binom nb}.
$$
而
$$
 \ln\frac{b!\binom nb}{L^b}
 \ge\int_{n-b}^n\ln(x/L)\,dx
 \ge L F(n/L)-\frac1{2L}.                                           \tag{3058}
$$
因为 $L\le n-b<L+1$，略去的积分上界是 $\int_0^1 u/L\,du$。由 $b\le3L$，以及
$448\exp(2.55+1/(2\ln128))<2^{14}$ 即得 (3054)。两侧在同一 $F$ 上相接。对超过 $4L$ 的实际因子个数，不在 (3054) 中承诺比截断点更强的指数。

## 3. 把筛上界写成同一批可用的款项

给所有 $D>1$ 的奇数任意分配 $a_D\ge0,\ \sum a_D\le1$。该表为两种费用共用，也可分别取各自总和不超过 1 的两张。取 $t\ge128$。

* 对第一项，若
$$
 H_D(n)=\frac{D\,t^{1+F(n/L)}a_D}{2^{63}(1+L)KJ(D)}\ge\sqrt D,\qquad
                       C\le H_D(n),                                 \tag{3059}
$$
则可移走。确实 $0\le F(n/L)\le3$，故 $H_D(n)\le D^2$。将 (3054) 乘 $5K/D$，每个整数 $n$ 至多 $5\cdot2^{14-63}a_D/(1+L)$。合计 $4L+1$ 以内各类，再合计全部 $D$，费用小于 $2^{-44}$。
* 对第二项，令 $P(D)=\max(\sqrt D,\max_{\ell^a\Vert D}\ell^a)$，与 REPORT 的指标乘积无关。若
$$
            34 K\,\tau(D^2)\le2^{-44} t\,a_D\,P(D)^{1/3},            \tag{3060}
$$
则相应 $D$ 的全部第二项均可移走，合计至多 $2^{-44}$。固定 $[h,g]=D$ 后，所有相应素数的对数和至多 $\min(h\ln9,g\ln25)$，且 $\ln p>t$。再用
$$
 \frac{\min(h,g)}{(hg)^{2/3}}\le\max(h,g)^{-1/3}\le P(D)^{-1/3},
 \qquad 10.5\ln25<34 .
$$
枚举阶对时每个 $\ell^a\Vert D$ 有 $2a+1$ 种选择，故对数和估计至多用 $\tau(D^2)$ 次。

和 (3046) 合计，共用
$$
        6\cdot2^{-44}+2^{-55}<.000000000000650.                      \tag{3061}
$$
每颗只对去掉的类型收费；去掉一项后另一项仍须按 (3015) 扣去已付部分再取正部。(3061) 直接使用 [HEIGHTFOUR §2.4](HEIGHTFOUR.md) 的预算，没有与其它取整后的大额度叠用。

## 4. 大素数幂乘小整数

取
$$
 a_D=\sum_{\ell^a\Vert D,\ w=D/\ell^a}
    \frac{1}{4\ell\ln\ell}
    \frac{1}{2a(1+\ln a)^2}
    \frac{I(w)J(w)}{4w(1+\ln w)^4}.                                  \tag{3062}
$$
第一个因子对所有奇素数的和不超过 1。此处用第一族 $(1,1,1)$ 的 (3047) 第一式。对 $1/(x\ln x)$ 分部求和后，从 3 到无穷的积分上界为 $2/\ln3+1/\ln^23<4$（尚未除 4）。第二个因子对 $a\ge1$ 用首项加积分。第三个用 $I(w)J(w)\le\tau_3(w)$ 和
$\sum_{w\le e^u}\tau_3(w)/w\le(1+u)^3$，不计除数 4 时上界为
$\int_0^\infty4(1+u)^3/(1+u)^5\,du=4$。故三项相乘并放宽为独立求和得到 $\sum a_D\le1$。这里第三项只对奇 $w$ 求和。

因为 $KJ(D)\le3I(w)J(w),\ a\le t/\ln\ell\le t$，保留该 $\ell$ 项给
$$
 \frac{t a_D}{KJ(D)}
     \ge\frac{1}{96\ell w(1+L)^2(1+\ln w)^4}.                         \tag{3063}
$$
由 $96\cdot2^{63}<2^{70}$，(3053) 的右边至多为 (3059) 的上限。在 $t\ge1024,\ \ell w\le t^3$，它也至少为 $\sqrt D$。而 $P(D)^{1/3}\ge D^{1/3}/t$，$\tau(D^2)\le(2a+1)w^2\le3t^7$，故 (3060) 同时成立。两处只须检验
$$
 \begin{split}
  2^{70}t^3(1+L)^3(1+3L)^4&\le e^{t/2},\\
  2^{44}\cdot96\cdot102\,t^{11}(1+L)^2(1+3L)^4&\le e^{t/3}.
 \end{split}
$$
两行左边对数导数均不超过 $30/t$，在 1024 核即可。

在 $\ell w\le t$ 时，表中的指数为
$$
      F(\rho)-\frac{70\ln2+7\ln(1+L)}L
$$
的逐列下界。减项递减；$F$ 在 $[0,1]$ 递减，在 $[1,4]$ 递增。第二数列用 $F(1/L)$，后三列分别用 $\min(F(.5),F(1.5))$、$\min(F(.25),F(2))$、$F(3)$，上端截断永远不妨碍这些比较。

## 5. 重放

先核了本库 PRICE §1.1、PRIMEINDEX §2.1、NETDUAL §§2–3 和 [P135 §2.1](../n-tail-20261213/WINDOWS.md) 的 Selberg 权。这里需要的 (3054) 按 $D$ 和 $n$ 同时成立，不以未核实的外部因子分布定理为依据。

~~~sh
python3 -I -B -S code/omegac.py | cmp - code/receipts/omegac.txt
~~~

[收据](code/receipts/omegac.txt) 用 ROUGHORDER 的网格重算 (3055) 的 6542 个跳跃，验证截断误差、右列积分、15 个指数、预算及两处 $t=1024$ 的比较。对 $D=3,7,15,55,105$，素数取到 11，筛权截点 29；$v=0,1/3,1/2,1$ 的全部正概率选择共 330 套，19894 个有序项，精确核 (3056) 的主项、权界和 (3057) 平均前后的相等性。另核 19 个小约数截断和 $3\le D<1000$ 的 5205 对 $[h,g]=D$。数值只核有限代数，不把小 $D$ 代进要求 $t\ge128$ 的估计。

[ORDERRESERVE §3](ORDERRESERVE.md) 的真实 $D=3^{1278}\cdot2802785$ 有 $\lfloor t\rfloor=1418$，取 $\ell=3$ 即可。尽管 $q=181$，(3053) 的右边用 $F\ge0$ 已至少 $2^{1928}$。这颗 $C=1$，只能核对适用性，不能充当 $C>D$ 的实际例子。
