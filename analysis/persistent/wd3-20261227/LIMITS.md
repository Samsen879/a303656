# 哪些上界合在一起仍不够

以下只研究不等式的推论。变量是实数上界中的量，不给任何素数、局部底数、斜率、目标或面板赋值。特别没有构造覆盖或新的 B(2)。

## 1. 即使逐项改进到接近平方根（P-WD3-23 · NEGATIVE STRUCTURAL）

固定 [WD3 §1](WD3.md) 的参数，沿用 [ARITHMETIC (5)](ARITHMETIC.md) 的 $c_v,C_v$、$V=\log X$。设
$$
          \eta_X=\frac{\log2}{uV}+\frac{3\log V}{V}.
$$
对于 $d\in\mathcal D_v(X)$ 的一列非负实数 $w_d$，考虑仅有的两类信息
$$
 \sum_{d\le t} w_d\le44 t^{3/2}\quad(t\ge1),\qquad
 \sum_{d\mid n}w_d\le n^{1/2+\eta_X}\quad(n\in\mathbb Z_{\ge1}).
                                                                  \tag{31}
$$
第一式在 $w_d$ 取不同真见证的对数和时来自 [MOMENTS §3](../wall-20261223/MOMENTS.md)。对此取值，第二个左端至多 $\log\gcd(9^n-1,25^n-1)$，因为不同的准确阶从不共用素数，且 $d\mid n$ 即给相应整除。第二个右端是刻意**额外给出的更强信息**，不声称它对真数列成立。$\eta_X=o_v(1)$，故对 $n>C$ 它最终比每个固定的 $\epsilon n$ 都小。

设打算在 $\log\ell\ge J$ 时用总对数除以 $J$。对任意 $V\le J\le (Y^{3/2}/T)\log V$，充分大 $X$ 时有下面的最优化界。即使逐项把 $w_d/J$ 向下取整，结论仍然一样。
$$
 \frac{c_v e^{-36}}{2 C_v}\frac{Y^{3/2}}{J}
 \le \sup_{(31)} \sum_d\lfloor w_d/J\rfloor
 \le \sup_{(31)} \sum_d w_d/J
 \le 44\,\frac{Y^{3/2}}{J}.
                                                                  \tag{32}
$$

**证明。** 上界取 $t=Y$。下界只在 (5) 的 $e^{-24}Y<d\le Y$ 上令
$$
           w_d=(e^{-36}/C_v)V\sqrt Y ,
$$
其余为零。非空前缀的和 $\le e^{-36}Y^{3/2}\le t^{3/2}$。任一 $n$ 若有非零贡献，$n\ge e^{-24}Y$，故 $\log n\ge V/3$。$n$ 中大于 $X^u$ 的不同素因子至多 $\log n/(uV)$ 个，支持集里整除 $n$ 的 $d$ 至多 $n^{(\log2)/(uV)}$ 个。每个 $w_d\le V\sqrt n\le n^{1/2+3\log V/V}$，确得第二式。由于
$$
 \frac{(e^{-36}/C_v)V\sqrt Y}{(Y^{3/2}/T)\log V}
       =\frac{e^{-36}VT}{C_v Y\log V}\ \longrightarrow\ \infty,
$$
用 $\lfloor t\rfloor\ge t/2$（$t\ge2$）及 (5) 的项数下界即得 (32)。

因此即使先**彻底解决所有多项式大小的素数**，在 $J=V^2$ 的下端，这组上界仍许可多于目标
$$
       \asymp_v\frac{Y^{3/2}}{TV^2}
       =\frac{X^{1/4-(149/120)v}}{V^2}
$$
倍的计数。取 $J=Y^{3/2}/T$ 时，量级仍为 $T$，不够 little-o。这说明按 $d$ 无平方、素因子落在指定区间，并把**全体** $n$ 的共同整除关系也用于高度求和，仍需另一种输入。这里没有说任何借助子空间定理的新方法都不可能成功。

## 2. 加上表的总用量仍缺什么（P-WD3-24 · NEGATIVE STRUCTURAL）

为检验 [TABLE (10)](TABLE.md)，取 $\mathcal Q$ 为 [SCALED §1](../wall-20261223/SCALED.md) 有记录的全部 $D$，固定该文 $B_0\ge5$。记 $B=X^{1/2+\beta}$ 和 $b_k(d)$ 如 TABLE §1。把上面的对数尺度定为 $J=V^2$。使用非负实数 $f_d$，除 $w_d=J f_d$ 满足 (31) 以外，**再**要求
$$
 f_d=0\quad(d\notin\mathcal Q),\qquad
 \sum_d f_d\le X^{1/2+3.75v},\qquad
 \sum_{d:\,e\mid d}f_d\le B/e\quad(e\ge1).
                                                                  \tag{33}
