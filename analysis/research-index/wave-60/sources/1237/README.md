# Generalize the Haar peeling budget beyond the half-capacity cutoff

**首次无法只靠「每块至少保留一半」剥完的截止是 \(Y=631\)。** 真实剩余是 \(43,127,211,631\) 四行，最小块容量恰为 \(4/7\)。同一实际种子上有一个纤维只剩 \(3/7\)，所以半量界在这里确实失效。不过，改用该块的准确容量仍可剥完，并给出对所有种子目标、所有相位有效的确定性下界
\[
c_{631}\ \ge\ s_0\,\frac{1572864}{96673577}\ >\ 631^{-9/10},
\]
其中 \(s_0\) 是原 Haar 种子活质量。最后一个不等式使用 \(s_0\ge82/315\)。这是**一个有限截止**上的原生进入证书，尚未得到无穷多个截止。 [原五行种子](https://github.com/Samsen879/a303656/pull/367) · [原私人阶剥除](https://github.com/Samsen879/a303656/pull/1202)

### 剥除定理的核查与加权版本

上一轮的高层剥除成立。删除读取整条 \(\ell^e\) 层的行后，块外相应轴的周期不再含该层，因此块内每行至少有 \(\ell\) 个相容读值。惯性素数上的两个底数都是平方，所以每个读取该层的素数 \(p\equiv1\bmod 2\ell^e\)。当 \(\ell^{e+1}>Y\) 时，块中少于 \(\ell/2\) 行。这给出真实逐纤维的半量下界。反序加回时使用的目标仍是未揭示的独立余数，因为删除顺序只由阶决定。

**加回时不用坚持半量。** 若一个确定性完整删除序列的容量是 \(d_j<1\)，反序加回第 \(j\) 块后的质量比 \(Z_j\) 满足 \(1-d_j\le Z_j\le1\)，且其条件均值为 \(\prod_{p\in B_j}(1-1/p)\)。对 \(z^{-\lambda}\) 在这个区间使用割线，得到
\[
E\!\left[(s_0/c_Y)^\lambda\mid\text{种子}\right]
\le \exp H_\lambda(Y),\qquad
H_\lambda(Y)=
\sum_j\frac{(1-d_j)^{-\lambda}-1}{d_j}
       \sum_{p\in B_j}\frac1p .
\]
零容量按连续极限解释。若在无穷多个确定的二进截止能给出完整删除序列，并对某个 \(\lambda>0\) 有
\[
H_\lambda(Y)\le\lambda(\gamma-\eta)\log Y
\qquad(0<\eta<\gamma<1),
\]
则 Markov 和 Borel–Cantelli 给出这些截止上最终 \(c_Y\ge s_0Y^{-\gamma}\)。配合原路径的进入门即可推出 Haar 正性。**无穷截断上的完整序列和这一预算仍待证明。** 固定正余量 \(1-d_j\ge\epsilon\) 是一个足够条件，因为那时预算是 \(O_{\epsilon,\lambda}(\log\log Y)\)。

### 为什么 631 是第一处，并且确实可以继续

一行的保留状态只在
\[
Y=\max\left(p,\ \max_{\ell^e\text{ 读取层}}\ell^{e+1}\right)
\]
变化。复验检查了从 96 到 631 的全部变化点，包括复合数截止。在 \(631\) 的 28 行保留面板中，合并读者相同的层后有 13 个变量，实际读者图有一个**宽度 2** 的消元序。同一序限制到较早面板及剥除后的子面板仍可使用。

用容量 \(\le1/2\) 剥除，631 是第一处停止。终止四行的 \(u\) 阶都整除种子周期 315，\(v\) 轴只剩共同的模 7 层。删真子块时，块外仍读取这一层。整块容量则是 \(4/7\)。在种子 `566731091`、相位 \((0,5)\) 的 \(u=0,\ v\bmod5=0\) 纤维上，四个实际目标 `30,55,124,22` 命中七个提升中的四个，恰余 `20,25,30`。这证实的是**逐纤维半量界**的失效。加回这一块用 \(3/7\)，与此前合法步骤的保留比例相乘，就得首段的确定性下界。

### 独立复验

下列标准 JavaScript 重算实际阶、全部保留变化点以及第一处停止核心。复验用至多 13 个读者集合的并作独立搜索，并额外核对宽度证书。对任一合法块，该块中的每一行必须释放至少一个层，因此一定是其完全包含的读者集合之并，搜索范围没有漏掉合法块。


The first-cutoff claim is relative to cutoffs starting at 96. Greedy cannot produce a spurious terminal obstruction: intersect the first block of any alternative half-peeling that touches the terminal core with that core. Removing rows outside the core cannot increase its capacity, so this would give a half-block in the certified terminal core, contradiction.

Replay: `node verify.js`.
