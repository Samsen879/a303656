# Literal H91: output lower bound for explicit integer Bézout multipliers

This is an output-format obstruction for the original scalar rows alone. It neither determines G nor rules out compressed multiplier certificates or an algorithm returning only G. The exact input values, 29 divisor, and coprimality checks are in the standard-library checker.

**两个字面粗 \(G\) 都有无条件的 Bézout 证书宽度下界。** 即使允许把三条输入保留为算术电路，只要输出要求给出普通二进制整数 \(x,y,z\)，使
\[
xU_0+yA+zB=G,\qquad G=\gcd(U_0,A,B),
\]
至少一个乘数就需要超过 \(2^{762}\) 位。这个结论对实际 \(G\) 成立，无需假定 \(G=1\)。从两个谱范数中先剔除已知的固定因子后，下界仍成立。两个粗 \(G\)、其全顶块及 \(H_B\) 仍未求值。

### 固定因子使实际 \(G\) 严格小于两条谱行

令 \(A(h),B(h)\) 为把两条原谱范数的指数 \(d\) 换成 \(h\) 所得的整数。对于 \(h=1,29\)，由于 \(d/h\) 与 \(3\cdot5\cdot11\) 互素，\(D_{d/h}\) 置换相应的原始圆分迹根。首一多项式整除因此给出 \(A(h)\mid A(d)\)、\(B(h)\mid B(d)\)。

用字面 \(d\) 验证，这些固定因子全部与 \(U_0\) 互素：

| 谱行 | \(h=1\) 位长 | \(h=29\) 位长 |
|---|---:|---:|
| \(A\)，\(a=1\) | 188 | 5425 |
| \(A\)，\(a=2\) | 936 | 27125 |
| \(B\) | 468 | 13563 |

因此可以精确剔除 \(A(1),B(1)\)，不改变任何共同深度。即使剔除后，\(h=29\) 的剩余因子仍保证 \(G\) 至多是较小谱行的三分之一。这里用了已覆盖的库存因子 29，未扩展素数面板。

### 为什么普通整数证书仍然巨大

设两条外侧谱根的共同绝对值为 \(\rho\)，则 \(221<\rho<224\)。对于私有迹多项式 \(f\)，若其次数为 \(j\le20\)，每个根都在 \([-2,2]\)，所以
\[
\tfrac12\rho^{3dj}<|f(D_{3d}(\theta))|<2\rho^{3dj}.
\]
两块的私有次数分别为 \((4,10)\) 和 \((20,10)\)。记
\[
L=\left\lfloor\frac{93d}{4}|j_A-j_B|\right\rfloor .
\]
因 \(221^4>2^{31}\)，两个谱范数之比超过 \(2^{2L-4}\)。\(U_0\) 与较大谱范数的比值更大。

在任一显式 Bézout 式中，取乘数非零的最大行。它的贡献至少等于该行本身。若三个乘数均至多 \(2^{2L-6}\)，其余两行合计无法抵消最大行的一半。目标 \(G\) 却小于最小行的一半，矛盾。剔除 \(h=1\) 因子后，谱比值最多损失 936 位，同一证明仍给出乘数大于 \(2^{2L-942}\)。用字面 \(d\) 核算，这仍要求超过 \(2^{762}\) 位。


Run `python3 -I -B check.py` to reproduce the actual fixed-factor controls. The bound compares the full literal scalar rows analytically; the small h=1 controls are not substituted for the literal h=d instance.
