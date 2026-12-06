# Recover original Pell +25 coordinates from a bounded rank-four ideal lattice

**原 #213 的 \(+25\) 可以降到一个四维理想格。** 给定平方内容和取向根后，格中少于 4096 个候选就能保证恢复一对整数坐标，无需再分解余因子。我也证明了一个明确的停点：原 Pell 关系不能通过固定有理式直接合成所缺的 \(-1\) 模根。原字面余因子仍未判定，九正与 47 负的计数不变。

### 取向理想与有界恢复

保持 #213 的实际指数和 \(Z\)。设
\[
C=(t+25)/5,\qquad u=Z^2,\qquad
\alpha=-2-4u+(1+6u)\omega,\qquad
\omega=(1+\sqrt{-11})/2.
\]
在 \(F=\mathbb Q(\sqrt{-11})\) 中，\(N(\alpha)=C\)。本原性给出 \(\gcd(1+6u,C)=1\)，因此
\[
\mathcal O_F/(\alpha)\cong\mathbb Z/C,\qquad
\omega\longmapsto \rho=(2+4u)(1+6u)^{-1}\pmod C .
\]

若给出 \(s^2\mid C\) 和 \(\iota^2\equiv-1\bmod C/s^2\)，令 \(c=C/s^2\)。在 \(L=F(i)\) 中构造
\[
\mathfrak A=(s,\omega-\rho)\mathcal O_L\cdot(c,\omega-\rho,i-\iota).
\]
第一因子承担平方内容，第二因子选择其余素幂的取向。逐素理想比较得到 \(N\mathfrak A=C\) 和 \(\mathfrak A\bar{\mathfrak A}=(\alpha)\)。所需理想运算都是整数矩阵运算。反过来，若 \(C\) 是两平方和，可将所有高斯惯性素数的偶次幂纳入 \(s^2\)，其余部分就有这样的 \(\iota\)。

由上一轮已证的类数 1，\(\mathfrak A\) 有生成元。对其两对复嵌入取长度平方 \(|z_1|^2+|z_2|^2\)。格中任何非零向量的长度平方至少为 \(2\sqrt C\)。用单位 \(10+3\sqrt{11}\) 平衡生成元的两个绝对值后，可取生成元的长度平方至多 \(20\sqrt C\)。因此在这个球中，按最短距离作装箱，候选数至多 \((1+2\sqrt{10})^4<4096\)。找到绝对范数恰为 \(C\) 的格元就得到生成元。

生成元的相对范数可能是 \(-\alpha\)。这个符号也有显式修正：
\[
N_{L/F}\big((1+\omega)+i(2-\omega)\big)=-1.
\]
修正后取到 \(\mathbb Q(i)\) 的相对范数，再乘 \(2+i\)，便恢复原 \(t+25\) 的整数坐标。这个候选数界从**已给定取向理想**开始计算。

### 原 Pell 数据为何没有直接补上模根

将 \(C(Z)=0\) 与原 Pell 关系联立。取 \(\theta=\sqrt{-11}\)，在 \(F\) 中有
\[
q=Z^2=\frac{-9+2\theta}{50},\qquad
r=1+250q=-44+10\theta,
\]
另一支是其共轭。两者有理范数的平方类分别为 \(5\) 和 \(3\cdot11\cdot23\)。

在 \(F(\sqrt{10})\) 上加入 \(\sqrt q,\sqrt r\) 仍得不到 \(i\)：\(q,r\) 的每个非空平方类乘积都有非平方的有理范数，所以不能用它们把 \(-1\) 变成平方。最后还须加入 \(y=\sqrt{(1+\sqrt r)/2}\)。设 \(a=(1+\sqrt r)/2\)。无论 \(\pm a\) 还是 \(\pm a/q\)，从 \(F(\sqrt{10},\sqrt r)\) 取范数到 \(F(\sqrt{10})\) 后，平方类均为 \(-250q/4\)，仍非平方。因此这最后一步也不会加入 \(i\)。

该塔已经包含完整的 Pell 坐标，因为 \(w=Z/(2y)\)。更具体地，令 \(V=y+w\sqrt{250}\)，则 \(10000C\,V^8\) 的分子是
\[
V^{16}+356V^{12}+49286V^8+356V^4+1.
\]
上述塔在 \(\mathbb Q(\sqrt{10})\) 上的次数正好为 16，且不含 \(i\)。故这个分子在 \(\mathbb Q(\sqrt{10},i)\) 上仍不可约。它排除了从这些原 Pell 关系出发的固定有理式取根或统一高斯范数分解。个别实际整数 \(C\) 的取向根仍可能存在。

### 字面首指数复验

使用 #213 的 `verify_nine.py`。以下只做模运算，并核对符号单位和根域证明的平方类数据。[原 #213](https://github.com/Samsen879/a303656/pull/213)



Replay: `python3 -I -S -B verify.py`. The bounded lattice recovery assumes a supplied square part and modular orientation root; these have not been produced for the actual huge cofactor.
