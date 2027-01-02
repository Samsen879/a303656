# 长对数区间的完全分裂总质量

## 1. 一份预算同时限制多个二进窗（P-GRH-03 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

这里用第一族的单个域 $E=K_{n,u,v}=\mathbb Q(\zeta_n,9^{1/u},25^{1/v})$，$n\ge3$ 规范（$n$ 奇或 $4\mid n$），$u,v$ 是 $n$ 的正奇因子，无需可比。$d=uv\varphi(n),\ A=\log|\operatorname{disc}E|\le d\log(15d)$，由 [FLATHEIGHT (2313)](FLATHEIGHT.md)。记 $c_E(k)$ 为 $-\zeta'_E/\zeta_E$ 的 Dirichlet 系数，$\log$ 是自然对数。本篇包括 $p\equiv1\bmod4$。

**定理。** 对任意实数 $H\ge1$，
$$
 \boxed{\quad 2\sum_{k\le e^H}\frac{c_E(k)}{d\sqrt k}
                  \left(1-\frac{\log k}{H}\right)
     \le\frac A d+3+\frac2H+
                 \frac{16(\cosh(H/2)-1)}{dH} .\quad}                \tag{2779}
$$
一次项只取未分歧的完全分裂素数仍成立，每颗有 $c_E(p)=d\log p$。各 $k$ 都按同一组零点处理。这允许把多个窗一起约束，不对每窗重复给一次误差。

**证明。** 对任意全虚 Galois 域取 [TRACEFIT (355)](TRACEFIT.md) 的显式公式，这里只用上述 $E$ 的 GRH。取 $g(x)=(1-|x|/H)_+$，则
$$
       h(y)=\int g(x)e^{iyx}dx=2\pi T_H(y)
                    =\frac{2(1-\cos(Hy))}{Hy^2}\ge0.
$$
零点项非负。严谨地，先以 $g$ 卷积 6 个 $[-\epsilon/6,\epsilon/6]$ 的均匀概率密度。所得函数至少为 $C^4$，Fourier 变换为 $h$ 乘 $\operatorname{sinc}^6(\epsilon y/6)$，其中 $\operatorname{sinc}(x)=\sin x/x$、$\operatorname{sinc}(0)=1$。再令 $\epsilon\downarrow0$。右边的素数幂只有有限项，极点积分由紧支撑和一致收敛取限，Gamma 积分由 $|h(y)|\le\min(H,4/(Hy^2))$ 和 (355) 后的
$$
       -5\le P(y)=\Re\Psi(1/2+iy)-\log(2\pi)
                    \le2+\log(2+|y|)
$$
取限。要得 (2779) 的 $3$，改用下面的上界。按 TRACEFIT §1.1 的级数
$$
       P(y)=-\gamma_{\rm E}-\log(2\pi)+
            \sum_{a\ge0}\left(\frac1{a+1}
                             -\frac{a+1/2}{(a+1/2)^2+y^2}\right).
$$
令 $N=\max(1,\lceil|y|\rceil)$。前 $N$ 项不超过 $1+\log N$。其余以 $y^2/(a+1/2)^3$ 为上界，因中点值不超过凸函数在 $[a,a+1]$ 的平均，和至多 $y^2/(2N^2)\le1/2$。用 $N\le 2\max(1,|y|)$，$\gamma_{\rm E}\ge0$，得到
$$
             P(y)\le3+\log^+|y| .
$$
于是 $\int P(y) T_H(y)dy\le3+4/(\pi H)\le3+2/H$。极点项为 $(2/d)\int g(x)\cosh(x/2)dx=16(\cosh(H/2)-1)/(dH)$。代入即证。

## 2. 大素指标的具体规模

对 $V=\log X\ge256$，设 $X^{.445}\le\ell\le2 X^{.445}$ 为素数，取 $a=9,25$。记
$$
       \mathcal P_{\ell,a}(X)=
       \{5<p\le4X:\ p\ \text{素数},\
              \ell\mid p-1,\ a^{(p-1)/\ell}=1\bmod p\}.
