# 两个有理位置的整系数比较

## 1. 只从有理素数、单位根与长度写出的检验（P-GRH-103 续，PROVED）

[JOINTBAND (2828)](JOINTBAND.md) 允许在 (2782) 中改动两个真底数的局部分裂，即使全部规范圆分模数和两个奇根分母共同反演，仍可破坏 (12)。这里寻找在**同一段有限素数位置上**排除这种改动的算术条件。以下 §§1–3 不用 GRH。目标只是检测两个位置在固定底数下的分裂是否相合，不假定分裂位独立。

令 $a=3$ 或 5，$s=(a-1)/2$。取奇数 $m>1,\ (m,a)=1$。取一或两个互异素数 $p>5,\ p\equiv1\bmod m$，每个位置任选 $\mathbb F_p$ 中一个本原 $m$ 次单位根 $w_p$。第一个位置的乘子 $\epsilon_p=1$，第二个若有则为 $-h$，其中 $h\bmod m$ 任意，允许非单位和零。记 $n=\prod p$，$N=n^s$，在
$$
 R=\mathbb Z[z]/(z^m-1),\quad \Delta_m=\sum_{j=0}^{m-1}z^j
$$
中一律取低于 $m$ 次的代表，$V^*=V(z^{-1})$。记 $\omega_p$ 为 $w_p$ 在模 $p^a$ 的 $m$ 次单位根提升。例如任取整数代表，取 $p^{a-1}$ 次幂即可，由二项展开逐次升幂，唯一性由 $p\nmid m$。置
$$
 d(0)=s,\qquad d(b)=\left\lfloor\frac{a(m-b)}m\right\rfloor
                 \quad(1\le b\le m-1).                              \tag{2836}
$$
检验的第一步只规定以下整数条件
$$
 \begin{split}
       &V=\sum_{0\le j<m}v_jz^j,\quad
          \sum v_j=N,\quad \sum jv_j\equiv0\bmod m,\quad
                       \sum v_j^2\le N^2,\\
       &V(\omega_p^b)\equiv0\bmod p^{d(\epsilon_p b)}
                          \quad(0\le b<m,\ \text{每个位置}).
 \end{split}                                                       \tag{2837}
$$
**定理。** (2837) 有且只有一个解，且有 $VV^*=N^2$。令 $\mathcal B_a$ 表示在 (2837) 中**另加**
$$
               V\equiv C=\prod_p\left(1+\frac{p^s-1}m\Delta_m(z^{\epsilon_p})\right)\pmod a .              \tag{2838}
$$
这是整系数同余，因为各 $p\equiv1\bmod m$。所有乘子均为单位时，$C=1+((N-1)/m)\Delta_m$。则
$$
 \boxed{\quad\mathcal B_a\text{ 有解}
 \quad\Longleftrightarrow\quad
        \sum_p\epsilon_p u_p(a)=0\pmod m,\qquad
      w_p^{u_p(x)}=x^{(p-1)/m}\ \text{在 }\mathbb F_p^\times .\quad} \tag{2839}
$$
两位置时即第一处指数为第二处的 $h$ 倍。固定 $h=1$。若 $m=\ell$ 是素数，固定两颗有理素数，允许单位根自由选择，存在一组使 $\mathcal B_a$ 有解，当且仅当两处分裂位相同（同为零或同为非零）。这是因为换 $w_p$ 为 $w_p^h$ 将指数乘 $h^{-1}$，对素数模数的非零类传递。对一般奇数 $m$，同理相当于两处的 $(u_p(a),m)$ 相同，因模 $m$ 的单位到每个约数模数的单位满射。特别对惰性素数，$m\mid M_p$，单位置右边等价于
$m\mid M_p/\operatorname{ord}_p(a^2)$，两位置比对的 gcd 即 $(m,M_p/\operatorname{ord}_p(a^2))$。这里 2 在模 $m$ 下可逆，且 $a^2$ 的阶整除 $M_p$。

## 2. 构造与赋值

### 2.1 长度和常数项

先固定一颗 $p$，写 $u=u_p$。令
$$
 J(z)=\sum_{\substack{x_1,\ldots,x_a\in\mathbb F_p^\times\\
                         x_1+\cdots+x_a=1}}
              z^{u(x_1)+\cdots+u(x_a)},\quad
 Y_p=J-\frac{J(1)-p^s}m\,\Delta_m .                                 \tag{2840}
