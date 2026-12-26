# 平方根两侧的除数质量为何能互相抵扣

## 1. 需要的平均（P-WALL-34 · PROVED）

[SWITCH](SWITCH.md) 每个不光滑的余因子各付一次上筛。若同一个整数能以很多方式接近平分素因子，可以用来自另一侧的**已知**计数作抵扣。关键在于两边怎样比较。以下引理在整数的倒数权下作比较，先不涉及 $p$ 为素数这一条件。向真实素数转移见 [HALVES](HALVES.md)。

取整数 $K\ge100$，依次固定
$$
       \Delta=2^{-K},\quad m=6K,\quad \alpha=2^{-m},\quad
       f(u)=(1-|u|)_+,\qquad f_\Delta(u)=\Delta^{-1}f(u/\Delta).
$$
令 $g_\pm(x)=f_\Delta(x-1/2\mp2\Delta)$，故 $g_-$ 的支撑在 $1/2$ 左侧。记 $x_M=\log M/\log X$，令 $\mathcal T_X$ 为从 $(X^\alpha,X]$ 中的素数任取有限子集作积所得的无平方因子数（含 1，**不要求积小于 $X$**）。定义
$$
        L_X(T)=\sum_{M\mid T}2x_M\big(g_-(x_M)-g_+(x_M)\big).
$$
则
$$
        \boxed{\quad
        \lim_{K\to\infty}\lim_{X\to\infty}\,
              \alpha^2\sum_{T\in\mathcal T_X}\frac{|L_X(T)|}T=0 .
        \quad}                                                     \tag{R1}
$$
先固定 $K$ 令 $X$ 趋于无穷。取绝对值在每个 $T$ 的两侧作差**之后**，在不同 $T$ 相加**之前**。只有带绝对值的结论才够给后文换测度。权 $2x_M$ 是为了把固定的中点化成区间积分。

## 2. 所用概率恰是强度 2

写 $n=\omega(T)$。$2^{-n}L_X(T)$ 是给定这些素数后，在所有等可能子集上的有符号平均。把 $2^n$ 这项留在外层，得到归一化和
$$
       \alpha^2\sum_{T\in\mathcal T_X}\frac{2^{\omega(T)}}T
          =\alpha^2\prod_{X^\alpha<p\le X}(1+2/p)\ \longrightarrow\ 1 .
$$
[基线 GROWTH §2](../n-tail-20261213/GROWTH.md) 给 $\sum_{3\le p\le e^u}(\log p)/p=u+O(1)$，固定 $0<a<b\le1$ 分部求和给 $\sum_{X^a<p\le X^b}1/p\to\log(b/a)$。高次项用 $\sum_{n>X^\alpha}n^{-2}=o(1)$。

极限可以完全按有限维分布算。先取 $N$ 为均值 $2\log(1/\alpha)$ 的 Poisson 变量，再独立取 $N$ 个 $t_i\in[\alpha,1]$，密度 $1/(t\log(1/\alpha))$，合记为 $\Pi$。对任意有界的、固定个数时连续且对称的函数 $\Psi$，
$$
 \lim_{X\to\infty}\alpha^2
        \sum_{T\in\mathcal T_X} \frac{2^{\omega(T)}}T
              \Psi((x_p)_{p\mid T})=\mathbb E\Psi(\Pi).          \tag{R2}
$$
固定 $N=n$ 对 $n$ 个不同素数有序求和，再除 $n!$，即得 $\alpha^2/n!$ 乘积测度 $\prod_i2\,dt_i/t_i$ 的积分。矩形分割和一致连续性给极限，重复素数代价 $o(1)$。$n$ 的尾用 $\sum_{n>n_0}(2\log(1/\alpha)+1)^n/n!$ 控制。取
$$
       \Psi=|H(\Pi)|,\quad H(\Pi)=\mathbb E_B 2S\,G(S),\qquad
       G=g_--g_+,\quad S=\sum_i B_i t_i ,
$$
其中 $B_i$ 独立等概率为 0 或 1。每个固定 $K$ 时 $|H|\le2/\Delta$，故 (R2) 适用。这里的强度是 $2\,dt/t$，如果把外面的子集数丢掉，会变成另一种问题。

## 3. 给被选中的一颗加标记

给定 $\Pi$，记 $\mu_\Pi$ 为 $S$ 的条件分布，$\mu^-_\Pi$ 为 $-S$ 的条件分布。把 $S$ 写成求和，记 $\Pi\setminus i$ 为删除第 $i$ 个标号。因 $2\Pr(B_i=1)=1$，
$$
 H(\Pi)=\sum_i t_i\int G(t_i+v)\,d\mu_{\Pi\setminus i}(v).
$$
在 (R2) 后给出的 Poisson 级数中先标出一个指标。$n/n!=1/(n-1)!$，积分中它的密度为 $2\,dt/t$。逐项用三角不等式即得
$$
 \mathbb E|H(\Pi)|
       \le 2\,\mathbb E\int_\alpha^1 |(G*\mu^-_\Pi)(t)|\,dt .      \tag{R3}
$$
右侧的 $\Pi$ 重新是**原分布**，不额外含一颗指定素数。积分区间长度至多 1，可用 $L^2$；任意配置上也总可用 $\|G\|_1\le2$。

