# 多数能无条件说到哪一步

## 1. 对允许增长的进程给出一个一致界（P-WALL-53 · PROVED）

[P-WALL-04](SOURCES.md) 的不交窗论证需要样本在全部素数中有固定的正比例。[P-WALL-52](DIVISOR_INTERVAL.md) 给原 $S$ 的明确增量 $.0002$，但只给小比例。这里另给一个**常数和起点都有效**的多数版本。它还说明对随 $X$ 增大的 $d$ 为什么不能仅凭「超过平方根」判定判据受阻。

令 $X$ 为正整数，$d$ 为奇正整数，
$$
      V=\log X,\quad W=\frac{X}{\varphi(4d)V},\qquad
      0<\Delta\le.01,\quad
      \Delta V\ge\max(200,2\log V,\log(4d)).
                                                                  \tag{Q1}
$$
令 $\mathcal P=\{X<p\le2X:p\text{ 素},\ p\equiv 3\bmod4,\ d\mid p-1\}$。置
$$
      \lambda=1/\log2,\qquad s=\log\lambda/\log2,\qquad
      \gamma=1+s-\lambda\in(.0860713320,.0860713321).
$$
则对原生 $3,5$，
$$
 \boxed{\quad
 \#\{p\in\mathcal P:\min(h_p,g_p)\le p^{1/2+\Delta}
                  \ \text{或}\ D_p\le p^{2/3+\Delta}\}
          \le 2^{33}\Delta^{\gamma}\,W .
 \quad}                                                          \tag{Q2}
$$
上界不涉及例外模数。**换成 $S$ 中所占比例时**，加入 [WALL §2](WALL.md) 中 P193、P195 的全部 $Q,X,d,f$ 条件，仍取 $\beta=.453$，右侧除以 $|S(X,d)|$ 后至多 $1000\cdot2^{33}\Delta^\gamma$。特别地，

* 若 $V\ge10^{240}$，取 $\Delta=10^{-200}$，则在**每个合格 $d$** 的 $S(X,d)$ 中，两个轴阶和联合阶同时过线的比例至少为 $99.99\%$。因 $\log(4d)\le\log4+V^{1/8}/100$，(Q1) 从给定下限起成立。又 $200\gamma>17$ 且 $10^7\,2^{33}<10^{17}$。
* 任给 $0<\eta<1$，可取 $\Delta=(\eta/10^{13})^{12}$、$V\ge\Delta^{-2}$，则例外比例 $<\eta$。用 $12\gamma>1$ 及 $\Delta V\ge\sqrt V$。
* 若只需任意趋零的增量，取 $\Delta$ 为所需增量在 $(X,2X]$ 上的上确界与 (Q1) 三个下限之最大者，随 $X$ 一致趋零。对这些增长的进程也有密度一。这不把前两条的任何一个固定 $\Delta$ 变成密度一结论。

下文证 (Q2)。给定一个固定标尺 $a\in[1/3,2/3]$，将对有除数 $R\mid p-1$、$\log_X R\in[a-\Delta,a+2\Delta]$ 的情形给出 $2^{32}\Delta^\gamma W$ 的上界，且常数留有余量。只用仓库的初等素数和、两种上筛及本轮的高度计算。相关文献核查边界见 §6。

## 2. 拆出最大素因子

简称 $t_i=\log i/V$，$z=X^\Delta$，$b=\log z$。每个标号有 $p-1=2dn$，$n$ 奇，$X/(2d)\le n\le X/d$。先扣两种例外。

1. 若某整数 $r>z$ 有 $r^2\mid n$，按整数 $n$ 计，除以 $W$ 后损失至多
   $$
        2V\sum_{r>z}1/r^2\le4V/z\le 4/V\le.02\Delta.
   $$
   余下 $n/\operatorname{rad}(n)\le z^2$，因为它整除 $n$ 的最大平方约数。在 $n$ 中所有 $>z$ 的素因子均只出现一次。
