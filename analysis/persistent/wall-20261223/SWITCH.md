# 余因子换元：平方根附近的分拆与光滑性

## 1. 结论（P-WALL-31 · PROVED）

在相对模型里反向测试「每个固定 $c>1/2$ 能否都不满足密度一」有一个先决问题。必须有许多**真实**素数，容许两阶都在平方根之上但接近平方根，且联合阶仍足够大。不能用任意整数或按猜想频率分拆 $p-1$。下面的同时供给也把 [NARROW](NARROW.md) 的正比例测试窗再缩小一些。代价是这里固定进程，仅作障碍，**起点未有效化**。

记 $b_\circ=e^{-1/4}/2$。对每个固定整数 $j\ge1$ 取
$$
 \epsilon=10^{-4}/j,\quad \delta=\epsilon\,2^{-100/\epsilon},\quad
 r=b_\circ+\epsilon,\quad a=b_\circ+2\epsilon,\quad
 \zeta=\tfrac14-\epsilon/2,\qquad V=\log X .
$$
下述区间下开上闭。选择素数 $q,\ell$ 与积 $M=q\ell$，
$$
 \begin{split}
   a<\log_X q&\le a+\delta/4,\\
   1/2-a-7\delta/4<\log_X\ell&\le1/2-a-3\delta/2,\\
   1/2-7\delta/4<\log_X M&\le1/2-5\delta/4 .
 \end{split}                                                       \tag{S6}
$$
置
$$
 L_j=\log\frac{a+\delta/4}a\ \log\frac{1/2-a-3\delta/2}{1/2-a-7\delta/4}>0 .
$$

**命题。** 对所有充分大的整数 $X$，取 $(u,v)=(1,3/2)$ 或 $(3/2,2)$。在 $(uX,vX]$ 每个这样的半窗内，至少有 $\epsilon L_j X/(100V)$ 个**互异**素数 $p$ 满足
$$
 \begin{gathered}
 p=1+6MR,\qquad R\text{ 奇},\quad P^+(R)\le X^r,\qquad
 \exists\,d\mid R\text{ 素数},\quad X^{3\delta}<d\le X^{\epsilon/2},\\
 t^2\nmid p-1\quad(t>X^\delta\text{ 素数}),\qquad
 \max_{t\text{ 素}} t^{v_t(p-1)}\le X^{a+\delta/4},\\
 n=(p-1)/2,\qquad F=\prod_{t\le V^{1/8},\,t\text{ 素}}t^{v_t(n)}
                                      \le X^{\delta/10}.
 \end{gathered}                                                    \tag{S7}
$$
特别 $p\equiv7\bmod12$，$q$ 是 $p-1$ 的唯一最大素因子，$q\Vert p-1$，且 $q,\ell,d$ 两两不同。各 $j$ 的 $q$ 区间不交，因 $\delta_{j+1}/4<2(\epsilon_j-\epsilon_{j+1})$。本命题不要求对 $j$ 的起点一致。

因此，对于**每个**固定 $b>b_\circ$，真实 $S_b(X,3)$ 在每个充分晚的窗都有正比例。取 $j$ 使 $a+\delta/4<b$ 即可。不能在 $b=b_\circ$ 取极限后仍主张正比例。新内容是带指定中间除数的同时供给。未声称这里的纯光滑指数在文献中最优。

## 2. 不要求余因子好时的总数

固定 $j$，以下误差均令整数 $X\to\infty$，可依赖 $j$。$\sum_M1/\varphi(M)$ 和 $\sum_M1/M$ 都趋于 $L_j$，由 [GROWTH §2](../n-tail-20261213/GROWTH.md) 的 $\sum_{3\le p\le e^t}(\log p)/p=t+O(1)$ 分部求和。这里及后文每个积分的正下限对固定 $j$ 不变。

数 $(p,M)$，只要求 (S6)、$uX<p\le vX$ 为素数、$p\equiv7\bmod12$ 且 $p\equiv1\bmod M$。这些恰好给出 $p=1+6MR,\ R$ 奇。对数加权再去权，数目为
$$
                  (1+o(1))T,\qquad T=\frac{XL_j}{8V}.             \tag{S8}
