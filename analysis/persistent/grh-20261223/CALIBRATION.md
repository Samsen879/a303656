# 同时恢复每个固定模数的主项

## 1. 为什么需要再校准（P-GRH-49 · CONDITIONAL）

[单候选恒等式 (190)](CENTERING.md) 中每个 $M$ 都有一个主项 $J(M)$。单个窗口的这个选择是合法的。不过，把这些主项相加，所得对数权总数偏低。下文给出兼顾全部固定模数的选择。关于固定模数真实分裂误差的唯一零点假设为

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

定义下列乘积，仅过奇素数。乘积收敛性由 $\sum_{n\ge3}(n-1)^{-2}<\infty$。
$$
 c_2=\prod_\ell\left(1-\frac1{(\ell-1)^2}\right),\qquad
 L(M)=2c_2\prod_{\ell\mid M}\frac{\ell-1}{\ell-2},\qquad
 \Delta^\dagger_{M,u,v}=\Theta_{M,u,v}(2M)-L(M)/(uv).
                                                                    \tag{194}
$$
$L(M)$ 在本篇指权，非数域或窗宽。$1.32J(M)<L(M)\le2J(M)$，因为 $c_2>.66$，且 $L(M)/J(M)=2\prod_{\ell\nmid M}(1-(\ell-1)^{-2})$。也可将 (194) 看成同一对数域在
$$
         2M<p\le 2M+2M\,L(M)/J(M)
$$
的计数减其主项。右端至多 $6M$，下一个奇倍数候选 $6M+1$ 没有进入。主项为区间宽度除以 $2uv\varphi(M)$。

令 $\nu^\dagger,\mathscr D_M^\dagger$ 分别是 (189) 及 (190) 用 $L(M)$ 替换 $J(M)$、$\Delta$ 换为 $\Delta^\dagger$ 的结果。(188) 保持原样。两种中心相差完全已知的非负量，对任何非负 $W$ 有
$$
 \mathscr D_M^\dagger(W)=
 \mathscr D_M(W)-
       \left(L(M)/J(M)-1\right)\sum_{D,i,l} W(M,D,i,l)\nu_{M,D,i,l}.
$$

## 2. 有限区间的检验与唯一性

对 $X\ge6$，$m$ 为任意正奇数，$u,v\mid m$，以下星号限定奇数 $m\mid M,\ X<2M+1\le2X$。则
$$
 \left|\sum_M^* L(M)-\frac{X}{2\varphi(m)}\right|
                                          \le10\sqrt X .            \tag{195}
$$
本式本身无 GRH。由于 $J(M)<L(M)/1.32$，即使只问 $m=1$，原单窗主项的合计也恢复不了这一主项。又对 $\log X\ge1000,\ m\le X$，
$$
  \boxed{\qquad \left|\sum_M^*\Delta^\dagger_{M,u,v}\right|
           \le 40(\log X)X^{3/4} +10\sqrt X/(uv).\qquad}             \tag{196}
$$
此处只对指定的 $(m,u,v)$ 的 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 和加 $i$ 后的扩域的 Dedekind zeta 用了上述 GRH，见 [P-GRH-08 (23)](RESOLUTION.md)。**此求和结论无需对所有单候选模数 $M$ 逐个用 GRH。**

### 2.1 证明

置 $b(d)=\mu^2(d)\prod_{\ell\mid d}1/(\ell-2)$，限奇 $d$。写 $M=mn$，
$$
           L(mn)=L(m)\sum_{d\mid n,\ (d,m)=1} b(d).
$$
区间内 $d\mid n$ 的奇数 $n$ 个数与 $X/(4md)$ 差至多 1。当 $d>X/m$ 时根本没有，故差的上界也可取 $\sqrt{X/(md)}$，在 $d\le X/m$ 时这个界仍成立。合计主项
$$
   \frac{XL(m)}{4m}\prod_{\ell\nmid m}\left(1+\frac1{\ell(\ell-2)}\right)
         =\frac X{2\varphi(m)}
$$
来自逐素数消去。误差至多 $L(m)\sqrt{X/m}\prod_\ell(1+1/((\ell-2)\sqrt\ell))$。末乘积对数不超过
$$
 \frac1{\sqrt3}+\frac53\sum_{\substack{n\ge5\\n\ {\rm odd}}} n^{-3/2}
             \le\frac8{3\sqrt3}<\log5 .
$$
用 $c_2<.661$，$\prod_{\ell\mid m}(\ell-1)/(\ell-2)\le(2/\sqrt3)\sqrt m$（除 3 外逐项至多 $\sqrt\ell$）即得 (195)。又 $\sum_M^*\Theta_{M,u,v}(2M)=\Theta_{m,u,v}(X)$，因为给定真实素数只在 $M=(p-1)/2$ 计一次。由 (23) 和 (195) 得 (196)。

