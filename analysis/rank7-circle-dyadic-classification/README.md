**原 circle chart 的二进条件已完整分类。** 对既约非零半径 \(s=a/b\)，原 chart 在 \(\mathbb Q_2(S)\) 上是高斯范数，当且仅当
\[
\boxed{b\ \text{为奇数，且}\quad a\equiv0\pmod4.}
\]
这与高度无关。奇分母、奇分子的情形在模 \(4\) 就失败。分子恰被 \(2\) 整除的情形通过模 \(4\)，在模 \(8\) 失败。分子被 \(4\) 整除时确有二进提升。原始 832 位 \(C\) 仍为 **UNKNOWN**。

### 从域平方条件到模 \(8\)

保留原多项式
\[
G(Y)=Y^{27}-Y^{20}+A,\quad F(T)=G(T^2),\quad
A=3^{540}-3^{113}+7986363,
\]
以及 \(T_0=5^5,\ D=441\cdot39929,\ C=F(T_0)/D\)。设 \(G(\beta)=0,\ \alpha^2=\beta\)。在两个二进分量中，所需的平方
\[
(\alpha-T_0)^2-s^2=(x+y\alpha)^2
\]
等价于找到一个平方单位 \(w=x^2\) 满足
\[
w^2+(s^2-T_0^2-\beta)w+\beta T_0^2=0
\]
并令 \(y=-T_0/x\)。这里的单位论断用于 \(s\in\mathbb Z_2\)。偶分母另由上一轮的模 \(4\) 证书排除。

\(G\bmod2\) 的两个不可约因子次数为 \(8,19\)，对应两个非分歧分量。复验还逐分量确认 \(\beta\) 和 \(-\beta\) 都不是模 \(4\) 平方。因此两个分量中加入 \(\alpha\) 后仍不含 \(i\)，上述域平方条件恰好是各零点纤维所需的条件。极点阶数为偶数，常数条件也通过，因为 \(C\equiv1\pmod8\) 本身在 \(\mathbb Q_2\) 中是平方。

在 \((\mathbb Z/8)[Y]/(G)\) 中，二次式的导数模 \(2\) 是单位。每个模 \(2\) 候选 \(w\) 因而有唯一的模 \(8\) 提升。设 \(x_0\) 是 \(w\) 的模 \(2\) 平方根的系数提升。先要求 \(w\equiv x_0^2\bmod4\)，再解
\[
z^2+x_0z=(w-x_0^2)/4\pmod2.
\]
这正是 \(w=(x_0+2z)^2\bmod8\) 的条件。由于 \(x_0\) 是单位，模 \(8\) 平方根可由 Hensel 引理提升。

| 奇分母半径 | \(s^2\bmod8\) | 模 \(2\) 候选数 | 通过模 \(4\) | 通过模 \(8\) |
|---|---:|---:|---:|---:|
| \(4\mid a\) | 0 | 4 | 1 | 1 |
| \(v_2(a)=1\) | 4 | 4 | 1 | 0 |
| \(a\) 为奇数 | 1 | 4 | 0 | 0 |

在 \(s^2\equiv4\pmod8\) 的唯一模 \(4\) 分支，平方提升条件化为剩余域上的 Artin–Schreier 方程。其右侧 \(1/(\bar\beta+1)\) 在次数 \(8\) 的分量中绝对迹为 **1**，在次数 \(19\) 的分量中为 **0**。因此该行的失败具体发生在次数 \(8\) 的分量。

### 字面反控与复验

取 \(s=407484=4\cdot21^3\cdot11\)。它通过 \(2,3,7,11\) 的完整局部范数测试，但其全局必要乘积 \(F(T_0+s)F(T_0-s)\) 严格落在两个相邻整数平方之间。这个反控区分了局部可提升与全局恒等式。它也不改变原 \(C\) 的判定。

See `verify.py`.

复验通过。没有从这些辅助参数的排除或局部提升得到原 \(C\) 的奇赋值惯性素因子或整数高斯坐标。

Uses #1527 for even denominators. Root independently replayed all three odd-denominator residue classes and exact Artin–Schreier components. For each odd control prime p, v_p(s)>v_p(F(T)) makes v(s)>v(α−T) at every zero fiber (all F roots are integral), so the local fiber expression differs from (α−T)² by a square unit. The global cofactor C itself is not decided.
