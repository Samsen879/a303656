**固定每块的分隔坐标预算时，覆盖全部惯性尾行需要 \(\Theta(Y/\log Y)\) 个块。** 即使每块可以自行选择冻结哪些素数、冻结到任意深度，甚至按目标改变选择，这个阶数也成立。另一个结论是，单块能容纳的行数一致为 \(o(Y/\log Y)\)。在原截点 \(35801\) 的原生对照中，36 行里单块恰能容纳 34 行。允许按目标选行后，原模 \(216\) 切片的 152 个实际目标仍全部有严格正的遗漏边缘质量。

### 固定坐标预算的覆盖定理

设 \(a_p=\operatorname{ord}_p(3^{16})\)、\(b_p=\operatorname{ord}_p(5^{144})\)。一个块可以选自己的分隔模数 \(G,H\)，但要求块内各 \(a_p/\gcd(a_p,G)\) 两两互素，各 \(b_p/\gcd(b_p,H)\) 也两两互素。假定第一轴的 \(G\) 最多含 \(s\) 个不同素因子。下界只用第一轴，对第二轴没有额外预算要求。

取 \(s+1\) 个不同的奇素数构成集合 \(L\)，避开原前缀的坐标支持 \(F_0=\{3,5,7,11,23,29\}\)。令 \(\mathcal W_L\) 由 \(p>71\) 的惯性素数组成，要求 \(p-1\) 避开 \(F_0\)，并且对每个 \(\ell\in L\) 有
\[
p\equiv1\bmod\ell,\qquad 3^{(p-1)/\ell}\not\equiv1\bmod p.
\]
略去有限个分歧素数。每个 \(p\in\mathcal W_L\) 都有 \(\prod_{\ell\in L}\ell\mid a_p\)，因为 \(\ell\) 为奇数，取 \(16\) 次幂不会去掉该因子。每块至少漏冻某个 \(\ell\in L\)，因此**至多容纳一条 \(\mathcal W_L\) 行**。原前缀读取的坐标在 [#438 的固定版本](https://github.com/Samsen879/a303656/blob/264daa8/analysis/tilted_tail_blocks/README.md) 中给出。

该族在素数中的密度为
\[
\delta_L=\frac1{2\prod_{\ell\in L}\ell}
          \prod_{q\in F_0}\frac{q-2}{q-1}.
\]
证明令 \(E=\mathbb Q(\zeta_M)\)，其中 \(M=4\prod_{q\in F_0}q\prod_{\ell\in L}\ell\)。对每个 \(\ell\)，\(\mathbb Q(\zeta_\ell,3^{1/\ell})\) 的 Galois 群为 \(C_\ell\rtimes(\mathbb Z/\ell)^\times\)。Eisenstein 给出其中的 \(\ell\) 次扩张，交换子群为全部平移，故该域与 \(E\) 的交恰为 \(\mathbb Q(\zeta_\ell)\)。这些扩张在 \(E\) 上的次数分别为不同的素数 \(\ell\)，合成时次数相乘。给定 \(p\equiv1\bmod\ell\) 的圆分坐标后，\(\ell\) 个平移中有 \(\ell-1\) 个满足非幂条件。再计入模 \(4\) 和 \(F_0\) 的筛选即得密度。这里对每个固定 \(s,L\) 只使用一个固定数域。 [Lagarias–Odlyzko 的无条件 Chebotarev 素数定理](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=5)

所以全覆盖至少需要 \((\delta_L+o(1))Y/\log Y\) 个块。只覆盖 \((Y/2,Y]\) 内的全部行，也至少需要 \((\delta_L/2+o(1))Y/\log Y\) 个。单行成块给出同阶上界。

同一计数还给出**单块一致密度零**。取任意有限奇素数池 \(L'\)，这次无需排除 \(F_0\)。记 \(B_\ell(p)\) 为上述模 \(\ell\) 与非幂条件的指示。在惯性素数上，固定池的联合极限律是参数 \(1/\ell\) 的独立 Bernoulli 律，来自同一个圆分与 Kummer 计数。若一行满足 \(\sum_{\ell\in L'}B_\ell(p)>s\)，它必有一个未冻结的 \(\ell\)。每个这样的 \(\ell\) 在块内至多出现一次，故这类行至多 \(|L'|\) 条。其余行占全部惯性素数的极限比例至多
\[
\Pr\left(\sum_{\ell\in L'}B_\ell\le s\right)
\le e^s\prod_{\ell\in L'}\left(1-\frac{1-e^{-1}}{\ell}\right).
\]
先固定 \(L'\) 令 \(Y\to\infty\)，再扩大 \(L'\)，右侧趋于零。这个极限顺序允许分隔模数随 \(Y\) 任意变动，同时没有给出 \(s=s(Y)\) 增长时的统一速率。

### 实际目标上的自适应遗漏

固定核心相位和模 \(216\) 切片。令 \(J\) 为 \(X<n\le2X\) 中切片的实际目标数，\(e_p(n)=\frac p{p+1}\Pr(I_p=1)\) 为**额外冻结前**的原前缀加权边缘扣减。在 \(\mathcal W_L\) 上，阶与前缀坐标互素，故该概率就是原相位下的边缘命中率。对每个目标允许自适应选用至多 \(K\) 个块。记 \(\mathcal U(n)\) 为这些块未覆盖的行。对 \(3\le Z<Y\)，有
\[
\begin{split}
\frac1J\sum_n
  \sum_{\substack{p\in\mathcal W_L\cap\mathcal U(n)\\Z<p\le Y}}e_p(n)
\ \ge\
&\sum_{\substack{p\in\mathcal W_L\\Z<p\le Y}}\frac1{p+1}
-\frac YJ\\
&-\sqrt{\frac{4K(1+Y/J)}{\sqrt Z}
             \left(1+\frac{16\log3}{\log Z}\right)}.
\end{split}
\]
每个 \(p\) 在实际切片上的余类计数与 \(J/p\) 相差至多 \(1\)，而 \(\sum_{t\bmod p}e_p(t)=p/(p+1)\)。这给出第一行的误差。每个目标至多保留 \(K\) 条见证行，故 Cauchy–Schwarz 把保留质量控制在 \(\sqrt{K\sum_p e_p(n)^2}\) 内。给定第二轴后第一轴至多有一个命中值，故模 \(p\) 的均匀二阶矩至多 \(1/(p a_p)\)。在 \((y,2y]\) 中，精确阶 \(d\) 的素数乘积整除 \(3^{16d}-1\)。对 \(d\le\sqrt y\) 求和得到 \(16\log3/(\sqrt y\log y)\)，对 \(d>\sqrt y\) 直接计数得到 \(1/\sqrt y\)。再按二进区间求和，并用实际余类计数乘上 \(1+Y/J\)，即得根号项。

例如 \(Y=o(J)\)、\(Z=\lfloor Y^\theta\rfloor\)、\(0<\theta<1\) 固定，且 \(K=o(Y^{\theta/2})\) 时，实际切片遗漏质量的下极限至少是 \(\delta_L\log(1/\theta)>0\)。这项下界容许**根据实际目标选择最有利的行**。它衡量原前缀边缘扣减的遗漏，尚未控制漏行在完整乘积中的作用。

### 原截点复验

在 \(Y=35801\) 取 \(L'=\{13\}\)，得 36 条原生行。冻结两轴的模 \(13\) 坐标后，余下冲突图恰有两条不相交的边
\[
(443,34919),\qquad(26183,29147).
\]
它们的第一轴公共阶分别为 \(13\cdot17\) 和 \(13\cdot19\)。第一轴只允许冻结一个素数时，不选 \(13\) 至多保留一行，选 \(13\) 则每条边至少漏一个端点。因此单块上限恰为 34，两块即可覆盖这 36 行。

在原窗口 \(2^{15}<n\le2^{16}\)、\(n\equiv11\bmod216\)、相位 \((0,0)\) 上，逐目标最小遗漏恰等于两条边各自较小的 \(e_p(n)\) 之和。以下标准库脚本计算实际 152 个值，并核对精确平均。

### Replay

Run `python separator_capacity.py`. The bound on omitted mass is an accounting bound for actual prefix-weighted marginals, not a claim about the product effect of omitted rows.
