**有效最小公倍数受控的非互素项，可以按共同导子精确分组。** 把条件模数从 \(Q\) 扩为 \(QB\)，恰好吸收共同导子中整除 \(B\) 的主项。对增长的惯性素数幂链，这给出一个可整块删除的 \(o((\log X)^3)\) 区域。未被读取的共同导子仍有带符号主项，有限复验中两种兼容情形都确实出现。 [原生核心与实际窗口](https://github.com/Samsen879/a303656/pull/1071)

### 有效根与共同导子

保留原窗口 \([X,2X]\)、\(r=10,14\bmod24\) 切片及原生有序异值标签对 \(h,h'\)，包括重数。记 \(\ell(d)=(-1)^{\Omega(d)}\) 当 \(d\) 只有惯性素因子，否则为零。继续使用原展开中的 \(d,e\nmid Q\)，每项乘 \(\ell(d)\ell(e)\)。

在实际纤维 \(n=a+Qj\) 内，令 \(u=d/\gcd(d,Q)\)、\(v=e/\gcd(e,Q)\)、\(g=\gcd(u,v)\)。若两侧单独兼容，分别得到根 \(j\equiv x\bmod u\) 和 \(j\equiv z\bmod v\)。例如
\[
x\equiv \frac{h-a}{\gcd(d,Q)}
          \left(\frac{Q}{\gcd(d,Q)}\right)^{-1}\pmod u.
\]
任一侧不兼容时，下面各项均为零。

设 \(\mathcal C_{Q,a}\) 为此除子对在实际纤维上的中心化配对。设 \(m_a\) 为纤维大小。两个硬端点的地板差给出
\[
\begin{aligned}
\mathcal C_{Q,a}
&=\frac{\mathbf1_{x\equiv z\ (g)}}{\operatorname{lcm}(u,v)}
   -\frac1{uv}+O(m_a^{-1})\\
&=\frac1{uv}\sum_{\substack{k\mid g\\k>1}}c_k(x-z)+O(m_a^{-1}),
\end{aligned}
\tag{1}
\]
其中 \(c_k\) 为 Ramanujan 和。第一行分别保留了真实同点兼容性和两个边际背景。两侧已单独兼容时，同点条件也等价于 \(\gcd(d,e)\mid h-h'\)。第二行用 \(\sum_{k\mid g}c_k(t)=g\mathbf1_{g\mid t}\)，所以不兼容的负主项也保留在分组中。

### 加深投影吸收哪些项

保持同一组原始 \(h,h',d,e\) 和同一个实际粗纤维。记 \(\mathcal C_{QB\mid a}\) 为按实际样本数加权的细纤维余项。若 \(QB\le X/10\)，则一致有
\[
\boxed{\displaystyle
\mathcal C_{QB\mid a}
=\frac1{uv}\sum_{\substack{k\mid g,\ k>1\\ k\nmid B}}c_k(x-z)
 +O(QB/X).}
\tag{2}
\]
在共同完整周期 \(\operatorname{lcm}(B,u,v)\) 上，投影到 \(j\bmod B\) 恰保留既约分母整除 \(B\) 的字符。两侧可相配的字符分母恰为 \(k\mid g\)，因此被吸收的主项正是 \(k\mid B\) 的部分。回到真实窗时，每个细纤维计数各有 \(O(1)\) 的端点误差，细纤维权重与 \(1/B\) 的总偏差为 \(O(B/m_a)\)。这给出 (2)。在实际整数空间上，粗、细协方差之差也恰等于两条除子指示的新增条件均值内积，因而吸收项确实来自投影。

现在冻结粗模数下的选区
\[
\operatorname{lcm}(u,v)\le W,\qquad g\mid B.
\]
对这组**相同索引**在细模数求和，(2) 的主项全消，绝对余量至多
\[
O\!\left((\log X)^4\frac{QB}{X}\tau(Q)^2 W\log^2(2W)\right).
\tag{3}
\]
理由是每对有效周期最多有 \(\tau(Q)^2\) 个原除子提升。最小公倍数恰为 \(m\) 的有序周期对数为 \(\prod_{p^a\parallel m}(2a+1)\le\tau_3(m)\)，故总数为 \(O(W\log^2(2W))\)。这里没有在细模数下重选除子，也没有把符号和当成正的平方。

例如，在上一轮的真首矩对角链中使用 \(Q_j=16\prod_{i\le j}p_i^j\)。若当前已验收层为 \(J(X)\)，取 \(j=\lfloor J(X)/2\rfloor\)、\(Q=Q_j\)、\(QB=Q_{2j}\)。粗层和细层的首矩验收都可沿嵌套纤维向下平均。此时 \(B\) 至少读到每个 \(p_i,\ i\le2j\) 的 \(j\) 层幂，因而覆盖所有
\[
g\le \min(p_{2j},3^j)
\]
的惯性公除子。取 \(W=X/(QB\,\tau(Q)^2(\log X)^4)\)，(3) 为 \(O((\log X)^2)\)。这处理了**有效周期不互素**且共同导子已被增长投影读完的短最小公倍数区。仍缺的是未被读完的共同导子之带符号总和，以及长最小公倍数区。

### 原生兼容与不兼容复验

取 \(X=2^{17}\)、粗纤维 \(n\equiv10\bmod48\)。两对标签分别为 \((34,6586)\) 和 \((34,106)\)，均来自切片 \(10\) 的双支撑块。取 \((d,e)=(63,441)\)，得到 \((u,v,g)=(21,147,21)\)。第一对同点兼容，第二对不兼容。加深因子 \(B=3\) 只吸收 \(k=3\)，而 \(B=21\) 吸收所有非常数共同导子。表内核尚未乘共同的符号 \(\ell(63)\ell(441)=-1\)。


Run `python3 -I -S -B replay.py` for actual compatible and incompatible labels at all three depths.