$$
分别只用第一族 $(\ell,\ell,1)$ 或 $(\ell,1,\ell)$。有
$$
 \boxed{\quad
   \sum_{p\in\mathcal P_{\ell,a}(X)}\frac{\log p}{\sqrt p}\le1.1V,
       \qquad
   \#(\mathcal P_{\ell,9}(X)\cup\mathcal P_{\ell,25}(X))<10\sqrt X .
       \quad}                                                       \tag{2780}
$$
确实取 $H=7V/4$，$d=\ell(\ell-1)\ge.99X^{.89}$，极点项至多 $8X^{.875}/(Hd)$。由 (2313) 有 $A/d\le.89V+\log60$。故 (2779) 右边小于 $.93V$，每颗权乘 2 后系数至少 $2(1-4(V+1.4)/(7V))>.85$。完全分裂由 [EVENSPECTRUM (2325)](EVENSPECTRUM.md) 的真系数判据。最后每颗 $\log p/\sqrt p>.445 V/(2\sqrt X)$。

**限制。** 允许的 $\ell$ 有许多，(2780) 的常数按每个 $\ell$ 付。直接加总达不到 (2743a)。它将用于检验补充少量局部改动后，支撑能否越过 $p$。

## 3. 只用短支撑即可限制纵坐标的总权

以下是 (355) 的形式推论。允许点列是任意对称、非负、局部有限的重数表，$c_E(k)$ 也可换成非负系数。仅要求仍有相同 $d,A$，且对全部 $C_c^4$ 测试在 $[-100001,100001]$ 内 (355) 成立。若 $L=\log n\ge256,\ 1\le T\le\sqrt n$，则
$$
            \frac1d\sum_y \frac{2T}{T^2+y^2}<4L .                   \tag{2781}
$$
只在对真表推出 (355) 时用篇首的 GRH。对形式表，(355) 是关于点列的显式前提。

**证明。** 取 $b=100000$，
$g(x)=e^{-T|x|}(1-|x|/b)_+$。变换为 $h=w_T*T_b$，$w_T(y)=2T/(T^2+y^2)$。因 $|(\log w_T)'|\le1$，有
$$
 h(y)\ge w_T(y)e^{-.01}
       \int_{-.01}^{.01}T_b(s)ds
   \ge w_T(y)\cdot.99\left(1-\frac4{3000}\right)>.98 w_T(y).
$$
这里用 $T_b(s)\le 2/(\pi b s^2)$。照 §1 作平滑、对非负的素数项舍去，对非负的纵坐标项按有限部分和取限。极点项至多 $8/d$。$h/(2\pi)$ 是两个概率密度的卷积，由 $\log^+|Tv+s|\le\log T+\log^+|v|+\log2+\log^+|s|$ 及
$$
 \int\log^+|v|\frac{dv}{\pi(1+v^2)}\le 2/\pi,\qquad
 \int\log^+|s|\,T_b(s)ds\le4/(\pi b),
$$
Gamma 项至多 $5+\log T$，也给出上述取限的可积控制。合计小于 $3.5L+20$，除以 $.98$ 得 (2781)。

## 4. 检索与核算

查 [SPLIT](SPLIT.md)、[LOGSPLIT](LOGSPLIT.md)、[TRACEFIT §4](TRACEFIT.md)、[EVENSPECTRUM §4.1](EVENSPECTRUM.md) 及已有三角核。这里直接用 (355) 核算，未引用未核原文的外部显式常数。

~~~sh
python3 -I -B -S code/bandmass.py | cmp - code/receipts/bandmass.txt
~~~

对 $n$ 取 3、4、5、7、8、9、12、15、20、21、24、27、35、45、60、105 的所有奇 $u,v\mid n$，$H=8,10,12$，只取 $p\nmid30n$ 的完整素数幂项，右端 $A/d$ 用 $\log(15d)$。有理区间按位长和前 9 位夹住对数，平方根向下取格，极点用 19 个正 Taylor 项下界。215 组三元组共 645 次不等式，最坏比值向上取六位为 $.913953$。在最大 $H$ 的支撑上含重数共 68416 个相符的幂，2741 个为高幂。7477 颗惰性素数的两阶另逐个和 fibrekit 比较。 (2780)、(2781) 的常数也以分数检查。
