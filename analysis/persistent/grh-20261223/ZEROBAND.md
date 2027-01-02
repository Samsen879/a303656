# 高度趋于零时共同指标的分裂总量

## 1. 两份低零点表和一个带权误差（P-GRH-60 续，CONDITIONAL）

> 对每个正奇数 $d$，取 $\zeta_d=\exp(2\pi i/d)$ 和正实根。数域 $\mathbb Q(\zeta_d,9^{1/d},25^{1/d})$ 及 $\mathbb Q(i,\zeta_d,9^{1/d},25^{1/d})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本节只用两族 $(d,d,d)$，不用其它分母或更大的圆分域。以下 $d$ 总为正奇数，
$$
 L=\ln d\ge L_*=65536,\qquad \lambda=\ln L,\qquad
 E=K_{d,d,d},\quad E'=E(i),\quad n=d^2\varphi(d) .
$$
这里 $K_{d,d,d}$ 是开头的第一域。$[E:\mathbb Q]=n,\ [E':\mathbb Q]=2n$。对每个 $d$ 各选一次
$$
 0\le t_d\le .4,\qquad k=\left\lceil(t_dL+80\lambda)/\ln2\right\rceil,
       \qquad 8k/L\le R_d\le4.8 .                                    \tag{4040}
$$
设 $U_a=\mathbf1_{[-a,a]}/(2a)$，星号表示卷积，$\operatorname{sinc}(x)=\sin(x)/x$，在 0 取 1。用核
$$
 \begin{aligned}
 w(x)&=\mathbf1_{[-3L/4,3L/4]}* U_{L/(4k)}^{*k}(x),\\
 H(y)&=\tfrac32 L\operatorname{sinc}(3Ly/4)
        \cos(4Ly)\operatorname{sinc}(Ly/(4k))^k .
 \end{aligned}                                                        \tag{4041}
$$
$0\le w\le1$，$|x|\le L/2$ 时等于 1，$|x|\ge L$ 时等于 0。写 $\sum_F^R$ 表示 $\zeta_F$ 的全部非平凡零点 $1/2+i\gamma$，$|\gamma|\le R$，包含两侧与中心，计重数。定义
$$
 \begin{aligned}
 Z_d&=\frac1n\left(\frac12\sum_{E'}^{R_d}H(\gamma)
                              -\sum_E^{R_d}H(\gamma)\right),\\
 A_d&=\sum_{\substack{p>5,\ p\equiv3\bmod4\\d\mid C_p}}
              \frac{\ln p}{\sqrt p}w(\ln p-4L),\qquad
 B_d=\frac{\exp(t_dL)}{dL} .
 \end{aligned}                                                        \tag{4042}
$$
$C_p$ 同 [REPORT §3.1.1](REPORT.md)，$p$ 为真素数。则
$$
 \boxed{\quad
      \sum_d B_d |A_d-Z_d|< 2^{-1220} .\quad}                          \tag{4043}
$$
用 $[Z_d]_+=\max(0,Z_d)$ 替换 $Z_d$ 仍成立。求和在外面，先逐 $d$ 取绝对值。**两个域的零点项则须先按符号合并**。

特别地，$t_d=4/\lambda$ 时可取 $R_d=49/\lambda$，$t_d=0$ 时可取 $R_d=925\lambda/L$。一般 $t_d\to0$ 时最低可选的 $R_d$ 也趋零。绝对高度不随 $d$ 增大的 $t_d=.4$ 版本在 §3 给更宽的适用带。三个例子都在高度外使用了 GRH。零点需要的位数和个数并未因此得到实用上界。

**与已有公式的关系。** 已查 [TRACEFIT §1](TRACEFIT.md)、[FLATHEIGHT §§1–4](FLATHEIGHT.md)、[SPHERE §§1–3](SPHERE.md)、[LINEARSPECTRUM §2](LINEARSPECTRUM.md)、[THINREAD §§1–2](THINREAD.md)。这里固定 $d$ 的两个域，一次读整个 $[d^3,d^5]$，用较宽的区间换取趋于零的高度。它不逐位置恢复单颗的阶。证明直接用 (355) 和 (6)，没有外部未核实的零点密度输入。

## 2. 取差时极点和素数幂都要处理

### 2.1 截掉高处的零点

令 $g(x)=\tfrac12(w(x-4L)+w(x+4L))$。这给 $g(0)=0$，$g$ 为偶函数，至少 $C^4$（每次均匀平滑的导数是上次的两个平移之差除以全宽），$\widehat g(y)=H(y)$。两个域均全虚。用开头两族 $(d,d,d)$ 的 GRH，分别在 [SPLIT (6)](SPLIT.md) 取 $s=3/2$，实部给
$$
 \frac1{[F:\mathbb Q]}\sum_{F}\frac1{1+\gamma^2}
 \le 3+\frac12(3L+\ln30)<2L,\qquad F=E,E'.                           \tag{4044}
$$
这里无高度截断。确实 $\ln\operatorname{rd}(F)\le\ln(30d^3)$，$\zeta'_F/\zeta_F(3/2)\le0$，且 $\Psi(3/2)=2-\gamma_{\rm E}-2\ln2<\ln(2\pi)$。两极点的对数导数和 $8/3<3$。没有预设单零点。

当 $|y|>R_d$，有
$$
 (1+y^2)|H(y)|\le\tfrac32 L(1+R_d^2)2^{-k}<\tfrac{75}2 L\,2^{-k}.
$$
用 $(4k/(L|y|))^k$ 和 $(1+y^2)|y|^{-k}$ 的单调性即可。故 (4042) 第一行截掉部分的绝对值最多
$$
      150 L^2\,2^{-k}\le 150 L^2\exp(-t_dL)L^{-80}.                  \tag{4045}
$$
$8k/L\le8[(.4+80\lambda/L)/\ln2+1/L]<4.8$。当 $t_d=4/\lambda$，由 $(6\ln2-4)L/\lambda^2>80$ 得 $k\le6L/\lambda+1$，于是 $8k/L\le49/\lambda<4.8$。当 $t_d=0$ 用 $8(80/\ln2+1/\lambda)<925$。这些比较从 $L_*$ 起由单调性成立。

### 2.2 一次素数与完整 Euler 项

在 [TRACEFIT (355)](TRACEFIT.md) 中用 (4041) 的 $g$，两式先除以各自次数，按 $E'$ 减 $E$ 取差。两族 $(d,d,d)$ 的 GRH 确保纵坐标均为实数。Gamma 项相消，两个判别式项均为零。令 $Z_d^\infty$ 为 (4042) 的完整高度求和。由 $g$ 偶且两个波峰支撑不交，
$$
 Z_d^\infty =
 -\frac1n\int_\mathbb R g(x)\cosh(x/2)\,dx
 +\sum_{\ell^a}
    \left(\frac{c_E(\ell^a)}n-\frac{c_{E'}(\ell^a)}{2n}\right)
       \frac{w(\ln(\ell^a)-4L)}{\ell^{a/2}} .                         \tag{4046}
$$
$\ell$ 遍历有理素数，$a\ge1$。$c_F$ 为 $-\zeta'_F/\zeta_F$ 的 Dirichlet 系数。对 $\ell\nmid30d$，归一化系数各为 0 或 $\ln\ell$。只有 $\ell^a\equiv3\bmod4$、$\ell^a\equiv1\bmod d$ 且 9、25 均为 $\mathbb F_{\ell^a}$ 中的 $d$ 次幂时，差才为 $\ln\ell$，其余为零。见基线 P98 (Z1) 及 [EXACTSIEVE (1566)](EXACTSIEVE.md)。$a=1$ 时此条件正好给 $d\mid C_\ell$ 的惰性素数，因为 $d$ 奇，两轴的阶都是 $M$ 的因子。

其余三类项分开估计。

* 极点项的绝对值不超过 $(3L/2)d^{5/2}/n\le2L^2 e^{-L/2}$，用 $\int g=3L/2$ 及 [RESIDUALPRICE §2](RESIDUALPRICE.md) 的 $d/\varphi(d)\le1.36(1+L/2)<L$。
* 对每个 $\ell\mid30d$，每幂的归一化系数绝对值均不超过 $\ln\ell$，见 [FLATHEIGHT (2315)](FLATHEIGHT.md)。素数个数小于 $2L$，每颗至多 $5L/\ln\ell$ 幂，支撑内 $\ell^{a/2}\ge d^{3/2}$。费用至多 $20L^2e^{-3L/2}$。
* 其它高幂都满足 $a\ge3$，这里奇偶性不可省去。由 $\ell^a\ge d^3$，
$$
 \sum\frac{\ln\ell}{\ell^{a/2}}
 \le e^{-.45L}\sum_{\ell}\sum_{a\ge3}
                  \frac{\ln\ell}{\ell^{.35a}}
 \le 5 e^{-.45L}\sum_{m\ge2}\frac{\ln m}{m^{1.05}}
 <2400e^{-.45L}.
$$
  确实 $2^{7/20}>5/4$。末和由从 1 起的积分 $20^2$ 加被积函数最大值 $<1$ 控制，按峰值左右的单调性即可。

所以 $|A_d-Z_d^\infty|<24L^2 e^{-.45L}$。$L\ge L_*$ 时 $.05L>80\lambda$，结合 (4045) 得
$$
  B_d\,|A_d-Z_d|<\frac{174}{dL^{79}},\qquad
  174\left(\frac1{L_*}+\frac1{78}\right)L_*^{-78}<2^{-1220}.          \tag{4047}
$$
第二式的左边已覆盖所有整数的和，按第一项加积分即证 (4043)。

## 3. 对原 (3900) 的具体含义（P-GRH-126 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

本节保留 [REPORT §§2–4](REPORT.md) 中 (3900) 的计划、同一份历史、全体目标、$F_0,F_1,K,L_j$、$G_0$ 和全部域清单，连同 [FULLMASS §1](FULLMASS.md) 的实际调用。新增的用域只在 §§1–2。对各个 $d$ 取一个数 $0\le b_d\le1$，定义
$$
 \begin{split}
 U_p&=[\max(F_0,F_1)-L_j(C)]_+,\\
 \Delta_p&=\frac{3M\ln p}{5K\sqrt p}
        \sum_{\substack{d\mid C\\\ln d\ge L_*}}
              b_d B_d\, w_d(\ln p-4\ln d),\\
 \Xi&=\sum_d b_d B_d[Z_d]_+ .
 \end{split}                                                        \tag{4048}
$$
$w_d=w$ 依 $d$ 的参数而定。允许选取任一固定组 $(b_d,t_d,R_d)$，全部非负和按有限部分和的上确界定义。则下面**一个**未证算术输入足以在该 GRH 下得到 (12)、(N)、LP，再加 A2、V 得零密度。
$$
 \boxed{\qquad
   \sqrt{G_0}
    +5\sum_{p>2^{256}}\frac K M[U_p-\Delta_p]_+
    +3\Xi
        \le .101611277229 .\qquad}                                   \tag{4049}
$$
确实，(4048) 每项按 (4042) 归一化，故
$$
     5\sum_{p>2^{256}}\frac K M \Delta_p
        =3\sum_d b_d B_d A_d \le 3\Xi+3\cdot 2^{-1220}.
$$
所有非零核都在 $p>d^3>2^{256}$。按正项换序，不需要先证明两项收敛。对 (4049) 成立的情形，右侧有限。$U_p\le [U_p-\Delta_p]_++\Delta_p$，多出的 $3\cdot 2^{-1220}$ 由 REPORT §4.1 两次扣除后仍有的 $181771\cdot10^{-18}$ 支付。上述余量用于直接回到 (12)，不声称 (4049) 严格蕴涵 (3900) 原比较数。

### 3.1 何时不再需要看近四次根的逐颗真阶

以下取 $b_d=1$。若有一个 $d\mid C_p$ 满足
$$
 \ln d=L\ge65536,\qquad d^{7/2}\le p\le d^{9/2},\qquad
            K d U_p\le \exp(t_d L)\sqrt p,                           \tag{4050}
$$
则 (4049) 的该颗正部为零。因为 $w=1$，$3(M/p)\ln p/(5L)\ge(3/5)(49/100)(7/2)>1$。特别地，若只要求 $\Delta_p\ge C_p$，最后条件只须对 $U_p=C_p$ 检查。这也把非零项不大于 $C_p$ 的情形算入。对较大的非零项仍须对实际 $U_p$ 收费。

令 $d=C_p$。若 $d^{7/2}\le p\le d^{9/2}$，有 $D=M/d<d^{7/2}$。设 $a=\omega(D)$ 计不同素因子。由于 $D$ 奇，有 $D\ge2^a a!$，$\ln D\ge a(\ln(2a)-1)$（$a=0$ 单列）。而 $a\ge4L/\lambda$ 时
$$
 a(\ln(2a)-1)\ge
    4L\left(1-\frac{\ln(\lambda/8)+1}{\lambda}\right)>3.5L.
$$
最后一式从 $\lambda=11$ 起单调增加（除去 $L$ 因子），端点系数 $>3.5205$。故
$$
          K\le I(D)\le 2^{\omega(D)}
                    \le \exp(4(\ln2)L/\lambda).                     \tag{4051}
$$
$K\le I(D)$ 在 $q\le31$ 时也成立。没有对 $\omega(D)$ 作正态或均值假设。由此有如下两种**无需再检查两轴就能支付零目标**的范围，按 $C_p$ 判定。

* 取 $t_d=4/\lambda,\ R_d=49/\lambda$。若 $L=\ln C_p\ge65536$，
$$
           p^{2/9}\le C_p\le p^{1/4+1/(8\lambda)},                    \tag{4052}
$$
  则 $\Delta_p\ge C_p$。确实 $\ln p/L\ge4/(1+1/(2\lambda))\ge7/2$，且 $2L-\frac12\ln p\le L/\lambda$。用 $1+4\ln2<4$ 即得。这一高度在 $L\ge2^{71}$ 已小于 1。$C_p<p^{2/9}$ 而 $L\ge L_*$ 时，已有 $C_p\le X^{.2341}$，因为 $j=\lfloor\lg p\rfloor\ge65536$，$(2/9)(j+1)<.2341j$。该部分的零型原来就在已付段或 $L_j$ 中。
* 取 $t_d=.4,\ R_d=4.8$。当 $\lambda\ge20$，可在
$$
                       p^{2/9}\le C_p\le p^{2/7}                     \tag{4053}
$$
  令 $\Delta_p\ge C_p$，因为 $2L-\frac12\ln p\le L/4$，$1/4+4\ln2/20<.4$。对两个区间，若想完全消去该颗，$F_1\le C_p$ 已足够。例如 $9.261P^2\le M C_p^3$ 时就成立。这里 $P$ 是 REPORT 中两轴指标的乘积。

**限制。** (4052) 和 (4053) 都将正部转成 $3\Xi$，并未无条件从原账抹去。$b_d=0$ 则退回 (3900)。按 (4044) 单独取绝对值只给 $|Z_d|\le6L^2$，代入 $\sum_d B_d[Z_d]_+$ 的上界在 $b_d=1$ 时发散。由 (4043) 确知 $Z_d$ 的负部总量极小，这也不控制正部。故这个归约已隔离一种跨域的零点比较，没有证明 GRH 单独蕴涵它或逻辑上不能蕴涵它。

## 4. 重放与小参数检验

~~~sh
python3 -I -B -S code/zeroband.py | cmp - code/receipts/zeroband.txt
~~~

[脚本](code/zeroband.py) 对 (4040)、(4044)–(4047)、(4050)–(4053) 的常数使用分数与 [moments.py](code/moments.py) 的对数区间。端点 $(6\ln2-4)L/\lambda^2>84.657746$。$L=65536$ 时取最小可用高度，对 $t_d=0,4/\lambda,.4$ 分别向上舍入到 $.156372071,4.319091797,4.772949219$。用立方体中坐标和的体积核对 $w$ 在 405 组有理点的值。具体地，$k$ 个 $[0,1]$ 均匀和的分布函数为 $\sum_{j=0}^k(-1)^j\binom{k}j(x-j)_+^k/k!$，由平移超出单位边长的坐标后容斥得到。

[收据](code/receipts/zeroband.txt) 在奇数 $3\le d\le23$，逐一核对支撑内与 $30d$ 互素、$\ell^a\equiv1\bmod d$ 的 73956 个素数幂。按单轴幂同余算两列，再用 fibrekit 的阶独立核差值。其中 337 个高幂，有 6 个对差值有贡献。110 个一次素数贡献中，35 个在 $w=1$ 的区间。此处用的是 Euler 系数和权函数检验，没有数值代入真低零点，也未核实 (4049) 左边。
