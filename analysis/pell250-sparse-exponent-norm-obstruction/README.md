# Effective sparse exponent rigidity for fixed Pell +10 formulas

This extends the independent full-grid result [#1191](https://github.com/Samsen879/a303656/pull/1191) without claiming that a rational stitch is globally Laurent on a sparse set. The constants in the finite list may depend on the proposed formula. No isolated target is classified. The argument bounding the gap uses the **actual** nonzero partial sum of a minimal vanishing block, not any signed approximation.

**对原保护 Pell-250 的 \(+10\)，任意固定的有理坐标公式，即使只要求在任意稀疏、耦合的指数集上成立，也只能覆盖有限多个不同的保护目标。** 这里允许任意有限个参数和任意次数的分母。结论用的是单单位幂上的有限抵消定理，无需整张网格上的整数性。没有新增第十项，也没有否定孤立的 \(+10\) 整数范数。

### 稀疏指数定理

设 \(K\) 是实二次域，\(\lambda>1\) 是范数一的代数整数单位。对任何固定的 Laurent 多项式 \(P\in K[X_1^{\pm1},\ldots,X_d^{\pm1}]\)，集合
\[
\{n\in\mathbb Z^d:P(\lambda^{n_1},\ldots,\lambda^{n_d})=0\}
\]
是**可有效列出的有限个仿射整数格的并**。有限个此类方程可联合处理。允许负指数，且不对所关注的稀疏子集施加密度或形状条件。

先清系数分母。设 \(s\) 为项数，\(B\ge1\) 同时界住每个系数在两个实嵌入下的绝对值。在任一零点，把项分成极小消失组。对一组，按指数值 \(E_1\ge E_2\ge\cdots\) 排序。将前 \(j\) 项除以 \(\lambda^{E_j}\)，所得非零代数整数 \(S_j\) 的共轭绝对值至多 \(sB\)，因为其各幂次非负，而共轭单位是 \(\lambda^{-1}\)。于是 \(|S_j|\ge1/(sB)\)。剩余项的绝对值至多 \(sB\lambda^{-(E_j-E_{j+1})}\)，故
\[
\lambda^{E_j-E_{j+1}}\le(sB)^2.
\]
所以每组内的指数差只有有限种。枚举项划分和这一有界差值，精确验算每组是否消失，再解对应的整数线性方程，即得上述仿射格。算法有效，但这个证明不给任意大公式一个低成本保证。

### 对 \(+10\) 的严格应用

取 \(\lambda=\beta^M\)，把输出写成 \(\theta=\beta^R Y\)，其中 \(Y=\lambda^k\)、\(k\ge0\)。允许两平方坐标 \(A,B\) 是输入变量和 \(Y\) 的任意固定 \(K\)-有理函数。对每个实际接受的指数元组，只要求分母非零且 \(A^2+B^2=t(\theta)+10\)。清分母后，所有接受元组都在上述有限个仿射格中。若还有拼接的图方程，也可一并加入。

假设其中一个格含有实际接受点，而且在某个格方向上 \(k\) 变化。通过该接受点沿这个方向代入，各变量就变成常数乘 \(U\) 的整数次幂。接受点处的分母非零，保证特化分母不恒为零。清分母后的恒等式在 \(U=\lambda^j\) 的无限多个点上成立，因此在函数域中成立。此时输出 \(\theta\) 是一条非恒定平移幂映射。#938 已排除它的 \(+10\) 有理函数范数公式。故**每个含有效接受点的格上，\(k\) 必须是常数**。有限格只给有限多个不同的保护目标。若提供一套具体坐标公式，保留上述分解中 \(k\) 恒定的格，就得到可审核的有限候选表。 [#938 的一参数障碍](https://github.com/Samsen879/a303656/pull/938/files)

### 真稀疏耦合对照

下面的范数一映射有真分母，且在整个环面上不是单项式：
\[
F(X_1,X_2)=
\frac{2X_2-X_1^2}{2X_2^{-1}-X_1^{-2}}
=X_1^2X_2\,\frac{2z-1}{2-z},
\qquad z=X_2/X_1^2.
\]
在 \(X_i=\lambda^{n_i}\) 上，\(\lambda>2\)。若 \(n_2\ne2n_1\)，则 \(z<1/2\) 或 \(z>2\)，所以 \(F<0\)，无法成为正的保护单位。若 \(n_2=2n_1\)，则 \(F=\lambda^{4n_1}\)。因此原生输出 \(\beta^RF\) 的命中集**恰好**是这条稀疏耦合线，且输出 \(k=4n_1\)。它保住九正和全部 47 负门，作用是检验稀疏拼接的范围。

我重跑了 #213 的冻结检查器，得到 `PASS: 9 integer identities +47 coprime negative blocks`。以下短复验使用同一冻结文件，核对稀疏线的两个实际指数和 \(e=73\) 的精确深度。一般 \(n_1\) 由 \(\beta^M\equiv1\bmod4259^2\) 及原保护周期继承。 [#213 冻结检查器](https://github.com/Samsen879/a303656/blob/2d08e48/analysis/r10_pell_nine_h91/verify_nine.py)

Use [verify_sparse.py](verify_sparse.py) with the #213 frozen `verify_nine.py` placed beside it (SHA-256 `17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06`).

实跑的两行为 `0 0 0 17108403` 和 `1 2 4 17108403`。定理的边界是**固定有限维有理坐标公式、同一循环单位、同一保护轨道**。随指数改变的公式或孤立整数见证仍需另证。未写 GitHub。