## 4. 先条件化素因子数，再平均 Fourier 相位

将 $[\alpha,1]$ 分成 $m$ 个 $(2^{-i-1},2^{-i}]$，$0\le i<m$。各段人数独立为均值 $2\log 2$ 的 Poisson 变量，给定人数，段内各点独立而密度为 $1/(t\log 2)$。由 §2 的级数按段展开多项式系数直接得到。写 $N_r$ 为前 $r$ 段合计，$r_0=\lceil K/100\rceil$。称人数好，若
$$
                      N_r\ge 6r/5\qquad (r_0\le r\le m).
$$
对 $e^{-N_r/10}$ 用 Markov，单段失败概率至多
$$
          \exp\left(r\left(.12-2\log2(1-e^{-.1})\right)\right)
                         \le e^{-r/100},
$$
用 $\log2>.69,\ 1-e^{-.1}\ge.095$。故人数不好的概率至多 $101e^{-r_0/100}$。

用 $\widehat u(\xi)=\int e^{-2\pi i\xi t}\,du(t)$。给定好人数**向量**，$\mathbb E_*$ 只平均段内位置。独立选取子集给
$$
                 |\widehat{\mu^-_\Pi}(\xi)|^2
                            =\prod_i\cos^2(\pi\xi t_i).
$$
若一段为 $(l,2l]$ 且 $|\xi|l\ge2^8$，则这段内单颗的平均至多
$$
  \frac12+\frac1{2\log2}\left|\int_l^{2l}\cos(2\pi\xi t)\frac{dt}t\right|
       \le\frac12+\frac1{2\pi|\xi|l\log2}\le .51
$$
（分部积分）。对 $|\xi|\ge2^{r_0+8}$，取 $r=\min(m,\lfloor\log_2|\xi|\rfloor-8)$。前 $r$ 段都合格，条件独立给乘积至多 $.51^{6r/5}\le2^{-1.1r}$。其余频率只用 1。合成一个对所有频率的界
$$
        \mathbb E_*|\widehat{\mu^-_\Pi}(\xi)|^2
          \le 2^{2r_0+16}(1+|\xi|)^{-1.1}+2^{-1.1m}.             \tag{R4}
$$
第二项保留了最小段以下没有更多素因子的影响。如果先把人数平均掉，得不到这里所用的可积主项。

## 5. 回到区间质量

这里只须对连续紧支撑分段线性函数 $u$ 用
$\int |u|^2\le4\int|\widehat u|^2$。为了不依赖外部版本，取 $A\to\infty$，在右侧频率积分加因子 $(1-|\xi|/A)_+$。展开平方并交换有限区间积分得到核 $A\,\mathrm{sinc}^2(\pi A(x-y))$，其中 $\mathrm{sinc}(z)=\sin(z)/z$，零点取连续值。令 $v=A(x-y)$，用紧支撑一致连续性及 $O(\min(1,v^{-2}))$ 尾界，极限为 $\int |u|^2$ 乘 $\int\mathrm{sinc}^2(\pi v)\,dv$。后一常数只取 $|v|\le1/2$ 就大于 $1/4$。这给所需方向。

$\widehat {f_\Delta}=\mathrm{sinc}^2(\pi\Delta\xi)$，两次平移相差 $4\Delta$。所以
$$
   |\widehat G(\xi)|\le32\min(\Delta|\xi|,(\Delta|\xi|)^{-2}).
$$
在 $|\xi|=1/\Delta$ 分段积分得
$\int|\widehat G|^2(1+|\xi|)^{-1.1}\le2^{12}\Delta^{.1}$，
$\int|\widehat G|^2\le 2^{12}/\Delta$。例如正轴第一式的两段用 $32^2\Delta^{.1}(1/1.9+1/4.1)$。对有限平移和 $u=G*\mu^-_\Pi$ 用上式及 (R4)，交换非负积分，得
$$
      \mathbb E_*\int|G*\mu^-_\Pi|^2
       \le 2^{14}\left(2^{2r_0+16-K/10}+2^{K-1.1m}\right).
$$
因此 (R3) 在坏人数上至多 $404 e^{-r_0/100}$，在好人数上的贡献用 Cauchy 至多为上式平方根的两倍。两项均随 $K\to\infty$ 趋于零。证毕。这里没有把弱收敛或单点均值相同当成两张表在绝对差下接近。

## 6. 数值核验

本目录 `python3 -I -B -S code/reflection.py`。用分数检查坏人数尾、每段平均、(R4) 的幂比较和两段积分。用 $1/128$ 刻度的 $3,7,11,23,35,70$，所有长度 $0$ 至 6 的 924 个多重集、$\Delta=1/32$ 检查 §3 标记恒等式、两个平移的面积与绝对和，462 个另以全部子集重算。7 个频率共 6468 次浮点检查条件乘子，绝对误差 $<2\cdot10^{-11}$，证明不使用浮点判定。用 $3$ 至 $23$ 的 8 个真素数全体子集，直接清 Euler 分母核对 §2 转权，公共分母 $612714375$。渐近量由 §4–5 上界保证。