2. 令 $Z=\sum_{3\le l\le z,\ l\mid n} t_l$，$l$ 总指素数。若 $l\mid n$，则 $p\equiv1+2dl\bmod4dl$。用 [P195 (P8)](../n-tail-20261213/SMOOTH.md) 取筛限 $X^{1/8}$，即使 $l\mid d$ 也有 $\varphi(4dl)\ge\varphi(4d)(l-1)$。故
   $$
       W^{-1}\sum_{\mathcal P}Z
         \le 8\sum_{3\le l\le z}\frac{t_l}{l-1}
               +2dV X^{-3/4}z
         \le 13\Delta .
   $$
   用 [GROWTH §2](../n-tail-20261213/GROWTH.md) 的 $|\sum_{3\le l\le e^v}(\log l)/l-v|\le6$（$v\ge1$，两种端点均可），首项 $\le12(\Delta+6/V)\le12.36\Delta$。后项 $\le V e^{-.73V}\le1/V$，因 $V\ge20000$。扣掉 $Z>.02$ 至多 $650\Delta W$。

余下令 $U$ 吸收 $n$ 中 $\le z$ 的全部素数幂，$u=t_U\le .02+2\Delta\le.04$。$n\ge X/(2d)$ 保证有 $w=P^+(n)>z$。写
$$
      n=wTU,\qquad T\ \text{无平方因子},\qquad
                      z<l<w\quad(l\mid T).
$$
因为 $2d<z$，$w$ 在整个 $p-1$ 中也只出现一次。若指定除数 $R$ 存在，就在 $R,(p-1)/R$ 中取**不含** $w$ 的那个。$1\le t_{p-1}\le1+\Delta$，故其权落在 $a$ 或 $1-a$ 的 $2\Delta$ 邻域。再剥掉它在 $2dU$ 里的部分，留下 $m\mid T$ 满足
$$
   t_m\in I_a(u):=\bigcup_{c\in\{a,1-a\}}[c-3\Delta-u,c+2\Delta],
      \qquad \inf I_a(u)>1/4 .                                   \tag{Q3}
$$
这一步用的是 $U$ 的全重，不忽略小素数幂。保留 $u$ 到最后积分，避免为它另设随 $\Delta$ 变化的粗截断。

## 3. 最大素因子负责筛，子集里的另一颗负责区间长度

按 $A=2^{-j},\ j\ge0$，将 $A/2<t_w\le A$ 分段，必有 $A>\Delta$。固定真实有贡献的 $T,U$，以 $B=2dTU,\ Y=X/(dTU)$ 用 [HALVES §5 (R13)](HALVES.md)。$B$ 为偶数，$Y\ge w>X^{A/2}>e^{16}$。$T\le X$ 且每颗素因子 $>z\ge V^2$，故 $\log(T/\varphi(T))\le2/(\Delta z)<\log2$。所以 $w$ 和 $Bw+1$ 同为素数的可能数至多
$$
     1024\,\frac B{\varphi(B)}\frac Y{\log^2Y}
          \le \frac{2^{15} W}{A^2V}\cdot\frac1{\varphi(U)T}.
                                                                  \tag{Q4}
$$
这里 $B/\varphi(B)\le2(d/\varphi(d))(U/\varphi(U))(T/\varphi(T))$。到此才能把右侧的求和范围扩大。

对固定 $U,A$，把 $T$ 放宽到任意由 $z<l\le X^A$ 组成的无平方因子数，仍须有 (Q3) 的某个 $m$。计其倒数和。因 $t_T\ge t_m>1/4$，可先付 $\exp(-1/(4A))$，再将每个素因子的倒数改成
$$
                   v_l=e^{t_l/A}/l,\qquad
                   M=\log(A/\Delta)+2 .
$$
有下列两个界，对任何实数 $r$ 均成立：
$$
    \sum_l v_l\le M,\qquad
    \sum_{l:t_l+r\in I_a(u)}t_l v_l\le32(\Delta+u).
                                                                  \tag{Q5}
$$
事实上按 GROWTH 的误差分部求和，原倒数和至多 $\log(A/\Delta)+12/b$；指数因子多出的部分由 $e^x-1\le(e-1)x$ 于 $0\le x\le1$ 上界为 $(e-1)(1+12/(AV))$。两项误差之和 $<2$，用 $b\ge200$。第二个上界按两个区间分别算，至多 $e(10\Delta+2u+24/V)$，与平移 $r$ 无关。区间须先与 $(\Delta,A]$ 相交再用素数和，空区间无贡献。

