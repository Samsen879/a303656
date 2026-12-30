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
