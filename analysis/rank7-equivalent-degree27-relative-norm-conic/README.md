**原 \(C\) 有一个精确等价的 27 次域范数方程。** 我在两个二进分量上构造了显式模 \(8\) 证书，并证明若取得域中的有理解，只需一次域范数和一次高斯 gcd 就能恢复原 \(C\) 的整数两平方坐标。这个归约未找到域中的全局点，也未找到奇赋值惯性素因子，所以 **\(C\) 仍为 UNKNOWN**。

### 从字面余因子得到等价判据

设
\[
A=3^{540}-3^{113}+7986363,\quad t=5^{10},\quad
G(Y)=Y^{27}-Y^{20}+A,\quad D=441\cdot39929.
\]
则 \(G(t)=DC\)。模 \(2\) 的因子次数为 \(8,19\)，模 \(5\) 为 \(10,17\)，非平凡因子次数不可能同时满足两组约束。因此 \(E=\mathbb Q(\beta)\)、\(G(\beta)=0\) 是 27 次域，且 \(E(i)/E\) 为二次扩张。精确判据是
\[
\boxed{\,C\text{ 是整数两平方和}
\quad\Longleftrightarrow\quad
\exists\,x,y\in E:\ x^2+y^2=t-\beta.\,}
\]

**原 26 次余因子在这里给出赋值隔离。** 字面复验得到 \(\gcd(G(t),G'(t))=1\)。因此对每个 \(p\mid DC\)，模 \(p\) 的已知线性因子 \(Y-t\) 与 26 次余因子互素。前者提升成唯一一个满足 \(v(t-\beta)>0\) 的次数一分量，其赋值恰为 \(v_p(DC)\)。其余分量上的 \(t-\beta\) 都是单位。

在奇素数处，加入 \(i\) 的局部扩张要么分裂，要么是非分歧二次扩张。单位均为范数，非分歧分量只要求赋值为偶数。于是对每个奇惯性 \(p\mid C\)，这个次数一分量**恰好读取** \(v_p(C)\) 的奇偶性。\(D=21^2(100^2+173^2)\) 的贡献已知为范数。

在 \(2\)，模 \(8\) 的显式多项式证书见下。因为 \(t-\beta\) 在两个分量中都是单位，每处分量至少有一个坐标是单位，故模 \(8\) 解可由 Hensel 提升。唯一实根 \(\beta\) 为负，实处也通过。现在对二次扩张 \(E(i)/E\) 应用 Hasse–Minkowski，得到所述等价。 [Hasse 关于任意代数数域上二次型的原文](https://doi.org/10.1515/crll.1924.153.113)

### 从域点恢复原坐标

若取得 \(x,y\in E\)，计算
\[
z=N_{E(i)/\mathbb Q(i)}(x+iy),\qquad N_{\mathbb Q(i)/\mathbb Q}(z)=DC.
\]
第一步是一个 27 次乘法矩阵的行列式。清分母得 \(Z=mz\in\mathbb Z[i]\)，并取
\[
d=21m(100+173i),\qquad h=\gcd_{\mathbb Z[i]}(Z,d).
\]
则
\[
\boxed{\quad Z\big/\bigl(h\,\overline{d/h}\bigr)\in\mathbb Z[i],
\qquad N\!\left(Z\big/\bigl(h\,\overline{d/h}\bigr)\right)=C.\quad}
\]
这里的共轭处理了取向不一致的情形。在任一分裂素数处，\(h\) 先取两侧赋值的交集。若 \(d/h\) 在一侧还有缺额，\(N(Z)\) 被 \(N(d)\) 整除保证 \(Z/h\) 在另一侧有足够赋值。因此 \(\overline{d/h}\mid Z/h\)。单取向素数则由范数整除直接保证。整个恢复过程不需分解 \(C\)。

独立控制取 \(\theta^3=2\)。\(1+\theta^2\) 有显式域坐标 \((1,\theta)\)，其传递范数给出 \(2-i\)，范数为 \(5\)。\(1+\theta\) 的域范数则为 \(3\)，故它不可能是相对高斯范数。取 \(Z=(2-i)^3,\ d=(2+i)^2\) 还验证了上述恢复公式能消去完全相反的一侧取向。

See `verify.gp` or the independent standard-library `verify.py`.

复验通过。应用缺口现在是具体的域方程 \(x^2+y^2=t-\beta\) 的一个全局有理点，或者原 \(C\) 的一个奇赋值惯性素因子。已验证的固定局部证书足以证明归约等价，但尚未填上这个缺口。

Root replayed field irreducibility, the derivative gcd, both mod-8 witnesses and orientation-safe Gaussian division. For y≥0, y^27−y^20≥−1; on the negative axis G is strictly increasing, so its unique real root is negative. Hensel and the quadratic Hasse principle are proof steps, not a computed global point.