设 $k=\omega(T)$，在有序的 $k$ 元组上计，最后除 $k!$，作上界可放宽至有重复的元组。无 (Q3) 条件的上界是 $M^k$。另一个上界来自标记。若子集 $J$ 的权之和在 $I_a(u)$，则 $1\le4\sum_{i\in J}t_{l_i}$。逐个标记 $i$，其余成员至多有 $2^{k-1}$ 种选择；先给定其它全部素数，再对标记者用 (Q5) 的第二式。因此另有上界
$$
          4k\,2^{k-1}\cdot32(\Delta+u)\,M^{k-1}.
$$
只须一项子集和落入区间。我们并不假设子集和之间独立。

## 4. 先在固定的因子个数下取小

两个上界取小，再用 $\min(x,y)\le x^{1-s}y^s$，注意 $2^s=\lambda$。对固定 $U,A$ 有
$$
\begin{aligned}
    \sum_{T:\ \exists m\text{ 如 (Q3)}}\frac1T
       &\le e^{-1/(4A)}[64(\Delta+u)]^s
                   \sum_{k\ge1}\frac{(\lambda M)^k}{k!}
                              (k/M)^s\\
       &\le e^{-1/(4A)}[64\lambda(\Delta+u)]^s\,e^{\lambda M}\\
       &\le512 e^{-1/(4A)}(A/\Delta)^\lambda(\Delta+u)^s .
\end{aligned}                                                     \tag{Q6}
$$
第二步是均值为 $\lambda M$ 的 Poisson 权下用凹函数 $x^s$，或直接 Hölder。最后用 $s\le11/20,\ \lambda<3/2,\ 96^{11/20}<16,\ e^3<21$。若先对因子个数求和再取小，会失去这里的 $\Delta$ 幂。

对 $U$ 的求和只需奇的、素因子均 $\le z$ 这个限制。写
$$
          \Sigma=\sum_U 1/\varphi(U)=
            \prod_{3\le l\le z}(1+l/(l-1)^2).
$$
有 $\Sigma\le10b$。确实各个因子乘 $(1-1/l)$ 后为 $1+1/(l(l-1))$，积至多 $e^{1/2}$。对剩下的 $\prod(1-1/l)^{-1}$，换成 $\prod(1-l^{-1-1/b})^{-1}\le\sum_{i\ge1}i^{-1-1/b}\le1+b$，两积的对数差至多
$$
     \sum_{3\le l\le z}\frac{1-l^{-1/b}}{l-1}
        \le\frac1b\sum_{3\le l\le z}\frac{\log l}{l-1}
        \le\frac32(1+6/b).
$$
这里 $b\ge200$。另由几何级数，
$$
 \frac1\Sigma\sum_U\frac{\log U}{\varphi(U)}
      \le \sum_{3\le l\le z}\frac{l^2\log l}{(l-1)^3}
      \le(27/8)(b+6)\le4b .
$$
故凹性又给
$$
             \sum_U\frac{(\Delta+u)^s}{\varphi(U)}
                      \le \Sigma(5\Delta)^s\le30\Delta^{1+s}V .
                                                                  \tag{Q7}
$$
实际使用 (Q6) 时仍限 $u\le.04$，仅在代入其上界后才扩大 (Q7) 的范围。

合并 (Q4)、(Q6)、(Q7)，剩余的幂为 $\Delta^{1+s-\lambda}$。与最大素因子有关的和至多
$$
      \sum_{j\ge0}2^{(2-\lambda)j}e^{-2^j/4}
       \le 2\int_{1/2}^\infty e^{-t/4}\,dt < 8,
$$
用每个 $[2^{j-1},2^j]$。加回 §2 的两种例外后，指定标尺 $a$ 的总数至多
$$
     W(2^{15}\cdot512\cdot30\cdot8\,\Delta^\gamma+651\Delta)
                     < 2^{32}\Delta^\gamma W.                   \tag{Q8}
$$
$s$ 的选择使 $1+s-2^s$ 最大。这里的指数只是**例外比例关于增量**的幂。

## 5. 两条轴和联合阶如何共用同一个例外集

先用 [MOMENTS §3](MOMENTS.md) 的原生整数乘积。各轴阶小于 $X^{1/2-\Delta}$ 及联合阶小于 $X^{2/3-\Delta}$ 的素数人数，合计除以 $W$ 后至多
$$
    2d\big(8X^{-2\Delta}+44X^{-3\Delta/2}\big)
            \le26e^{-b/2}\le26/V\le.13\Delta .