$$
这里的 $1/8$ 来自区间长的一半和 $\varphi(12)=4$。为明确 (S8) 的平均所需范围，给出对 [NARROW §2](NARROW.md) 的核对。

* 取 $Q=\lfloor V^{1/9}\rfloor$。引用 [P193 §§1.2–1.3](../n-tail-20261213/SMOOTH.md) 的同一例外奇无平方因子数 $f_*$。若有例外，取 $s$ 为其最大素因子，则 $s\to\infty$。理由同 [MODEL §2](MODEL.md)，任何固定上界只涉及有限个实字符，用 [SYMBOLS §3.1](../n-tail-20261213/SYMBOLS.md) 在 1 的无条件非零结论排除。没有例外就随取 $s>V$ 为素数。因而 $f_*\nmid3$ 可用。P193 §1.3 去平滑的前向差商在 $y=uX,vX$ 一样成立，新增段也在 $[X,3X]$。故这一类中素数总对数 $(v-u)X/4+o(X)$。
* 对 $m=M$ 把 (N2) 的下截参数改成 $\delta$、上截指数 $1/2-\delta$、模数 $B=12$，素数区间改成本半窗。两个因子均大于 $X^\delta$。非平凡导子 $f\mid m$ 仍有 $1/\varphi(f)\le2/f$，按导子收集的外权至多 $2(1+V)^2/f$。在 $D<f\le2D$ 上取 P194 的 $U=X^{\delta/2}$。用其 (P5) 后的估计及 [WINDOWS (A4)](../n-tail-20261213/WINDOWS.md) 的全本原均方，$1/f$ 权下换 von Mangoldt、短段、长段每矩形分别为
  $$
   O(D\sqrt X V^2),\qquad O(12D^2X^\delta V^2),\qquad
   O\big(V^5(X/D+X^{1-\delta/4}+\sqrt X D)\big).
  $$
  替换的区间仍是每一固定长变量所截的一个区间，Fourier 系数及矩形数同 P194。首段从 $D=X^\delta$ 开始，$D\le X^{1/2-\delta}$。计入外权余因子、矩形数和导子分段数后，误差 $O(V^{12}X^{1-\delta/4})=o(X)$。这里需要的是 (N2) 的证明，不是声称其固定参数自动一致。主项因子为 $\sum_M1/\varphi(M)$，去权用 $\log p=V+O(1)$，得 (S8)。

## 3. 换元上筛，先控制非主字符

要从 (S8) 扣掉两种坏 $R$。一是有大素因子，二是没有可用的 $d$。若直接在 $M$ 后再加一个模数，已没有足够的平均范围。以下在**整数** $R$ 上给坏条件非负权，改筛 $1+6q\ell R$。

将 $q,\ell$ 两区间分别用公比 $1+1/V$ 的区间分段，末段可截短。共 $O(V^4)$ 个盒子。每盒下端 $A,B$。把随 $q,\ell$ 变化的 $R$ 区间放大到
$$
       J=(Y_0,Y_1]
       =\left(\frac{uX-1}{6AB(1+1/V)^2},\frac{vX-1}{6AB}\right],
       \qquad Y=Y_1-Y_0=(1+O(1/V))\frac X{12M}.
