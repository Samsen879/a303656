# 让两位置比较也覆盖 3 与 5 的分歧幂

## 1. 固定底数的逐层检验（P-GRH-103 续，PROVED）

[PAIRRAY (2839)](PAIRRAY.md) 的坐标轮换在 $a\mid m$ 时不能除以 $a$。这里处理剩下的素数幂，保留同样大小的整数长度条件。以下 §§1–4 不需要零点假设。

取 $a\in\{3,5\},\ m=a^k,\ k\ge1,\ c=8-a,\ d=\varphi(m)$。一或两处有理素数 $p>5,\ p\equiv1\bmod m$，各取本原根 $w_p$（指阶恰为 $m$），两处须互异。第一处乘子 $\epsilon_p=1$，第二处若有则为 $-h$，$h\bmod m$ 任意。仍记 $w_p^{u_p(x)}=x^{(p-1)/m}\bmod p$。仅考察固定整数 3 和 5。

先在 [PAIRRAY (2836)–(2837)](PAIRRAY.md) 把那里的 $a$ 取为此处的 **$c$**。得到唯一的 $V\in\mathbb Z[z]/(z^m-1)$，长度界为 $\sum_j V_j^2\le(\prod p)^{c-1}$。不另用该文的 (2838)。在 $\mathbb Z[\zeta]$，$\zeta=\zeta_m$，置
$$
        H=\prod_{i=0}^{d-1} V(\zeta^{c^i})^{\,c^{d-1-i}}.              \tag{2876}
$$
可从 1 开始按 $i=0,\ldots,d-1$ 作 $T\gets T^c V(\zeta^{c^i})$，每步只保留所需模数的余数。

**定理。** 对每个整数 $1\le L\le k+1$，
$$
 \boxed{\quad
    Z^m\equiv H\pmod{a^L}\ \text{在 }\mathbb Z[\zeta]\text{ 中有解}
      \quad\Longleftrightarrow\quad
      \sum_p\epsilon_p u_p(a)\equiv0\pmod{a^{L-1}} .
 \quad}                                                               \tag{2877}
$$
这是有限整系数条件，约化多项式为 $\Phi_m(z)=\sum_{i=0}^{a-1} z^{i m/a}$。只需试模 $a$ 的 $Z$，因为 $Z\equiv Z'\bmod a$ 蕴涵 $Z^m\equiv (Z')^m\bmod a^{k+1}$，由二项式归纳。特别 $L=k+1$ 时，把 (2877) 左边代替 (2838) 即补足 $m=3^k$ 对底数 3 与 $m=5^k$ 对底数 5。另一个底数仍能直接用同一 $V$ 的 (2838)。

## 2. 只用有限环的证明

### 2.1 一组单位及其变换

置 $P=\prod p$。先把 $T$ 视为复本原 $P$ 次单位根，$T_p=T^{P/p}$。对每一处写
$$
       G_{p,j}=\sum_{x=1}^{p-1}\zeta^{j u_p(x)} T_p^x .
$$
若 $j\ne0\bmod m$，由 PAIRRAY §2 的恒等式有 $G_{p,j}^c=Y_p(\zeta^j)G_{p,cj}$，此处 $Y_p$ 取该文 $c$ 个坐标的式子。$j$ 不必为单位，因为 $c$ 是模 $m$ 的单位。再由 (2837) 的唯一性有 $V=\prod_p Y_p(z^{\epsilon_p})$。于是将各 $G$ 连乘消去，得到
$$
 \begin{gathered}
    b=\frac{c^d-1}{m},\qquad a\nmid b,\qquad 2\mid b,\\
    H=W^m,\qquad W=
       \prod_{\epsilon_p\not\equiv0}G_{p,\epsilon_p}^{\,b}
       \prod_{\epsilon_p\equiv0}p^{b/2},
       \qquad \sigma W=\zeta^{-b\sum_p\epsilon_pu_p(a)}W,              \tag{2878}
 \end{gathered}
