# 在 Schur 扩行时保留另一端的素性和符号

## 1. 逐端分配（P-GRH-32 续，CONDITIONAL）

> 对每个正整数三元组 $(m,u,v)$ 满足 $u\mid m,\ v\mid m$，取 $\zeta_m=\exp(2\pi i/m)$ 和正实根。数域 $\mathbb Q(\zeta_m,9^{1/u},25^{1/v})$ 及 $\mathbb Q(i,\zeta_m,9^{1/u},25^{1/v})$ 的 Dedekind zeta 函数所有 $0<\Re s<1$ 的零点均有 $\Re s=1/2$。

保持 [QPIN (2555)](QPIN.md) 的全部条件，含原 schedule C、同一新旧历史、任一固定 parity 及每颗一次指定目标。此处非零型只付 $10000(AB)^2\le M$，正好是 [ORDSCALE §2.1](ORDSCALE.md) 的基本类型；所有可解零型都付。本篇用域同 QPIN §1，仍只有两族 $(Cw,C,C)$、$qw\le2^u$ 时两族 $(Cqw,C,C)$ 及第一族 $(1,1,1)$。符号用 [PARITYEDGE (1218)](PARITYEDGE.md) 的初等互反式，不用 (1219)。

固定 $a$ 和 $q$，把 $\gamma_p$ 取为零型的 1、非零型的 $\sqrt{.515/C}$，由 [PROJECT (129)](PROJECT.md) 第一行，这足以在 (1345) 以前给每个有序对乘 $\gamma_p\gamma_{p'}$。不保留的类型按 0 处理。对任意正函数 $f^*(r)$，
$$
 \gamma_p\gamma_{p'}\ \le\
    \tfrac12\left(
       \gamma_{p'}^2\frac C{C'}\frac{f^*(r')}{f^*(r)}
      +\gamma_p^2\frac{C'}C\frac{f^*(r)}{f^*(r')}\right).             \tag{2564}
$$
这里把两端的平方都放在将要作**整行求和**的那一端，利用同一 $D'$ 上每个 $C'$ 只有一个候选数 $p'=2C'D'+1$。$C'$ 为奇数。

取 $\mathcal L=\{3,5,7,11,13,17,19,23,29,31\}$。写
$$
 \sigma_3=\tfrac13,\qquad \sigma_\ell=1-1/\ell\quad(\ell\in\mathcal L,\ell>3),
 \qquad \sigma_\ell=1\quad(\ell>31),\qquad
 S(d)=\prod_{\ell\in\mathcal L,\,\ell\nmid d}\sigma_\ell,\quad S_*=S(1).
$$
下节给出显式 $h_a^*$，使每个 $D'=q^{\alpha'}r'$ 满足
$$
              \sum_{p':D'}\gamma_{p'}^2/C'\ \le\ h_a^* S(r') .         \tag{2565}
$$
和局限于同一 $a$ 上的真实保留标签。取 (1344) 的 $f_\ell$，改作 $f_\ell^*(0)=1,\ f_\ell^*(n)=\sigma_\ell f_\ell(n)$ 对 $n\ge1$，$f^*=\prod_{\ell<q} f_\ell^*$ 作用在相应指数上。于是
$$
 \sum_{n\ge0} P_\ell(i,n)
   \sigma_\ell^{\mathbf1_{n=0}}\frac{f_\ell^*(n)}{f_\ell^*(i)}
      =\sigma_\ell c_\ell\,\ell^{-i}
         \begin{cases}1&i=0,\\ H_\ell/\sigma_\ell&i\ge1.\end{cases}   \tag{2566}
$$
事实上分子里每一项都统一添了 $\sigma_\ell$，而分母仅在 $i>0$ 时添。故把 (2564) 对称相加，用 (2565) 后，对所有 $D'$ 扩行得到 (1345) 中 $h_a$ 换为 $h_a^*$，真端 $\gamma_p^2$ 换成 1，$c_\ell,H_\ell$ 换成 $\sigma_\ell c_\ell,H_\ell/\sigma_\ell$。这里 $q$ 大于全部 $\mathcal L$，top 归一化 (1346) 不变。

## 2. 计算整行的最坏调和和

### 2.1 两个小模数

真素数 $p'$ 和 $\prod_{\ell\in\mathcal L}\ell$ 互素。由 (1218)，可解零型的 $C'$ 需要 [LINEPAIR §1](LINEPAIR.md) 的条件
$$
    c_1\mathbf1_{p'\equiv1\bmod3}
       +c_2\mathbf1_{p'\bmod5\in\{2,3\}}\equiv1\bmod2.
$$
连同 $p'$ 对 3、5 的素性，在模 15 的 $C'$ 中允许的类数如下。列为 $D'$ 与 $\{3,5\}$ 的公共素因子，00 总是 0。对每个不整除 $D'$ 的模数，$C'\mapsto2C'D'+1$ 是置换；整除时恒为 1。

|parity|无|3|5|3 和 5|
|---:|---:|---:|---:|---:|
|10|4|12|5|15|
|01|4|6|0|0|
|11|4|6|5|15|

所以 15 归一化后统一有上界 $\prod_{\ell\in\{3,5\},\,\ell\nmid r'}\sigma_\ell$。对非零型直接给所有候选补上 $.515/C'$ 的平方系数。

### 2.2 一周期内的最大偏差

取 $p_0\in\mathcal L\setminus\{3\}$，令 $m=\prod_{7\le\ell\le p_0}\ell$，$f=\varphi(m)$，未特别说明的乘积只取素数。包括 $p_0=5$ 时的空积。定义
$$
 L_m(x)=m\,\#\{1\le n\le x:(n,m)=1\}-fx,\qquad
 E_m=\frac{\max L_m-\min L_m}{f}                                     \tag{2567}
$$
极值在整数 $0\le x<m$ 上取，$L_m$ 为周期函数。给 $m$ 的任一素因子子集，在整数轴上对其中每颗各删去**任一**余类。连续 $n$ 个整数中剩下的个数至多
$$
               (n+E_m)\prod_{\ell\ {\rm selected}}(1-1/\ell).
$$
选全时，CRT 给一个平移，把所删的每类都移至 0。用 (2567) 在两端作差。没有选全时对剩下素因子的禁类作独立均匀平均，剩余个数恰乘缺失的密度乘积，故可约去。此处平均只对人工删类，不涉及素数分布。

令 $y=2^a,\ a\ge1$。对于 $C'\in(y,x]$，固定一个模 15 允许类后另有奇性要求，故在一条步长为 30 的等差数列中，至多 $(x-y)/30+1$ 项。每个 $7\le\ell\le p_0,\ \ell\nmid r'$ 使 $p'$ 为该素数的倍数恰排除一类。合起来，零型候选数至多
$$
   \left[\frac{x-y}{2}+15(1+E_m)\right]
            \prod_{\ell\le p_0,\,\ell\in\mathcal L,\,\ell\nmid r'}\sigma_\ell.
$$
用 $1/x$ 分部求和至 $2y$，密度项给 $\log2/2<.346574$，常数项除以 $y$。由此取
$$
 \begin{split}
 h_a^*=\min\left\{\frac{h_a}{S_*},\
     \min_{p_0}
       \frac{.346574+15(1+E_m)/y}
         {\prod_{\ell\in\mathcal L,\,\ell>p_0}\sigma_\ell}
                    +\frac{.515h_a}{y S_*}\right\}.                   \tag{2568}
 \end{split}
$$
$h_a$ 为 SCHURROW §1 的奇调和和上界。第一项用 $\gamma_{p'}^2\le1$，第二项末尾用 $\sum 1/C'^2\le h_a/y$。$a=0$ 只用第一项，此时数值上它也较小。以上证明 (2565)。

## 3. 代回新行和

(2566) 提高了小素数的局部 $H_\ell$。只有 **已经进入 $w$ 的部分** 需要相应修正。确实 (1347) 的 $d$ 是平方自由数，$\prod_{\ell\in\mathcal L}\ell=100280245065<2^{37}$，而 $u\ge66$，所以首个未能纳入的素数大于 31。若仍有小素数整除 $r/w$，但并未选入 $d$，它也不在 (2558) 的后继集合里，因为该集合内任一素数若小于等于 31，则和 $w$ 的乘积已不超过上述整个乘积，和 $w\ell>2^u$ 矛盾。故 (1348) 与 (2561) 对后继的上界不变。程序在 $E_i(k)$ 的逐素数项按 (2566) 的两个新系数重算，(2557)、(2562) 中其余各项不变。仍只对真实可放入的约数用那两个域的分裂估计。

对固定 $a$，得 $2^{48}<q\le 2^{80}$ 的新范数平方上界
$$
        h_a^* m_a\sum_j T_z^*(j,a,48),                               \tag{2569}
$$
其中 $T_z^*$ 由以上改动和 (2562) 逐项得到。可与原来 (2554)、(2562) 的对应一整列取小。$q>2^{80}$ 仍保留 $h_a m_a$，两笔再相加开根。不同 $a$ 最后仍用范数三角不等式。

## 4. 数值和重放

以 [wheelspan.cpp](code/wheelspan.cpp) 逐周期走完 (2567)。最后一行 $m=6685349671,\ f=3832012800$，最小值 $-144021031077$ 在 $85197$，最大值 $147853043877$ 在 $6685264473$。按每步加 $m$ 或 0 再减 $f$ 即可。每 $2^{18}$ 步检查绝对值小于 $2^{60}$，每步变动小于 $2^{33}$，故有符号 64 位不会溢出。实测墙钟 63.31 秒，用户 CPU 17.35 秒。上格 $10^{-12}$ 下，$h^*_{12}\le .453256176268$，$h^*_{16}\le .364254011364$，$h^*_{26}\le .346591265637$。$(2568)$ 中的数本身可以比 $h_a$ 大，还需合入 (2566) 的局部乘子。

~~~sh
set -euo pipefail
mkdir -p .work
g++ -O3 -Wall -Wextra -std=c++17 code/wheelspan.cpp -o .work/wheelspan
.work/wheelspan | cmp - code/receipts/wheelspan.txt
python3 -I -B -S code/wheelcheck.py | cmp - code/receipts/wheelcheck.txt
~~~

[wheelcheck.py](code/wheelcheck.py) 用整数容斥独立算了全部 18 个极值位置的函数值，核了 60 个符号余类和小周期全部子集。在 256 个固定种子样本取真正合格的候选调和和下端（含 207552 个通过素性初筛的位置）与 (2565) 的上端比较。另补齐几何尾，核了 (2566) 的 110 行。