$$
在一盒中，取依赖 $R$ 的任一 $0\le w(R)\le C_j$，只数奇 $R\in J$。筛限 $z=X^\zeta$，用 [WINDOWS §2.1](../n-tail-20261213/WINDOWS.md) 的单式 Selberg 系数，限 $i\le z$ 无平方因子、$(i,6s)=1$。令 $c_k=\sum_{[i,i']=k}\lambda_i\lambda_{i'}$。所需性质为
$$
 \lambda_1=1,\quad |\lambda_i|\le1,\quad |c_k|\le3^{\omega(k)},\quad
 k\le K=z^2=X^{1/2-\epsilon},\quad
             \sum_k c_k/k\le\frac{3}{(1-1/s)\log z}.             \tag{S9}
$$
所有 $k$ 都无平方因子且与 $6s$ 互素。这里没有把 $1/\varphi(k)$ 当成 $1/k$。平方权逐点非负，素数 $1+6q\ell R$ 均大于 $z$，其上值为 1。展开平方后按单位类 $q\ell R\equiv -6^{-1}\bmod k$ 作字符正交，主字符项为
$$
        \sum_k\frac{c_k}{\varphi(k)}
                  \sum_{\substack{q,\ell,R\ {\rm in\ box}\\(q\ell R,k)=1}}
                              w(R).                               \tag{S10}
$$

**非主项在全部盒中合计 $o(X/V)$，即使先对各个字符和取绝对值。** 令 $m=\ell R$，$b_m=\sum_{\ell R=m}w(R)$。因 $\ell>X^{.10}$ 而 $m\le2X$，$|b_m|\le 11 C_j$。写 $k=fh$，$f>1$ 为导子，诱导字符值中补 $(q,h)=(m,h)=1$ 的示性。对每个 $h$，这两列系数均不依赖 $f$。被 $f$ 整除的素因子由本原字符的零值处理。对 $h$ 的外权之和至多
$$
       \sum_{h\le K\ {\rm sf}}\frac{3^{\omega(h)}}{\varphi(h)}
          \le\sum_{h\le K}d_6(h)/h\le(1+\log K)^6 .                \tag{S11}
$$
$\,{\rm sf}$ 表示无平方因子，$d_k$ 为有序 $k$ 因子分解数。

1. $f\le V^{100}$。因 $s\nmid f$，取 P193 的模 $4f$，同一 $Q$ 在各盒 $q$ 的尺度均满足所需范围。具体地，取整数 $X'=\lfloor A\rfloor$，$Q^8\le\log X'\le Q^{12}$，$f\le e^{Q/100}$，截断点在 $[X',2X']$。P193 §1.3 对非主字符的前向差商连同去高次幂，在这个区间给一致 $O(A e^{-Q/10})$ 对数和。模 $f$ 的本原字符乘模 4 主字符不改所数奇素数。分部求和可去对数。再剔除 $q\mid h$ 至多删两颗。另一端用 $O_j(X/A)$。本段 $f$ 权连字符个数至多 $V^{200}$，乘 (S11) 和盒子数仍为 $o(X/V)$。
2. $D<f\le2D$，$V^{100}\le D\le K$。以 $3^{\omega(f)}/\varphi(f)\le f^{-1+\epsilon}$ 作上界，对固定 $\epsilon$、充分大 $f$ 成立，由 $6^{\omega(f)}\le\tau(f)^3=f^{o(1)}$（[BACKGROUND §2](BACKGROUND.md) 的初等分拆）。两列支撑分别在 $[1,2A]$、$[1,2X/A]$。对本原字符用 Cauchy 和 (A4)，本段在每个 $h$、每盒中至多
   $$
     O_j\!\left(
      D^{-1+\epsilon}\sqrt{X(A+D^2V)(X/A+D^2V)}
     \right)
     =O_j\!\left(V D^\epsilon(X/D+X^{.81}+\sqrt X D)\right).
   $$
   因 $X^{.389}<A<X^{.390}$，混合项的幂确可取 $.81$。首项中 $D^{-1+\epsilon}\le V^{-99}$，末项 $\sqrt X D^{1+\epsilon}\le X^{1-\epsilon/2}$。再乘 (S11)、盒子数及 $O(V)$ 段，仍为 $o(X/V)$。

这里用的是同一盒内 $q$ 与 $\ell R$ 的双线性平均。没有要求筛模数小于 $q$，也不假设带权的 $R$ 在各个单位类中均匀。

## 4. 两个坏条件与主项

权取以下两项之和，$H_X=\sum_{X^{3\delta}<d\le X^{\epsilon/2},\,d\ {\rm prime}}1/d$，$W=V^{100}$，
$$
 w_1(R)=\sum_{\substack{t\mid R,\ t\ {\rm prime}\\X^r<t\le Y_1/W}}1,\qquad
 w_2(R)=\left(1-\frac{1}{H_X}
                   \sum_{\substack{d\mid R,\ d\ {\rm prime}\\X^{3\delta}<d\le X^{\epsilon/2}}}1
         \right)^2 .
$$
它们均一致有界于依赖 $j$ 的常数，因为带重数的 $>X^{3\delta}$ 因子不超过 $1/\delta$，$H_X\to H=\log(\epsilon/(6\delta))>60/\epsilon$。若无可用 $d$，$w_2=1$。若有 $>X^r$ 素因子而未被 $w_1$ 包括，则 $R=Ct$，素数 $t>Y_1/W$，$C\le W$。对这小段，直接固定 $M,C$，以 $b=6MC,\ U=2X/b$ 用 [WINDOWS (A11)](../n-tail-20261213/WINDOWS.md) 的双式 $t,bt+1$。$U\ge e^{16}$，$\log U\ge.49V$。由 $b/\varphi(b)\le 6 C/\varphi(C)\le12(1+\log C)$，总计至多
$$
       O\left(\frac X{V^2}\sum_M\frac1M
                      \sum_{C\le W}\frac{(1+\log C)^2}C\right)=o(X/V).       \tag{S12}
$$
这一步只对真正的素数计数一次，不给平方权误差再加一个不带符号的主项。

**精确到足以穿过有符号系数的误差。** 对盒中每个无平方因子 $k\le K$ 且 $(k,6s)=1$，取 $R$ 奇、$R\in J$、$(R,k)=1$。设
$$
 H_1=\sum_{X^r<t\le Y_1/W,\ t\ {\rm prime}}\frac1t,\qquad
 H_2=\frac{H_X-\sum_{d}1/d^2}{H_X^2},
$$
$d$ 范围同 $w_2$。则有
$$
 \begin{split}
 \sum_R w_1(R)&=\frac Y2\frac{\varphi(k)}k H_1
          +O_j\left(Y(\tau(k)/W+X^{-r})\right),\\
 \sum_R w_2(R)&=\frac Y2\frac{\varphi(k)}k H_2
          +O_j\left(X^\epsilon\tau(k)+Y X^{-3\delta}\right).
 \end{split}                                                       \tag{S13}
$$
第一行对每颗 $t\nmid k$ 计奇倍数，以容斥得主项 $Y\varphi(k)/(2kt)$、误差至多 $\tau(k)$。共有至多 $Y_1/W$ 颗，$Y_1=O(Y)$。去掉 $t\mid k$ 的倒数和至多 $X^{-r}/r$。第二行展开平方，两个不同的素数用乘积，同一个素数只取一次。忽略 $d\mid k$ 的限制时，主系数恰是
$1-2H_X/H_X+(H_X^2+H_X-\sum1/d^2)/H_X^2$。恢复限制至多删 $1/(3\delta)$ 个倒数各 $\le X^{-3\delta}$ 的项，主系数改动 $O_j(X^{-3\delta})$。容斥的端点误差至多 $O_j(X^\epsilon\tau(k))$。因此两个主系数都是盒内**同一常数**，未在系数 $c_k$ 仍有符号时作单边放大。

把 (S13) 代入 (S10)。误差可取绝对值。对多出的 $\tau(k)$ 把 (S11) 的 $d_6$ 换成 $d_{12}$，$W=V^{100}$ 足够。主项中恢复所有 $k$，即解除 $(q\ell,k)=1$，每对 $q,\ell$ 的附加误差为
$$
 O_j\left(Y\sum_{\substack{k\le K\ {\rm sf}\\(q\ell,k)>1}}
                     3^{\omega(k)}/k\right)
          =O_j\left(Y X^{-.10}(1+V)^3\right).
$$
固定其中一个素因子，再对剩下的 $k$ 取调和和即可。所有盒与素数对的 $\sum Y=O(X)$。所以在 (S10) 整体仅损失 $o(X/V)$，剩下的主项才为
$$
   \sum_{\rm boxes}\sum_{q,\ell}\frac Y2(H_1+H_2)\sum_k c_k/k .
$$
由 $Y_1\le X^{.5+2\delta}$ 和 §2 的素数分部求和，
$$
 H_1\le\log\frac{.5+2\delta}r+o(1)
            \le\tfrac14-\tfrac52\epsilon+o(1),\qquad
 H_2\le1/H_X\le\epsilon/60+o(1).                                  \tag{S14}
$$
用 $\log(1+x)\ge x/(1+x)$、$r<.39$、$4\delta<.001\epsilon$ 得第一行所需比较。两者非负，故可用 (S9)。注意
$\sum_{q,\ell}Y/2=(1+o(1))XL_j/24$，这里合计全部盒。由 (S8)–(S14)，两种坏条件中至少一种成立的 $(p,M)$ 数相对 $T$ 至多
$$
       \frac{1/4-5\epsilon/2+\epsilon/60}{1/4-\epsilon/2}
                          +o(1)<1-7\epsilon+o(1).                 \tag{S15}
$$
分母接近 $1/4$，对应于平方权展开后的水平接近 $1/2$。常数 3 由奇数且跳过 3 的筛和恰好补偿 $1/24$ 与 $1/8$ 的比例。

## 5. 最后筛选

在任一 $p-1$ 中，$q>X^{.389}$、$\ell>X^{.10}$ 给每颗至多 $2\cdot10=20$ 对 $(q,\ell)$，因为对应的 $n=(p-1)/2\le X$。下列剔除均为 $o(X/V)$，乘 20 后仍如此。

* 有素数 $t>X^\delta$ 且 $t^2\mid p-1$ 的个数不超过 $\sum_{m>X^\delta}2X/m^2=O(X^{1-\delta})$。
* 对 $t^k>X^{.389}$、$k\ge2$，按 [P195 §3.2](../n-tail-20261213/SMOOTH.md) 高次幂尾和的整数估计，损失 $O(V^2X^{1-.389/2})$。其余幂的条件由 $P^+(R)\le X^r$ 和 (S6) 给出。
* 若 $F>X^{\delta/10}$，必有 $t\le V^{1/8}$ 的某个幂整除 $n$ 且大于 $\exp(\delta V^{7/8}/10)$。对每个 $t$ 用首个超界幂，人数至多 $V^{1/8}X\exp(-\delta V^{7/8}/10)$。

剩下至少 $6\epsilon T$ 对。即使除以 20 也大于 (S7) 要求。证毕。

## 6. 有限检验

本目录 `python3 -I -B -S code/switch.py`。$b_\circ$ 用 15、16 次交错 Taylor 多项式夹在 $(.38940039153570,.38940039153571)$，脚本只用分数。核对 (S6) 的范围和 (S14)–(S15) 余量。在 $z=13,19,23,37,53$ 与 $s=5,13,47$ 的 15 组中，枚举 $q=7,11,43$、$\ell=5,13$、$1000<R\le1140$ 奇的 6300 个带权样本，查 Selberg 平方展开和上界。用到的 118 个不同 $k$ 上复验 (S13) 的两类容斥误差，并以每个非平凡素分量的字符和 $t-2$ 或 $-1$ 复核导子展开，共 49560 个输入，其中 18609 个非单位。

**缩尺半窗。** 用 fibrekit 的素数表和分解。在 $p\equiv7\bmod12$ 中取 $X^{.27}<q\le X^{.39}$，$3<\ell<q$，$X^{.38}<M\le\sqrt X$，$3M\mid n$。再看 $P^+(R)<q,\ (R,M)=1$ 且全部素数幂 $\le X^{.39}$，最后要求 $3<d\le X^{.17}$、$d\mid R,\ d^2\nmid n$。三字母都取素数。每格依次为本类素数数、初选对数、光滑等三条件后的对数、增加 $d$ 后的对数、最后互异素数数。此处第二个素因子区间、$M,d$ 的截断专为缩尺选取，未验证天文起点上的渐近误差。

|$\log_2 X$|前半|后半|
|---:|---:|---:|
|14|206，11，4，0，0|202，9，1，0，0|
|16|737，63，18，3，3|706，46，8，0，0|
|18|2577，310，100，36，23|2537，318，95，33，22|
|20|9310，1546，550，191，131|9049，1531，487，146，98|
|22|33888，6659，2484，1298，812|33164，6442，2311，1230，762|
|23|64944，12567，4843，2477，1530|63549，12401，4443，2128，1314|