$$
总和为 1 的 $k$ 元组数 $T_k$ 满足 $T_1=1,\ T_k=(p-1)^{k-1}-T_{k-1}$，故 $J(1)=((p-1)^a+1)/p\equiv1\bmod m$。于是 $Y_p$ 整系数且 $Y_p(1)=p^s$。$\sum_{x\ne0}u(x)\equiv0\bmod m$，因每类出现 $(p-1)/m$ 次而 $m$ 奇。固定第一坐标为 $x\ne0$ 后，余下的个数在 $x\ne1$ 时相同，在 $x=1$ 时该坐标 $u(1)=0$。各坐标同理，再用 $\sum j\equiv0\bmod m$，故 $Y_p'(1)\equiv0\bmod m$。导数取模 $m$ 与代表无关。

令 $\xi$ 为本原 $m$ 次单位根，$\psi(x)=\zeta_p^x$，$G_b=\sum_{x\ne0}\xi^{bu(x)}\psi(x)$。对 $0<b<m$ 有
$$
                  G_b^a=Y_p(\xi^b)G_{ab}.
$$
按 $a$ 个变量的和分组，非零和等比缩放，和为零的项因 $\xi^{ab u}$ 非平凡而消失，故成立。$|G_b|^2=p$，把展开后的两变量取商为 $y$，内和为 $p-1$ 或 $-1$，分别对应 $y=1$ 或 $y\ne1$。$G_{ab}$ 同理。所以 $Y_pY_p^*=p^{2s}$ 在每个 $m$ 次单位根上成立，包括 1，由根数界得环恒等式。最后把 (2840) 的 $a$ 个坐标循环轮换，模素数 $a$ 只留各坐标同为 $1/a$ 的一项。用 $a\nmid m$ 算常数，得
$$
                 Y_p\equiv z^{-a u_p(a)}
                          +\frac{p^s-1}m\Delta_m\pmod a .
$$
这是归一化时必须保留的常数修正。

### 2.2 模 $p^a$ 的同余

为避免使用外部 Stickelberger 定理，直接把上面的 Gauss 和等式放在
$C=(\mathbb Z/p^a)[T]/(\Phi_p(T))$ 中，以 $T$ 代 $\zeta_p$、$\omega_p$ 代 $\xi$。所需的角色正交仍成立，非平凡单位根与 1 的差模 $p$ 非零。置 $\pi=T-1$，有 $\pi^{p-1}=-p(1+\pi B)$，$B\in C$，所以 $\pi$ 幂零，括号为单位。$C$ 在系数环上自由，模 $\pi$ 即 $\mathbb F_p$。因 $p^{a-1}\pi^{p-2}\ne0$，$\pi$ 的幂零指数恰为 $a(p-1)$，每个非零元可写成唯一幂次的 $\pi$ 乘一个单位。

在 $G_b$ 中按 $(1+\pi)^x$ 展开，$0<b<m$。$\pi^k$ 的系数模 $p$ 为
$$
     \sum_{x=1}^{p-1}x^{b(p-1)/m}\binom{x}{k}.
$$
在 $k<(m-b)(p-1)/m$ 时为零，等号处为 $-1/k!$，用有限域各幂次之和即得。此前的系数都被 $p$ 整除，故 $\pi$ 的恰好幂次为 $(m-b)(p-1)/m$。$G_b^a$ 的幂次仍严格小于 $a(p-1)$。再减去 $G_{ab}$ 的幂次并除以 $p-1$，得到 $Y_p(\omega_p^b)$ 的恰好 $p$ 次数为 $d(b)$，因为 $ab\not\equiv0\bmod m$。$b=0$ 由总和给出。

## 3. 唯一性与两个位置

在 (2836) 中下标总是用最小非负代表。取 $Y=\prod_pY_p(z^{\epsilon_p})$，由 §2 满足 (2837)，且 $YY^*=N^2$。若 $V$ 也满足，则 $VY^*$ 在每个 $\omega_p^b$ 上被 $p^{2s}$ 整除，因为 $d(\epsilon_p b)+d(-\epsilon_p b)=2s$，包括 $\epsilon_p b=0$。Vandermonde 行列式是单位，故每个系数都被 $p^{2s}$ 整除，对各 $p$ 合起来得 $W=VY^*/N^2\in R$。此时 $V=WY$，比较 $VV^*$ 的常数系数有 $\sum_j W_j^2\le1$。由 $W(1)=1$，只可能是一个单项 $z^j$。导数同余给 $jN=0\bmod m$，所以 $j=0$。这也说明只需一个长度上界，不必在 (2837) 另行要求各移位内积等于零。