### 2.2 这一校准不是用真素数拟合的

若用 $B(M)=c\prod_{\ell\mid M}(1+z_\ell)$，$c>0,z_\ell\ge0,\ \sum z_\ell/\ell<\infty$，要求对每个固定奇数 $m$，
$\lim_{X\to\infty} X^{-1}\sum_M^* B(M)=1/(2\varphi(m))$，则必 $B=L$。事实上同样展开，在除以 $X$ 后奇数倍数计数由 $2/(md)$ 支配，乘上 $\mu^2(d)\prod_{\ell\mid d} z_\ell$ 可求和，故极限为
$$
 \frac c{4m}\prod_{\ell\mid m}(1+z_\ell)
                        \prod_{\ell\nmid m}(1+z_\ell/\ell).
$$
先比 $m=\ell$ 和 1，得 $(1+z_\ell)/(1+z_\ell/\ell)=\ell/(\ell-1)$，即 $z_\ell=1/(\ell-2)$；再代 $m=1$ 得 $c=2c_2$。

## 3. 校准主项的共同阶上界

在 (191) 同一范围，用 $\nu^\dagger$ 时可将 (192) 改成
$$
 \begin{split}
  h_\ell&=\frac{\ell(\ell-1)}{\ell^2-\ell-1},\quad
  S^\dagger(D)=S(D)\prod_{\ell\mid D}h_\ell,\quad
  R^\dagger(D)=R(D)\prod_{\ell\mid D}h_\ell,\\
  \boxed{\ \mathcal B^\dagger(D)=\frac{1.846}{38\log2}
      \left(S^\dagger(D)U(D)+\frac{41R^\dagger(D)}{16\cdot5159}\right).\ }
 \end{split}                                                       \tag{197}
$$
也就是说在任意 $G$ 上，主项的带权和至多 $|t|_G\|T(\mathcal B^\dagger)\|_{\mathcal J,G}$。这个断言仍只用主项中显式的整数比，真阶不必独立。

**证明。** 记 $Z=\sum_{n\ge1,\ n\ {\rm odd}}n^{-2}$，$1.23<Z<1.234$。定义
$$
      P_D=\prod_{\ell\nmid D}\left(1+\frac1{\ell(\ell-2)}\right),\qquad
      Q_D=\prod_{\ell\nmid D}\left(1+\frac1{\ell^2(\ell-2)}\right).
$$
有 $P_D-Q_D\le P_1-Q_1\le1/.66-1.132$，因增添同一素数时较大的积所加的量也较大。把 $L(CD)/L(D)$ 按 $b(d)$ 展开。在 $C$ 的尾部只取与 $D$ 互素的 $d$。则
$$
 \sum_{C\ge x,\ C\ {\rm odd}}\frac{L(CD)}{L(D)C^2}
                             \le Z Q_D\min(1,1/x)\qquad (x>0).
$$
对 $x\le1$ 是等式。对 $x>1$，左边乘 $x$ 如 (193) 用积分，但 $d=1$ 时若首个奇数为 3，用 $3(Z-1)<.702$，首个至少为 5 时用 $1/5+1/2$。故上界为 $.702+Z(P_D-1)\le Z Q_D$。进而
$$
 L(D)G(D) Z Q_D=
  2 Z\prod_\ell\left(1-\frac1{\ell(\ell-1)}\right)S^\dagger(D).
$$
由 $(1-1/(\ell-1)^2)(1+1/(\ell^2(\ell-2)))=1-1/(\ell(\ell-1))$ 得出。前面常数小于 $1.846$。缺阶积的条件均值同 [CENTERING §2.1](CENTERING.md)，故 (197) 成立。

## 4. 检验

本目录运行 `python3 -I -B -S code/calibrated.py`。$c_2$ 的素数乘积取至 10000，分母用 $2^{90}$ 作定点双向舍入，尾乘子在 $1-1/9999$ 与 1 之间，因被删量之和不超过 $\sum_{n\ge10000}n^{-2}$。同样计算 $Q_1$ 下界和 (197) 前面常数的上界，忽略尾部均朝安全方向。两个 $Z$ 的有理端点同 (193)。检验 $X=2^8,2^{11},2^{14},2^{16}$ 中的 21056 个奇数模数和 $m\le83$ 的全部 168 个区间条件，21468 次固定小模数分裂核对通过。$X=65536,m=1$ 时总权区间 $[32766.549,32769.828]$，主项 $32768$。这里只核小窗的 (195) 和分裂恒等式，不把它们当作 (196) 远端的数值证明。二维续算见 [MAIN](MAIN.md)。
