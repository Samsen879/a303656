# 一份同时适用于所有低位整数的逐行上界

## 1. 不截支撑的结论（P-GRH-45 续，PROVED）

本篇不使用 GRH。[LOWKERNEL (967)–(968)](LOWKERNEL.md) 对整张表使用一个上端 $X$。这里要给小行按小上端付款，大行仍可任意大。特别是与桥段共用投影时，先分窗再作 Cauchy 会丢失共同约数上的信息。以下给同一个投影向量的逐行平方和界。

令 $q$ 为奇素数，$r,s,d$ 取所有最大素因子小于 $q$ 的正奇数，含 1。记 $I$ 如 (1608)，$c_r=I(r)/r$，$j_*(d)=\sum_{e\mid d}\mu(d/e)e/I(e)>0$ 如 (2536)。对有限支撑实数列 $t=(t_d)$，有
$$
 \boxed{\qquad
       \sum_r \frac{c_r}{\mathcal L_q(r)}
                 \left(\sum_{d\mid r}t_d\right)^2
           \ \le\ \sum_d t_d^2/j_*(d) .
       \qquad}                                                       \tag{2859}
$$
同样，对任意有限支撑实数列 $x=(x_r)$，
$$
       \sum_{r,s}\frac{I([r,s])}{[r,s]}x_rx_s
             \le\sum_r c_r\mathcal L_q(r)x_r^2 .                     \tag{2860}
$$
所有 $\mathcal L_q(r)$ 是显式、有限可算的代数数。取 $V\ge8,\ L=\log V,\ Z=\sqrt{V/L}$。**同时**对所有 $q$ 和所有 $\log r\le V$，有
$$
 \log\mathcal L_q(r)\le B Z .                                        \tag{2861}
$$
可以使用下表全部到达左端的行的最小 $B$。

|$V$ 下限|8|32|128|256|1024|4096|8192|32768|$e^{20}$|$e^{40}$|$e^{80}$|$e^{120}$|$e^{180}$|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|$B$|7.02|6.64|6.01|5.65|5.07|4.67|4.50|4.25|3.964|3.348|3.089|2.997|2.948|

更精确的界见 (2865)。尤其有
$$
       \lim_{V\to\infty}
         \sup_{\substack{q,\ P^+(r)<q\\ \log r\le V}}
                    \frac{\log\mathcal L_q(r)}{\sqrt{V/\log V}}=2\sqrt2 .
                                                                         \tag{2862}
$$
这里是对核的陈述，并未给出真阶或真命中率的下界。

## 2. 局部行和，调和平均

参数 $A$ 取下面两个离散分布的混合，重合时把概率相加，记最终质量为 $\theta_A$。
* 以 $63/64$ 选 $A=2^i(1+b/8)$，$m=8i+b,\ i\ge0,\ 0\le b<8$ 均为整数。条件概率 $32/((m+32)(m+33))$。
* 以 $1/64$ 选 $A=n$，正整数 $n$ 的条件概率为 $1/(n(n+1))$。

两列各自望远镜求和为 1。对奇素数 $\ell<q$ 写 $\rho=\ell^{-1/2},\ h_\ell=\lceil\lg\ell\rceil,\ z=\min(\rho,A/(\ell h_\ell))$，定义
$$
 \begin{split}
 U_{\ell,0}(A)&=1+I(\ell)z/(1-z),\\
 U_{\ell,i}(A)&=\frac1{1-z}+\sum_{k=1}^i(\ell z)^{-k}\qquad(i\ge1),\\
 U_A(q,r)&=\prod_{2<\ell<q}U_{\ell,v_\ell(r)}(A),\qquad
 \mathcal L_q(r)^{-1}=\sum_A\theta_A/U_A(q,r).
 \end{split}                                                         \tag{2863}
$$
$A\ge\sqrt q\lceil\lg q\rceil$ 后各因子都不再改变，可以把各列余量准确合为一项。$q=3$ 时只有 $r=1$，取空积 1。

固定 $A$。按 $x_r\sqrt{c_r}$ 归一，(2860) 左边每个素数处的核为 [LOWKERNEL §2](LOWKERNEL.md) 的 $K_{ih}=\rho^{|i-h|}I(\ell)^{\mathbf1_{\min(i,h)=0<\max(i,h)}/2}$。在该素数使用 $w_0=I(\ell)^{-1/2}$、$w_i=(z/\rho)^i$ 对 $i>0$。则加权行和 $\sum_h K_{ih}w_h/w_i$ 正好是 $U_{\ell,i}$。第零列的额外因子在往下求和时被 $w_0$ 抵消。对两个归一坐标用加权算术几何平均，权取所有素数上的乘积，放大到全部列，得到 (2860) 中先用 $U_A$ 的版本。