在 §2.1 的模 $a$ 式中相乘，注意 $\Delta_m(z^{\epsilon_p})$ 在 $\epsilon_p$ 非单位时不必等于 $\Delta_m$。由 $z^{\epsilon_p}\Delta_m(z^{\epsilon_p})=\Delta_m(z^{\epsilon_p})$ 可把单项提出，得到
$V\equiv z^{-a\sum_p\epsilon_p u_p(a)} C\bmod a$。每个括号在 $R/aR$ 中可逆，其逆为 $1-(p^s-1)\Delta_m(z^{\epsilon_p})/(mp^s)$，因为相应的和的平方为自身的 $m$ 倍。消去修正项，再用不同幂次的基向量不同，即证 (2839)。

## 4. 元素阶不变性可以只要求两处之间的蕴涵（P-GRH-142 续，CONDITIONAL）

> 取奇素数 $\ell$、正整数 $e$、$m=\ell^e$ 和 $a\in\{3,5\}$，$\ell\ne a$。令 $\zeta_m=\exp(2\pi i/m)$，根取正实。数域 $\mathbb Q(\zeta_m)$、$\mathbb Q(i,\zeta_m)$ 和 $\mathbb Q(\zeta_m,(a^2)^{1/\ell})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

只需 P212 中列出的三个域。以下的形式点列是一项另外的检验，无须假设为任何 zeta 函数的零点。置
$$
 L=\max\{10,\log m\},\quad
 Y=2^{\max\{38,\lceil\lg((1024\varphi(m)L)^2)\rceil\}},\qquad
 \mathcal R=\{r\in(Y/2,2Y):r\text{ 惰性素数},\ r\equiv1\bmod m\}.
                                                                    \tag{2841}
$$
在含 $\mathcal R$ 的任意惰性素数集 $\mathcal P$ 上逐颗选根 $w_p$（一律 $p>5,\ p\equiv1\bmod m$）。一列局部底数表给出 $\tilde u_p\bmod m$，对应真值是 $u_p(a)$。只作下列两种检验。

1. 对 $E=\mathbb Q(\zeta_m,(a^2)^{1/\ell})$，该表通过 [THINBAND (2785)](THINBAND.md) 的显式公式，支撑允许到 $\log(4Y)$，取相同次数和判别式。实际只需有非负重数的实纵坐标、非负素数幂系数，并在 $r\in\mathcal R,\ \ell\mid\tilde u_r$ 时该列的一次系数为 $[E:\mathbb Q]\log r$。不用其它分母、反演、共同点列或高度计数。
2. 对 $p\in\mathcal P,\ r\in\mathcal R,\ p\ne r$，取两位置 $p,r$，第二乘子 $-h$，每个 $h\bmod m$ 要求
$$
           \mathcal B_a\text{ 有解}\quad\Longrightarrow\quad
                           \tilde u_p=h\tilde u_r\pmod m .           \tag{2842}
$$
   这里不另加单位置检验，$h=0$ 时蕴涵的左端已等于第一位置的单项检验。不要求逆向蕴涵。真表自动通过，第一项用上述第三域的 GRH 和 [TRACEFIT (355)](TRACEFIT.md)，第二项只用 (2839)。

**定理。** 存在同一个单位 $\lambda\bmod m$，使所有 $p\in\mathcal P$ 均有 $\tilde u_p=\lambda u_p(a)$。特别地，对 $0\le i\le e$ 的全部 $\ell^i$，两表的单轴分裂检验相同。两轴各自处理时单位未必相同，不由此识别混合方向。

### 4.1 辅助素数的显式计数

用 [ATOMS (201)](ATOMS.md) 的 $\psi(y)=(1-|\lg y|)_+$。对真列或上述第一项的任意一列，写 $v_r$ 为相应指数。则
$$
       \sum_{\substack{r\in\mathcal R\\\ell\nmid v_r}}
                         \psi(r/Y)\log r>.015\,Y/\varphi(m).        \tag{2843}
$$
先用前两个圆分域的 GRH 于 (201) 的 $(m,1,1)$，得不加 $\ell\nmid v_r$ 时左边至少 $.36Y/\varphi(m)-3L\sqrt Y$。$m<Y$ 因 $\varphi(m)\ge2m/3$。

上界坏的部分。置 $H=\log 2,\ k(x)=(1-|x|/H)_+,\ t=\log Y$，令
$$
        g(x)=k(x)+\tfrac12(k(x-t)+k(x+t)).
$$
Fourier 变换为 $\widehat k(y)(1+\cos ty)\ge0$。支撑在 $[-\log(2Y),\log(2Y)]$。用 [BANDMASS §1](BANDMASS.md) 同样的六重卷积再取限，所需的平滑半径小于 $H$。使用第一项，真表处只用第三域的 GRH。写 $d=\ell\varphi(m)$，由 [FLATHEIGHT (2313)](FLATHEIGHT.md) 有 $A/d\le\log(15d)\le2L+2.71$。Gamma 上界为 $3+8/(\pi H)<7$，用 $g(0)=1,\ \widehat g(y)\le8/(Hy^2)$ 和 $P(y)\le3+\log^+|y|$。极点项在除以次数前为
$$
   2\int g(x)\cosh(x/2)dx
    =\frac{4(\sqrt2+1/\sqrt2-2)}H
      \sqrt Y(1+Y^{-1/2})^2<.702\sqrt Y.
