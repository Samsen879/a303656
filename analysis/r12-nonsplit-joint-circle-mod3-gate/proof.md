**#679 的固定非分裂矩阵 \(C=\begin{pmatrix}-2&-2\\-1&0\end{pmatrix}\) 在原冻结轨道的所有指数上都可排除。** 对 \(q=79^h\) 的每个深度，Pell 表示和圆范数各自在 \(\mathbb Z_3\) 有解，但不能由同一对坐标实现。另有一个从判别式导出的独立障碍：当 \(h\equiv1\bmod18\) 时，单独的 Pell 范数方程就已无整数解。

### Pell 表示与原范数的交叉

保留原来的 \(A=1+30U^2\)、\(B=5A-4\)。若 \(v_{79}(A)\) 为奇数，\(A\) 已无法表示为二平方和。若 \(v_{79}(A)=2h\)，置 \(q=79^h,\ a=A/q^2\)。对这个 [#679 的矩阵](https://github.com/Samsen879/a303656/pull/679/files)，整数坐标必须满足
\[
x^2+y^2=a,\qquad
(5-8q)x^2+2(q+4)xy+(8q+4)y^2=-4.
\]
令 \(u=8q-5\)、\(\Delta=65q^2-4\)、\(X=ux-(q+4)y\)。第二式精确等价于
\[
X^2-\Delta y^2=4u,\qquad X+(q+4)y\equiv0\pmod u.
\]
整除条件保留了从 Pell 坐标回到原整数格所需的信息。

对每个 \(h\)，都有 \(q\equiv1\bmod3\) 和 \(a\equiv1\bmod3\)。圆方程因此要求 \((x,y)\) 模 3 落在坐标轴上；二次型方程则化为 \(xy\equiv2\bmod3\)，要求两个坐标都为单位。两组余类不相交。圆方程的模 3 根 \((1,0)\) 和二次型方程的根 \((1,2)\) 各自非奇异，所以单独求解两式会漏掉这个冲突。

这一步还排除**所有** \(C'\equiv C\bmod3\) 的动矩阵。更一般地，由于 \(z\bmod3\) 必在坐标轴上，整数矩阵 \(P+C'\) 至少要有一列的平方范数为 \(1\bmod3\)。这正是两条方程模 3 相容的充要条件。

### 独立的分歧范数证书

当 \(q=79\) 时，\(\Delta=405661=73\cdot5557\)，而 \(4u=2508\)。投影后的 Pell 方程要求 \(X^2\equiv26\bmod73\)，但 \(26\) 是非剩余。因此该深度连单独的 Pell 范数都不能实现。

这个障碍还覆盖 \(h\equiv1\bmod18\) 的全部深度。79 模 73 的阶为 36，且 \(79^{18}\equiv-1\)，所以这些深度有 \(q\equiv\pm6\bmod73\)。两种情况下均有 \(73\mid\Delta\)，而 \(u\equiv43\) 或 \(20\bmod73\)，两者都是非剩余。这里的 73 来自 Pell 判别式的精确因子；在 \(h=1\) 时它在二次域中确实分歧。

### 原生对照与复验

原冻结指数 \(k=47\) 保留 \(q=79\)。同一点 \((x,y)=(7,14)\) 在模 31 和模 79 都通过两式，Jacobian 行列式分别为 \(16\) 和 \(21\)，因此两处都可提升到任意深度。全局否决来自上面的范数冲突。

The compatible column condition keeps 56 of the 81 correction residue classes modulo 3, independently checked by `replay.py`. No exclusion of all nonsplit corrections is implied.