由 $\sum_{d\mid(r,s)}j_*(d)=(r,s)/I((r,s))$，
$$
 \sum_d j_*(d)\left(\sum_{r:d\mid r}c_r x_r\right)^2
       =\sum_{r,s}\frac{I([r,s])}{[r,s]}x_rx_s .
$$
因此 $\sum_r c_r x_r\sum_{d\mid r}t_d$ 的平方由 Cauchy 至多为上式乘 $\sum_d t_d^2/j_*(d)$。在任意有限行集取 $x_r=(\sum_{d\mid r}t_d)/U_A(q,r)$，约去公因子，得 (2859) 中先用 $U_A$ 的版本。乘 $\theta_A$ 对全部 $A$ 相加，直接给出 (2859)，无须先对行分组。反向在 (2859) 取 $t_d=j_*(d)\sum_{r:d\mid r}c_r x_r$，用 $c_r\mathcal L_q(r)$ 作一次 Cauchy 即得 (2860)。只要右端有限，(2859) 还可放开 $t$ 的支撑，先固定有限个 $r$ 并保留其全部约数再放大。

## 3. 大行的显式统一界

任取一个 $A$，由 (2863) 可付 $\log(1/\theta_A)+\sum_{\ell<q}\log U_{\ell,v_\ell(r)}(A)$。记 $a=A\log2$。$z=\rho$ 时 $U_{\ell,i}\le(1+\rho)/(1-\rho)$，否则由 $\sum_{k=0}^i x^k\le(1+x)^i$ 得
$$
      U_{\ell,i}\le \frac{1+z}{1-z}
                    \exp\left(i\frac{\log\ell+\log2}{a}\right).       \tag{2864}
$$

当 $L\ge20$，取 $Y=V/L=e^T,\ T=L-\log L\ge17$，$\alpha=\sqrt{VT/2}$，$n=\lceil\alpha/\log 2\rceil$，用第二列 $A=n$，令 $b=a/\alpha$。有 $1\le b\le1+1/T\le\sqrt{9/8}$，$n+1\le V/8$，故对数概率损失至多 $2L$。用 $V\ge\max(2T,128L/(\log 2)^2,32)$ 即可。对 $\ell\le Y^{.9}$，$\sqrt\ell\log(2\ell)\le Y^{.45}(.9T+.694)\le \alpha$，因为 $e^{-T/10}(.9+.694/T)^2<4/9$。故只在 $\ell>Y^{.9}$ 时才需用 (2864) 的指数因子，总对数至多 $c V/a,\ c=1+.694/(.9T)$。

对 $\ell\le Y$ 的首因子分两段。至 $\sqrt Y$ 用 $\log((1+\rho)/(1-\rho))\le3/\sqrt\ell$，对全部奇数 $\ge3$ 用步长 2 积分，合计至多 $3Y^{1/4}$。其上每项至多 $2.02/\sqrt\ell$。用
$$
  1/\log\ell\le T^{-1}(1+2\log(Y/\ell)/T)
                 \qquad(\sqrt Y<\ell\le Y)
$$
和 [基线 EXCESS §3](../n-tail-20261213/EXCESS.md) 的 $\theta(x)\le1.6x$。分部积分给 $\sum_{\ell\le Y}(\log\ell)/\sqrt\ell\le3.2\sqrt Y$，再积一次 $dy/y$ 给带 $\log(Y/\ell)$ 的和至多 $6.4\sqrt Y$。后两和可含 2。

在 $\ell>Y$ 用 $z\le a/(\ell\log\ell)\le1/T^2$。末步由 $9LT^3/16<e^T$，从 $T=17$ 起以 $L/T\le20/17$ 对 $T^4$ 比较。按 [LOWKERNEL (971)](LOWKERNEL.md) 的素数和，使用 $2z/(1-z^2)$ 作对数上界，尾部至多 $2a d/T$，其中 $d=(1+3.11/T)(1+1/T^2)$。综上
$$
 \boxed{\quad
 \frac{\log\mathcal L_q(r)}Z\le
   3e^{-T/4}+\frac{2.02\cdot3.2}T(1+4/T)+\frac{2L}Z+
    \sqrt{\frac{2L}T}\left(\frac{c}{1+1/T}+d(1+1/T)\right).
 \quad}                                                               \tag{2865}