$$
而两倍素数和除以次数后，坏的一次项的权为 $\psi(r/Y)\log r/\sqrt r$。保留这些项得
$$
    \sum_{\substack{r\in\mathcal R\\\ell\mid v_r}}\psi(r/Y)\log r
      \le\sqrt{2Y}\left(4L+.702\sqrt Y/d\right)
      \le 6L\sqrt Y+1.415\cdot .702\,Y/(\ell\varphi(m)).
$$
故取 $\ell=3$ 的最坏常数仍有
$.36-1.415\cdot .702/3-9/1024>.015$，得到 (2843)。无需假定真列与受检列的好位置有交集。

### 4.2 传递与对两窗例子的应用

取 $r\in\mathcal R$ 使 $u_r(a)$ 是单位，由 (2843) 存在。对任意 $p\ne r$，取 $h=u_p(a)/u_r(a)$，由 (2839)、(2842) 得
$\tilde u_p=(\tilde u_r/u_r(a))u_p(a)$。$p=r$ 本来就满足。再对受检列用 (2843)，至少一处 $\tilde u$ 是单位，所以共同倍数为单位。这证明定理。一旦真表给定，第二项每对只需真值相等的那种乘子，第一项只需上述一个非负核的上界。

应用于 [JOINTBAND §1](JOINTBAND.md) 的两窗构造。真表举例的全部 GRH 仍按该文，额外计数仅用本节列明三域，取 $m=\ell\in\Delta_i$。由 $X_i^{.445}<\ell\le(1+10^{-6})X_i^{.445}$，$V_i=\log X_i,\ j_i\ge2^{2^{2000}}$，有
$$
           2Y\le 4(1024\ell\log\ell)^2<X_i^{.891}<X_i .             \tag{2844}
$$
第二个不等式例如用 $2^{23}V_i^2<\exp(.001V_i)$。(2784) 给出的支撑包含 $\log(4Y)$，第一项已通过。在面板 $E_i$ 的每个 $p$，取所删去的 $\ell$，两轴原指数均非零而新指数为零，见 [JOINTTRACE §§2、4](JOINTTRACE.md)。由定理每轴必违反第二项。更精确地，任何 $r\in\mathcal R$ 使 $\tilde u_r\ne0$ 且 $u_r(a)\ne0$，都给出与该 $p$ 的直接矛盾。在此例中 (2843) 的真列好位置全都适用，因面板外只把各阶变成其倍数，$r$ 也不在另一个面板。故每轴检出的不同辅助位置数大于 $.015Y/(\varphi(\ell)\log(2Y))$。整个比较只用到小于 $2X_i$ 的两个有理素数位置。

这给出了区别真表与 (2828) 的必要条件。检验的左端完全由两个有理位置、根和整数约束给出。**仍未控制**对不同 $m$ 有多少 $p$ 能在两轴同时落到零类。特别不把“可排除已知构造”换成“(2809) 成立”。

## 5. 适用范围和核验

文献核查检索了本地的 Stickelberger、Eisenstein reciprocity、Jacobi 和与群环相关条目，见 [SELECTOR §1.1](SELECTOR.md) 和 [RAYTRACE](RAYTRACE.md)。外部原文未核，均为 **UNVERIFIED**。§§1–3 给出直接证明，不需要互反律或任何外部引理。这里不处理与底数不互素的 $m$。(2842) 允许 $h=0$，这时它退化为第一处的单项检验，在 (2844) 的应用中所用 $h$ 都非零。

~~~sh
python3 -I -B -S code/pairray.py | cmp - code/receipts/pairray.txt
~~~

从 3、5、7、9、11、13、15、17、19、21、23、25、27、31、35、49、77、91 取 $m$，各轴跳过 $a\mid m$。每组取 5000 以内的前至多 12 颗相应惰性素数。按末坐标递推 $J$，在 $p<25$、至多三元时另作直接枚举。288 个单位置中 16 个分裂。两位置使用 $h=0,1,2$ 及 $m$ 的最小素因子（去重），4850 组中 364 组 (2838) 成立。共核 221224 个赋值，逐组核积、长度、导数和 (2839)，包括 $h$ 非单位。另以有理界核 (2843) 的极点和最小余量。无限部分由证明给出。