$$
其中 $\sigma$ 固定 $\zeta$，把 $T$ 换成 $T^a$。这里 $v_3(5^2-1)=v_5(3^4-1)=1$，从 $1+a^j t$（$a\nmid t,j\ge1$）升 $a$ 次幂使差的赋值恰增 1，故 $v_a(c^d-1)=k$。$\epsilon_p=0$ 时 $Y_p(1)=p^{(c-1)/2}$，在 (2876) 给 $p^{(c^d-1)/2}$。$\sigma W$ 的式子只需在和中换元 $x\mapsto ax$。每个非平凡 $G$ 乘其共轭为 $p$，故 $W$ 在模 $a$ 的运算中为单位。这些恒等式对每个本原 $T,\zeta$ 都成立，在两首一圆分多项式的整系数商环中也成立，逐次取低次余式用根数界即可。

### 2.2 一个有限局部环

在 $(\mathbb Z/a^{k+1})[T]/(\Phi_P(T))$ 的模 $a$ 约化中，$\Phi_P$ 的各不可约因子都不重复，因为 $a\nmid P$。取任一因子对应的域分量。此分量能提升为一个有单位元的直和因子 $A$。具体地，将选出的模 $a$ 幂等元任意提升为 $x$，当 $x^2-x$ 被 $a^j$ 整除时，以 $x-(x^2-x)/(2x-1)$ 将精度至少加倍，分母平方模 $a$ 为 1。两个幂等元模 $a$ 相同则相等，用 $(x-y)(x+y-1)=0$。所以 $\sigma$ 保持 $A$，因它模 $a$ 是 Frobenius。$A/aA$ 是选定的有限域，$a^k1_A\ne0$（在原首一多项式的自由模中，$1_A$ 的某个系数模 $a$ 非零）。

在 $A[\zeta]=A[Z]/(\Phi_m(Z))$ 置 $\pi=\zeta-1$。有 $\Phi_m(1+X)=X^d\bmod a$，常数为 $a$，故
$$
               \pi^d=-a(1+\pi B),\qquad B\in A[\zeta].
$$
$\pi$ 幂零，括号为单位。幂零指数恰为 $(k+1)d$，因为 $a^k\pi^{d-1}\ne0$，用 $1,\pi,\ldots,\pi^{d-1}$ 的自由基即可。模 $\pi$ 为域，所以每个非零元是一个 $\pi$ 幂乘单位。以下 $\nu$ 为该幂次，零值取 $(k+1)d$，乘积赋值按这个数截断。$\sigma$ 保持赋值。关于纯 $\zeta$ 的系数在此环中判模 $a^L$ 与在 $\mathbb Z[\zeta]$ 中相同，因为 $1_A$ 在自由模中有单位系数。

对 $a^k\nmid j$，有
$$
                       \nu(1-\zeta^j)=a^{v_a(j)}.                     \tag{2879}
$$
用 $0<j<m$ 的代表。先对 $\pi$ 逐次取 $a$ 次幂所对应的 $(1+\pi)^{a^s}-1$，新主项赋值 $a^s$，其余项含 $a$，赋值至少 $d>a^{k-1}$。再升与 $a$ 互素的幂，赋值不变。

### 2.3 必要性

$L=1$ 的右边自动成立。取 $L\ge2$，设右边不成立，则 $v_a(\sum_p\epsilon_p u_p(a))\le L-2$。由 (2878)–(2879) 有 $\nu(\sigma W-W)\le a^{L-2}$。若有解 $Z$，必为单位。$\sigma$ 固定 $Z\zeta^i$，故
$$
       h_*=\max_{0\le i<m}\nu(W-Z\zeta^i)\le a^{L-2}.
$$
取达到最大值的 $i_0$。其它 $i$ 对应的赋值至多 $\min(h_*,a^{v_a(i-i_0)})$，两数不等时由差的赋值知，等时用最大性。于是 $W^m-Z^m$ 的 $m$ 个一次因子的赋值之和至多
$$
 \sum_{s=0}^{L-3}\varphi(a^{k-s})a^s+a^{k-L+2} a^{L-2}
      =(L-2)d+m<Ld.
$$
空和取 0，最后用 $a>2$。这与模 $a^L$ 相等矛盾。

### 2.4 充分性

