# A density obstruction for the exact original Maynard weight on two native families

**把两族合在一起、使用全部可容许小素数类，仍有严格的密度障碍。** 对原 Maynard 权，归一化四阶损失有两个可分开的来源。第一是 \(W\) 内联合禁根造成的硬支撑损失。第二是在已经通过 \(W\) 的目标中，平方权仍把几乎全部质量压到一个稀疏集合上。第二项本身就有 \(\exp(\Omega(k\log\log X))\) 的损失，与上一轮 Cauchy 预算的指数同阶。

### 原生两族与硬支撑

固定任意一个模 \(7\) 子单元 \(a\)，仍取 \(n\equiv11\bmod216\)。用 \(d=5,23\) 两族，各取 \(k/2\) 个连续的 \(c=c_0+6i\)，其中 \(c_0\in\{4,6,8\}\) 选到两族的标签都不等于 \(a\bmod7\)。取 \(k\) 为偶数且 \(k\asymp L^{1/5}\)，其中 \(L=\log x\)，\(x\asymp X/1512\) 为实际线性变量的窗长。商仍是上一轮的 \(168j+b_i\)。两族标签互异，因为若跨族等值，等式一边的三进赋值至少为 \(4\)，而 \(v_3(5^{23}-5^5)=3\)。

模 \(3,7\) 所有商恒为单位。对其他惯性素数，每族的标签落在一个非零平方子群的平移中，两个平移的并至多有 \(p-1\) 个读数，故联合可容许。记 \(\nu(p)\) 为**并集**根数，\(g_p=\nu(p)/p\)，并记全部可容许 \(W\) 类的比例为
\[
Z=\prod_{p\mid W}(1-g_p),\qquad
W=\prod_{\substack{p\le y=2L^{1/3}\\p\equiv3(4),\ p\ne p_0}}p.
\]
在 \((y/2,y]\) 中，至少有 \(\gg y/\log y\) 个惯性素数满足 \(\operatorname{ord}_p(3^6)\gg\sqrt y\)。这是实际阶计数，因为阶不超过 \(d\) 的这些素数都整除 \(\prod_{j\le d}(3^{6j}-1)\)，取 \(d\) 为足够小的固定倍数 \(\sqrt y\) 即可。单族已经给出 \(\nu(p)\ge\min(k/2,\operatorname{ord}_p(3^6))\)。因此
\[
Z\le \exp(-c\sqrt y/\log y).
\]
在实际整数窗内，硬支撑比例为 \(Z+O(W/x)\)，故趋零。这个障碍已经适用于**全部**可容许类的并。

### \(W\) 外的四阶损失来自哪里

令 \(R=x^{1/10}\)。对筛支撑内的素数，\(I_p\) 表示该目标命中联合根，设
\[
h_p=\frac{g_p}{1-g_p},\qquad U_p=\frac{g_p-I_p}{1-g_p}.
\]
原 Maynard 振幅可精确展开为 \(D=\sum_{r<R}\prod_{p\mid r}U_p\)，其中 \(r\) 取允许的平方自由除子。CRT 乘积测度下，\(\mathbb E U_p=0\)、\(\mathbb E U_p^2=h_p\)。记 \(G(t)=\sum_{r<t}\prod_{p\mid r}h_p\)，\(G_p\) 为省去素数 \(p\) 的同一和。

**当一个联合根被读中时，\(U_p=-1\)**。于是振幅中每对 \(r,pr<R\) 精确抵消。这给出按 \(D^2\) 重加权后的精确边际
\[
\boxed{\displaystyle
\mathbb P_{D^2}(I_p=1)
=g_p\,\frac{G_p(R)-G_p(R/p)}{G(R)}.}
\tag{1}
\]
这里一个素数地址只读一次联合根，无论它命中一条标签还是同时命中两族。这就是四阶损失的局部来源。它比四个除子展开中的绝对值上界更具体。

