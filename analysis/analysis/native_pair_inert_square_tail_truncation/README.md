**大间距带符号余项可归约到有界惯性平方因子的真实配对。** 把两侧的惯性平方因子截在 \(U\)，同时截断相应的局部扣量，给总余项造成的误差为 \(O(L^3/U)+o(L^3)\)，其中 \(L=\log X\)。两笔尾账分别有绝对界，所以这个归约不要求尾项之间相消。

## 可移植的平方因子截断

沿用 \(71/179\bmod216\) 的实际对数短窗 \(I_r\)，目标数为 \(T\)，所有均值均除以 \(T\)。取原核心标签 \(s=3^c+5^d\)，其中 \(c\ge4\) 为偶数且两幂均不超过 \(X/8\)，保留指数对重数。令 \(\mathcal A\) 为任意有序异值标签对集合，可以直接取此前剩下的大间距区。

记 \(\kappa(a)\) 为正整数 \(a\) **没有惯性素因子**的指示。对每个正整数 \(v\)，有精确分解
\[
b_2(v)=\sum_{\substack{f^2\mid v\\p\mid f\Rightarrow p\equiv3(4)}}\kappa(v/f^2).
\]
若有命中，其 \(f\) 唯一。令 \(W_{s,t}(f,g)\) 为真实窗口中该平方因子支路的归一化配对计数。它逐点要求
\[
n=s+f^2a=t+g^2b\in I_r,\qquad a,b>0,\qquad\kappa(a)\kappa(b)=1.
\]

定义完整局部扣量 \(\mathscr C_r(s,t)\)，常数包括 \(4K^2\)。这里 \(K\) 是 Landau–Ramanujan 常数，\(4\) 来自两侧允许的奇数模 \(8\) 类。对每个惯性素数 \(p\)，局部权是
\[
(1+1/p)^2\,\Pr(v_p(n-s),v_p(n-t)\text{ 均为偶数}).
\]
在 \(p=3\) 处按真实条件 \(n\equiv r\bmod27\) 取概率，其余惯性素数用完整局部周期。记 \(\mathscr C_r(s,t;f,g)\) 为把这两个偶赋值分别指定为 \(2v_p(f),2v_p(g)\) 的支路扣量。于是，一致于 \(\mathcal A\) 和 \(U\ge1\)，
\[
\begin{aligned}
&\sum_{(s,t)\in\mathcal A}
  \left[\mathbb E_{I_r}b_2(n-s)b_2(n-t)-\frac{\mathscr C_r(s,t)}L\right]\\
&\quad=
\sum_{(s,t)\in\mathcal A}\ \sum_{f,g\le U}
  \left[W_{s,t}(f,g)-\frac{\mathscr C_r(s,t;f,g)}L\right]
+O_A\!\left(\frac{L^3}{U}
    +L^4\left(\frac L{\sqrt T}+X^{-1/10}+\frac{\sqrt X}{T}\right)\right).
\tag{1}
\end{aligned}
\]
内层只对惯性素因子组成的 \(f,g\) 求和。所有端点及模 \(216\) 条件都保留在 \(W\) 中。

### 真实计数的尾

若第一侧真实平方因子为 \(f>U\)，则必有 \(f^2\mid n-s\)。在目标索引上，这个条件为空或恰给一个模 \(f^2/(f^2,216)\) 的进程，保留原两端点。对 \(f\le X^{1/10}\)，该进程内再用真实双标签的一阶惯性拒绝上筛，略去 \(p\mid f\) 的筛行。设
\[
S(h)=\prod_{\substack{p\mid h\\p\ge7,\ p\equiv3(4)}}(1+1/p),
\qquad
w(f)=\prod_{\substack{p\mid f\\p\ge7}}(1-1/p)^{-2}.
\]
得到未归一化上界
\[
O_A\!\left(\frac{T}{f^2L}S(s-t)w(f)+\frac{\sqrt T}{f}+1\right).
\]
这里 \(3\) 的兼容性在选进程时精确检验，进程缩放的额外因子至多 \(27\)。其余筛素数与进程步长互素，仍使用原来的模 \(p^2\) 两根计数及有限端点余项。略掉一行所增的逆密度至多 \((1-1/p)^{-2}\)。

对 \(f>X^{1/10}\)，直接数原窗口中的平方整除，逐对总计 \(O(TX^{-1/10}+\sqrt X)\)。另一方面，\(w=1*a\)，其中 \(a\ge0\) 支撑在平方自由整数上，\(a(p)=O(1/p)\)。由 \(\sum a(k)/k<\infty\)，得 \(\sum_{f>U}w(f)/f^2\ll1/U\)。再用已证真实异值对平均 \(\sum_{s\ne t}S(s-t)\ll L^4\)，即可支付第一侧的尾。第二侧同理。

### 局部扣量的尾

对 \(p\ge7\)，在“两侧赋值均偶”的局部条件下，
\[
\Pr(p^{2a}\mid n-s\mid \text{两侧均偶})
\le p^{-2a}\frac{p+1}{p-1}.
\]
因为两侧均偶的无条件概率至少是 \((p-1)/(p+1)\)。在 \(p=3\) 的实际切片上，若均偶条件可行，它的概率至少为 \(1/9\)。两侧都进入模 \(27\) 零类时，先检查模 \(81\) 兼容性。兼容后除去 \(81\)，至少还有一个模 \(3\) 单位类可同时使两侧通过。若仅一侧进入零类，其通过概率为 \(1/4\)。因此 \(3\) 的条件尾也由 \(O(3^{-2a})\) 控制。

这些是**局部扣量的条件概率**。固定异值对后，在该局部乘积测度下，只有有限个素数出现非零平方因子，原因是各行的非零概率为 \(O(p^{-2})\)。故 \(\sum_{f,g}\mathscr C_r(s,t;f,g)=\mathscr C_r(s,t)\) 精确成立。与真实尾相同的 \(w(f)/f^2\) 求和给出
\[
\sum_{\max(f,g)>U}\mathscr C_r(s,t;f,g)
\ll \frac{S(s-t)}U.
\]
无兼容局部解时，各支路扣量均为零。对真实标签对求和并除以 \(L\)，即支付 (1) 的另一笔尾。

## 原生复验和剩余输入

取 \(s=206\)、\(t=74674\)，两轴指数都改变，目标取 \(n=r+216u\)、\(1000\le u<1500\)，截断 \(U=9\)。两个切片的真实联合命中分别为 \(48,50\)，其中平方因子尾分别贡献 \(8,7\)。下列代码也以有限 CRT 周期独立核对局部指定赋值的两级容斥。

Run `python3 -I -B verify.py`. Both native integer pair slices and exact local prescribed-valuation inclusion–exclusion are checked.

剩余的数论输入现在是：对固定 \(U\) 的有限组 \(f,g\)，在原大间距标签平均上，给出 **\(f^2a-g^2b=t-s\) 中两个真实无惯性因子指示与其指定赋值扣量之差**的 \(o(L^3)\) 上界。此输入一旦成立，可由 (1) 再令 \(U\to\infty\)。本轮已经支付大平方因子的真实带符号尾，有限支路的配对主项和实际零率仍未闭合。

Dependencies: #1774, #1782, #1783. The uniform short-window progression sieve and full normalization are mathematical claims for independent review, not consequences of the finite fixtures. No actual large-gap signed bound or zero-rate improvement.