$$
因为 $d\ge c$，$c/b+db$ 在 $b\ge1$ 不减。括号写成 $c+d+(d-c)/T+c/(T(T+1))$，可见各加数随 $T$ 递减，$L/T$ 与 $L/Z$ 也递减。表中大行在所列 $L$ 左端，将 $T$ 向下取整。该界趋于 $2\sqrt2$。反过来，限制 $qr\le e^V$ 时把 (2860) 逐个 $q$ 用于 [LOWKERNEL (966)](LOWKERNEL.md) 的 $b_q$，故 (2862) 的上确界在 $L\ge180$ 时至少为 (968) 所给的 $2\sqrt2(1-16/L)$。这就证明 (2862)。

## 4. 中间范围与有理证书

令 $N=2^{16},\ t=\log N$。为改进 (971) 在这个下限的误差，直接把 $A_0(N)=\sum_{\ell\le N}\log\ell/\ell$ 算至下界，$\ell$ 含 2。另算所有高次幂下界
$$
  A_0(N)-t\ge-1.330,\qquad
   \sum_{k\ge2,\ell^k\le N}\log\ell\,(1/\ell^k-1/N)\ge .746 .
$$
对整数 $n\ge N$，在 $\log n!$ 中素数一阶取 $n A_0(n)-\theta(n)$ 为下界，高阶仅保留 $\ell^k\le N$ 的项，用 $\lfloor n/\ell^k\rfloor/n\ge1/\ell^k-1/N$。由 $\log n!\le n\log n-n+1+\log n$、$(1+\log n)/n\le .0002$ 和 $\theta(n)\le1.6 n$，对实 $x\ge N$ 取 $n=\lfloor x\rfloor$ 得
$$
     A_0(x)-\log x-(A_0(N)-\log N)<1.185,\qquad
     \sum_{\ell>N}\frac1{\ell\log\ell}\le\frac1t+\frac{1.185}{t^2}.   \tag{2866}
$$
后一条按 $dA_0(x)/(\log x)^2$ 分部求和，误差只需上界。

每个 $m=8,\ldots,144$ 用第一列参数，取最大整数 $h\ge1$ 使 $h^2 2^h\le A^2$。凡 $\ell\le2^h$ 均有 $z=\rho$，其余用 (2864) 的指数部分且 $\log2/\log\ell\le1/h$。对小素数仍用 (2863) 定义的 $z$，放大对数到 $2z/(1-z^2)$。大端用 $z\le a/(Nt)<1/2$ 与 (2866)。故对所有 $q,\ \log r\le V$，
$$
  \log\mathcal L_q(r)\le
   \log\frac{64(m+32)(m+33)}{63\cdot32}
    +\sum_{2<\ell\le N}\frac{2z}{1-z^2}
    +\frac{2a}{1-(a/(Nt))^2}\left(\frac1t+\frac{1.185}{t^2}\right)
    +\frac{1+1/h}{a} V .
$$
每行前面常数和末尾斜率分别向上取到 $2^{-56}$，每个局部 $z$ 和局部对数也在这张网格向上。把 $[2^k,2^{k+1}]$，$3\le k\le29$，各等分 256 份，线性部分用右端点，$Z$ 用左端点，137 个上界取小。[收据](code/receipts/lowdiagonal.txt) 四列为 $k$、用到的 $m$ 最小最大值、256 段最大系数上整到 $10^{-4}$。因 $e^{20}<2^{30}$，与 §3 有重叠。大行核验只按 (2865) 计算，不把有限格外推。

## 5. 检验

检索了本地的 GCD sum、Schur、逐行权重与低位谱估计，最接近的是 [LOWKERNEL §§2–3](LOWKERNEL.md)、[KERNELPRICE §2](KERNELPRICE.md)、[FLATROW §2](FLATROW.md) 和 [ONEPRICE §4](ONEPRICE.md)。不引用未核外部结果。这里的增量在于同时容纳无界支撑、有限代数逐行值及 (2862) 的首项。

~~~sh
python3 -I -B -S code/lowdiagonal.py | cmp - code/receipts/lowdiagonal.txt
python3 -I -B -S code/lowpolar.py | cmp - code/receipts/lowpolar.txt
~~~

lowpolar 对 $q=3,5,7,11,13,17,23,37,61,97$、$r\le185$ 核 250 组有号 $t$ 的 (2859) 有限部分和，并独立核 17421 个有序对的约数展开。为检验上界方向，$\rho$ 取 $2^{-88}$ 包围，每个 $U$ 取下界，倒数向上取，$q=3$ 的空积准确取 1。