$$
这些附加上限是借用行预算来作更严格的数值检验，不把它们强加给真实 $W_1(d)$。即便如此，(10) 对应的质量泛函仍满足
$$
 \frac{1}{X^{2.5v}}\,
 \sup_{(31),(33)}\ \sum_d
           \min\{f_d b_k(d),\, B/(dD_*)\}
        \ \longrightarrow\ \infty .                             \tag{34}
$$

**证明。** 在 SCALED 的供给中取 $E=\varnothing$。第二种供给不可能，因 $L$ 的大小条件不容许 $L=1$，故至少 $cX/V$ 颗不同的素数给第一种记录。给定 $D$，因 $2D\mid p-1$ 且 $p\in(X,2X]$，至多 $X/D$ 颗，故 $\sum_{D\in\mathcal Q}1/D\ge c/V$。这里 $c>0$ 是 SCALED 给的常数，起点沿用其非有效性。

现在只在 $\mathcal Q$ 上取常值 $f_d=X^{11v/4}$。这些 $d$ 均 $>D_*$，且 $<Y$。因 $Y X^{11v/4}=X^{1/2+3.5v}$，用 $\lfloor Y/e\rfloor$ 个倍数即给 (33)。非空前缀有 $t>D_*$，从而 $J X^{11v/4}<\sqrt{D_*}$ 后，$t J X^{11v/4}\le t^{3/2}$。对任一有贡献的 $n$，每项 $J f_d\le\sqrt n$，再用 §1 的不同素因子计数即给 (31)。$m=1$ 总在提升清单中，故 $b_k(d)\ge1/d$。$X^{11v/4}D_*<B$，所以每个被加项至少 $X^{11v/4}/d$。于是 (34) 左边至少 $c X^{v/4}/V\to\infty$。

这解释了 (15) 要求的分散为何仍不能靠逐阶的 $o(d)$ 界排除。这里只测数值不等式。没有给出任何一行的方向、某一素数的存在、每个方向的同时可用性或 (16) 中的分位条件。

## 3. 固定阶与固定指标的区别（P-WD3-25 · NEGATIVE STRUCTURAL）

固定 $d$ 后，满足同阶和符号的 $\ell$ 是固定整数 $A_d$ 的素因子。固定 $e$ 则不同，[SIEVE §2](SIEVE.md) 已把 $e\mid e_\ell$ 写成分裂条件。所以“Chebotarev 完全无关”过强。以下仅核算**逐个指标取界、绝对值相加**的代价，不提出 GRH 条件定理。

看 $P<\ell\le2P,\ P\ge8Y$。允许的 $e$ 必须大于 $(P-1)/(2Y)$。按 (26) 取 $s=1,m=e$，在惯常的分裂主项上求和，甚至把所有足够大的奇 $e$ 都放进去，也只有
$$
 \sum_{\substack{e>(P-1)/(2Y)\\e\text{ 奇}}}
                  \frac{\operatorname{Li}(2P)}{2e^2\varphi(e)}
     \le \frac{256\exp(6)}{3}\frac{Y^2}{P\log P}. \tag{35}
$$
用了 SIEVE §4，$(P-1)/(2Y)\ge P/(4Y)$。这是数字主项的和，**没有**假设分裂计数能在这个范围一致逼近它。

问题在误差。对任何一个 $d\in\mathcal D_v(X)$，区间
$$
             (P-1)/(2d)<e\le (2P-1)/(2d)
$$
长 $P/(2d)$，容纳至少 $P/(4d)-1\ge P/(8Y)$ 个奇指标。若对每个按大小列出的指标都付 $\sqrt P$ 的误差预算，即便没有任何对数因子，仅误差账面就至少为 $P^{3/2}/(8Y)$。一到 $P\ge (8TY)^{2/3}$，这种账面已不小于 $T$。在 $P=Y^2$ 上至少为 $Y^2/8\gg T$，而 $P\ge T^2$ 时单个 $\sqrt P$ 就达 $T$。所以也不能由这一套逐项估计说“直到 $d^2$ 已经可以”。下界只针对预设的**误差上界之和**。实际误差的大小仍未知。不排除整体求和、进一步筛掉指标、利用误差抵消或完全不同的 GRH 用法。

## 4. 核验

从本目录运行 `python3 -I -B -S code/budgets.py`。按有理数核 LAST、THIN 各四组临界幂。三个缩小区间 $Y=250,1000,5000$ 检验前缀、倍数个数、约数个数及取整，逐一数 3020 组 $P,Y,d$ 的奇指标，检查 §3 的系数。所用小数值只检查不等式步骤。