若右边成立，置 $t=k-L+1$。则 $W^{a^t}$ 由 $\sigma$ 固定。模 $a$ 后在 $(A/aA)[\pi]/(\pi^d)$ 中按 $\pi$ 展开，只含 $a^t$ 的倍数次指数，因它是一个 $a^t$ 次幂。各系数被 Frobenius 固定，故在 $\mathbb F_a$ 内。因此可取一个纯 $\zeta$ 的整系数 $Z$，指数各除以 $a^t$ 并提升系数，使 $Z^{a^t}=W^{a^t}\bmod a$。再升 $a^{L-1}$ 次幂，得 $Z^m=W^m\bmod a^L$，证毕。

## 3. 单位像的准确大小

模 $a^L$ 的单位中，由 $m$ 次幂得到的不同元素共有
$$
        \begin{cases}
           a-1,&L=1,\\
           (a-1)a^{(a-1)a^{L-2}-L},&2\le L\le k+1 .
        \end{cases}                                                  \tag{2880}
$$
这里不作单位或素数位置均匀分布的假设。$L=1$ 时单位的 $m$ 次幂只留非零常数。对 $L\ge2$，仍用 §2.2 的赋值，给纯 $\zeta$ 的单位 $x$ 写 $h=\max_j\nu(x-\zeta^j)$。乘积估计可以准确计算。在距离最近的 $j_0$ 以外，第 $j$ 个因子赋值恰为 $\min(h,a^{v_a(j-j_0)})$，即使两数相等也由 $h$ 的最大性和赋值的三角不等式得到等号。故 $\nu(x^m-1)$ 达到 $Ld$ 等价于
$$
                  h\ge e_L=(a-1)a^{L-2}.
$$
事实上未截断的赋值和在 $a^{L-2}\le h\le a^{L-1}$ 上为 $(L-1)d+a^{k-L+1}h$，且整个和随 $h$ 严格递增。这里包括 $L=k+1$，此时最近的因子是计数末项中唯一的一项。模 $\pi^{e_L}$ 的每个单位都可提升，共 $(a-1)a^{e_L-1}$ 个，而所有 $\zeta^j$ 的像有 $a^{L-1}$ 个，用 (2879)。取商即得 (2880)。

## 4. 核验及对 (2842) 的作用

本地检索了 Stickelberger、Jacobi、分歧和有限环提升的相关条目，见 [PAIRRAY §5](PAIRRAY.md)、[RAYTRACE](RAYTRACE.md)、[SELECTOR §1.1](SELECTOR.md)。外部原文仍为 UNVERIFIED。本篇只使用 (2837) 的已给证明、初等整系数运算和上述有限环论证。

~~~sh
python3 -I -B -S code/ramifiedpair.py | cmp - code/receipts/ramifiedpair.txt
~~~

对 $m=3,5,9$ 分别枚举 $9,625,729$ 个模 $a$ 的输入，每个精度比较 (2880)。每组另选 4000 以内最小的 12 颗合格惰性素数，重算 (2837) 的各项条件。每组单位置 12 次，两位置 $66m$ 次（所有 $h$），分别按每个 $L$ 比较 (2877)。三组合计 2922 次，模 9 的 606 组中末次通过的 $L=1,2,3$ 各为 429、98、79。98 组确实需要第三层才知道未通过完整比较。

**接入 GRH 检验（P-GRH-142 续，CONDITIONAL）。**

> 取 $a\in\{3,5\}$，$k\ge1$ 和 $m=a^k$，令 $\zeta_m=\exp(2\pi i/m)$，根取正实。数域 $\mathbb Q(\zeta_m)$、$\mathbb Q(i,\zeta_m)$ 和 $\mathbb Q(\zeta_m,(a^2)^{1/a})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

在 PAIRRAY §4 原来排除的 $\ell=a$ 处用以上三域，(2842) 的左边换成 (2877) 的 $L=k+1$，则 (2841)–(2843) 及单位倍结论都成立。因为 (2843) 的两族 $(m,1,1)$ 主项与第一族 $(m,a,1)$ 或 $(m,1,a)$ 计数，依次只用 (201)、(2313)、(2785)。奇分母的次数 $a\varphi(m)$ 和根判别式上界在 $a\mid m$ 时仍由 (2313) 给出。原证明用到了 $\ell\ge3$ 和 $\varphi(m)\ge2m/3$，都未变动。原来需要 $\ell\ne a$ 的是 (2839)，其角色现在由 (2877) 承担。没有把两个底数的整系数检验当作互相独立的随机事件。