$$
在剩下的素数上，若 (Q2) 所列任一项发生，则 $p-1$ 有所述形式的除数，对应 $a=1/2$ 或 $a=2/3$。因 $p\le2X$ 且 $\log 2/V\le\Delta$，除数的权确实不超过 $a+2\Delta$。两个轴只用同一个 $a=1/2$ 的**存在性**事件，无需再乘 2。由 (Q8) 中舍入前的值加上上式，常数仍低于 $2^{33}$。证毕。

## 6. 有限核验与依赖范围

本目录运行 `python3 -I -B -S code/majority.py`。用 $2\operatorname{arctanh}((x-1)/(x+1))$ 的前 24 项及几何尾有理上界分别夹 $\log2,\log(1/\log2)$，核 $\gamma$ 的小区间及全部用到的常数比较。在 10 颗素数的离散测度、5 组平移区间上，5115 个非空子集、50 个固定项数的标记上界以分数核验。

另取 $X=2^{600},\Delta=.01,z=64$。每行用 10、11、12、13 个不同大素因子，各合成一颗 $p=1+2dU\prod l$ 的惰性素数，各 $l<2^{73}$。fibrekit 的 Miller–Rabin 只作候选过滤。对入表的每个 $p$，核 $p-1$ 的完整分解和一颗阶为 $p-1$ 的单位，再按同一分解精确核对 $9,25$ 的阶。对分解所用的每个素因子 $n$ 同样递归核 $n-1$ 的完整分解与一个满阶单位，直到 $2$。验证只需 $w^{n-1}=1$ 且 $w^{(n-1)/q}\ne1\bmod n$ 对每个素因子 $q\mid n-1$ 成立。此时有 $n-1$ 个互异单位，即 $n$ 为素数。每行四颗均属 $S_{.304}(X,d)$ 且秩 1、2 都过线。表中按 $p-1$ 的**除数**计数，「原」和「补」按 §2 是否换成补除数分拆，先核 $I_a(u)$ 再核严格大于 $1/4$ 的下界。

|$d$|$U$|总除数|半点原|半点补|$2/3$ 原|$2/3$ 补|
|---:|---:|---:|---:|---:|---:|---:|
|1|1|30720|1176|1176|0|660|
|3|15|184320|7056|7056|4125|3960|
|5|847|368640|8610|14112|4100|11880|
|15|3465|1474560|52224|56322|37875|26915|

这是满足 $4d\le z$、小因子质量与平方因子限制的缩尺检查，$\Delta V<200$。这些人为选择的标号用来核对 (Q3) 与 §5 的代数，不能估计真实比例。

文献方面，Erdős–Murty (1999) Theorems 2、5(1) 原文范围见 [SOURCES §1](SOURCES.md)。另有 Kevin Ford (2008), *The distribution of integers with a divisor in a given interval* 的题名线索，原文定理号、关于 shifted primes 的条件及有无随 $d$ 一致的版本 **UNVERIFIED**。以上不依赖该引文，不声称这一指数为新或最优。此处要用的是已给出常数、能在 P196 的模数范围内代入的 (Q2)。

## 7. 把这个输入也交给模型

这项核对不需要在局部底数上重做一次素数分布。**(Q8) 量化的是所有除数。** 对一对阶均整除 $(p-1)/2$ 的局部表，若除了 $O(Z^{.651})$ 个 $p\le Z$ 外都有 $\min(h,g)>\sqrt p,\ D>p^{2/3}$，则对一切充分晚的 (Q1) 仍有**同常数**的 (Q2)。确实 §5 在两条 (Q8) 之外只需再扣掉这些例外。除以 $W$ 后至多 $O(VX^{-.339})=o(\Delta)$，这里用 $d\le X^{.01},\ \Delta\ge200/V$。若例外以外使用原生表，也只须在 §5 原数上加这个误差。舍入之前的余量足够。

因此 [HIGHORDER §8](HIGHORDER.md) 的两对表、[WHOLE §1](WHOLE.md) 和 [THREEQUARTERS §1](THREEQUARTERS.md) 的正反表都满足一致多数的必要检验，包括进程增长的范围。稀疏替换保留原生分布的负表也一样。上述局部表从何时满足 (Q2) 仍可依赖表，不能用原生实例的 $V\ge10^{240}$ 替代各自未有效化的起点。P-WALL-52 的正比例结论对这些表也保留，理由是该文 §5 已从**真实** $p-1$ 的除数排除了整个近半区间，最后只须扣掉相同的小阶例外。
