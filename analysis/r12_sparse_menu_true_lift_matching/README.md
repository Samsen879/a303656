# Exact sparse-menu matching for true shared-target Hensel lifts

**得到一个精确匹配判据，以及一个六行最小反例。** 反例有六个不同掩码，每行预先给定两个真实 \(3,5\) 标签。六行无法共用一个提升，但删去任意一行后，都能在同一高度区间内构造实际整数、两条平方和锚点和其余五行的精确奇赋值。

### 任意有限菜单的精确判据

固定锚点 \(A,B\)、参考标签 \(C\) 和惰性素数 \(p_i\)。设
\[
K=1+(B-A)/2,\qquad f(u)=A+u^2+(K-u)^2.
\]
假设每个 \(p_i\) 上 \(f(u)=C\) 都有单根。选定一组单根并令 \(P=\prod_i p_i\)，沿 \(u=u_*+Pk\) 走，则
\[
\delta_i=\frac{f(u)-C}{p_i}\pmod{p_i}
\]
是 \(k\bmod p_i\) 的可逆仿射函数，斜率为 \((P/p_i)f'(u_*)\)。所以 CRT 给出全部提升数字组合。若保留 \(v_{p_i}(n-C)=1\)，数字域就是 \(D_i=\mathbb F_{p_i}^{\times}\)。

对指定掩码 \(J\) 的任意候选标签 \(S\)，先核验 \(\{i:S\equiv C\pmod{p_i}\}=J\)。通过后，它在每个 \(i\in J\) 只禁止一个数字
\[
\gamma_i(S)=(S-C)/p_i\bmod p_i.
\]
选项可用恰当且仅当所有这些禁值都避开。这个判据允许任意有限指数对列表。

对每个数字向量 \(\delta\)，建立二分图，左边是需求行，右边是**实际标签值**，边表示该标签在此提升下可用。若要求各行使用不同标签，最多可同时完成的行数为
\[
\boxed{\displaystyle
\max_{\delta\in\prod_i D_i}\ \min_{U\subseteq R}
\bigl(|R\setminus U|+|N_\delta(U)|\bigr).}
\]
内层是 Hall 缺额公式。若需求掩码互异，同一标签只能通过其中一个模 \(p\) 筛选，因此不存在跨行标签冲突。此时还有直接的失败证书：对一行的每个选项各挑一个使它失败的坐标，丢掉相互矛盾的赋值，剩下的部分赋值定义该行的失败柱集。全体行的失败柱集覆盖数字空间，当且仅当没有公共提升。

一个有用的降维情形是：只有最小数字域的大小不超过总行数。固定该轴的数字并完成匹配后，其他轴各自至多删去总行数那么多数字，因此必有余量。特别地，若行数等于唯一最小域的大小，且掩码互异、菜单非空，则失败当且仅当每行都在这条轴上固定禁止一个数字，且各行禁值刚好分割整个域。证明是从每行任取一个选项：只有这条轴可能被耗尽，任意两行若能选到相同禁值，就能留出一个数字。

### 六行真标签反例

取 \(p_i=(7,11,47,59)\)、\(t=20010\)，沿用锚点 \(A=3^{t+3}+5^t,\ B=3^{t+1}+5^{t+2}\)，取 \(C=3^{t+4}+5^{t+6}\)。下表的选项 \((E,h)\) 表示真实标签 \(3^{t+4+E}+5^{t+6+20010h}\)。

| 掩码 | 两个预定选项 | 两选项共用的模 7 禁值 |
|---|---|---:|
| \(7,11\) | \((30,0),(120,1)\) | 1 |
| \(7,47\) | \((1656,0),(276,1)\) | 2 |
| \(7,59\) | \((174,0),(348,1)\) | 3 |
| \(7,11,47\) | \((1380,0),(4830,1)\) | 4 |
| \(7,11,59\) | \((4350,0),(870,1)\) | 5 |
| \(7,47,59\) | \((4002,0),(48024,1)\) | 6 |

每行的两个选项在至少一个辅助素数上的禁值不同。六行穷尽 \(\mathbb F_7^\times\)，所以无论选哪组单根，都不能在 \(v_7(n-C)=1\) 下全部通过。删去第 \(d\) 行后，取 \(\delta_7=d\)，再在其他三轴避开至多五个禁值即可。因此最优值恰为五，六也是该面板上互异掩码出现这种失败的最小行数。

复验还给出一个边界正控：允许 \(\delta_7=0\) 后，同一高度内确实有整数通过六行，且 \(v_7(n-C)=2\)。这说明六行障碍依赖参考标签的一阶条件。

下面的标准库代码核验原始标签、六次删行和边界正控。每次都在 \(X<n<2X\)、\(X=5^{136076}\) 中生成真坐标。


Run `python3 -B verify.py` to reconstruct the raw labels and the seven actual common-height controls, plus an exhaustive independent check over the 160,080 digit vectors. For the outer maximum, the only arithmetic freedom used is the common coordinate \(u\) on a tuple of simple residue roots; CRT controls its next digits together. A fixed permissible lift class repeats modulo the product of the squared primes and hence can be moved into a sufficiently large increasing-branch interval. All selected labels must be below the targets.

Distinct right vertices in the matching are actual label values, not exponent syntax. This statement does not enforce injective exponent axes beyond what the specified admissible option list imposes. If a target is prescribed independently of this choice, it fixes the digit vector and only the inner matching remains relevant.