固定 \(0<\delta<4/5\)，取
\[
\mathcal P=\{L<p\le e^{L^\delta}:p\equiv3\bmod4,\ p\ne p_0,\ \nu(p)=k\},
\qquad \lambda=\sum_{p\in\mathcal P}g_p.
\]
被省略的碰撞素数整除非零标签差的乘积，该积对数为 \(O(k^3)\)。它们在 \(p>L\) 上的倒数和为 \(o(1)\)。所以 \(\lambda=(\delta/2+o(1))k\log L\)。Maynard Lemma 7.3 对 \(G(R)\) 和 \(G_p(R/p)\) 一致适用。其素数和偏差为 \(O(k\log L)\)，来自小素数屏蔽及上述标签差；维数为 \(k/2\)。在这一范围，缩短对数长度的代价为 \(O(k\log p/L)=o(1)\)，Euler 端段的代价同样为 \(o(1)\)。所以 \(G_p(R/p)/G(R)=1+o(1)\) 一致成立。由 (1)，重加权后命中 \(\mathcal P\) 中联合根的期望次数只有 \(o(\lambda)\)。 [Maynard，Lemmas 7.3–7.5](https://arxiv.org/pdf/1910.13384#page=12)

### 稀疏性可以在实际窗上核验

令 \(N(j)=\sum_{p\in\mathcal P}I_p(j)\)，\(w_j=\mathbf1_{\{j\bmod W\ {\rm 可容许}\}}D(j)^2\)。上述加权期望可转回实际整数。展开 \(D^2I_p\) 时，模数为 \(W[d,e,p]=x^{1/5+o(1)}\)。对重复出现的 \(p\) 只施加一次根条件。CRT 端点误差在对全部选定 \(p\) 汇总后仍为 \(x^{-4/5+o(1)}\) 的窗平均误差。这来自 \([d,e]\) 的平方自由归属、\(\lambda_{\max}\ll L^{k/2}\) 和根数权的 Euler 乘积；\(|\mathcal P|\le e^{L^\delta}=x^{o(1)}\)。

相反，在**均匀实际目标**上，条件于通过 \(W\)，低根数事件满足
\[
\mathbb P\bigl(N(j)\le\epsilon_x\lambda\mid W\text{ 可容许}\bigr)
\le \exp(-(1-o(1))\lambda)
\]
其中 \(\epsilon_x\to0\) 可取足够慢，使低根数事件承载 \(1-o(1)\) 的 \(w\) 质量。为核对整数窗误差，对 \(t^N=\prod_{p\in\mathcal P}(1-(1-t)I_p)\) 作偶数阶 Bonferroni 截断，取阶数约 \(20\lambda\)。每一项使用真实 CRT，所涉及额外素数积至多 \(\exp(O(\lambda L^\delta))=x^{o(1)}\)，项数和根地址数也为 \(x^{o(1)}\)。总端点误差为 \(x^{-1+o(1)}\)。乘积测度下余下的一项至多 \(\lambda^{r+1}/(r+1)!\)，而 \(\mathbb E t^N\le e^{-(1-t)\lambda}\)。取 \(t=\sqrt{\epsilon_x}\) 即得所述指数。

故实际窗的归一化四阶量满足
\[
\boxed{\displaystyle
\frac{\mathbb E_j w_j^2}{(\mathbb E_j w_j)^2}
\ge Z^{-1}\exp\!\big((\delta/2-o(1))k\log L\big).
}
\]
这是把 Cauchy–Schwarz 用在承载 \(1-o(1)\) 权质量的实际稀疏集合上。由于任意固定 \(\delta<4/5\) 均可取，剥离 \(Z^{-1}\) 后的对数损失除以 \(k\log L\)，其下极限至少为 \(2/5\)。因此仅改良同一权的四阶上界，无法把这条证书推到非稀疏比例。这并不限制稀疏集合之外的真实两平方命中。


For the actual-window transfer, admissibility also gives \(Z\ge e^{-O(k)}\), by splitting at \(2k\) and summing prime reciprocals on \((2k,y]\). Thus normalized CRT errors are still negligible. Comparing the two applications of Lemma 7.3 uses the Euler product on the same range: the extra end segment contributes \(O(k\sum_{R/p<q\le R}q^{-1})=o(1)\) to the logarithm, uniformly for \(p\le e^{L^\delta}\), by Mertens' theorem. Removing \(p\) itself contributes the factor \(1-g_p=1+o(1)\).

Replay finite joint-root, exact marginal, and fourth-moment controls with `python3 -I -S -B verify.py`.
