给出一个**精确计算单素数截断二阶误差的稀疏算法**。它保留实际高度窗、同值标签的重数和带符号交叉项，无需枚举整张素数幂周期，也无需逐标签配对。在原生 \(71/179\bmod216\) 两个切片上，逐目标复验表明，交叉项占二阶差异的大部分。

## 精确二阶算法

写目标为 \(n=r+qk\)，其中 \(k\in[A,B]\cap\mathbb Z\)，\(p\nmid q\)。对标签 \(s=9^i+25^j\)，正剩余与深度 \(d\) 的整除条件分别为
\[
k\ge t_s=\max\!\left(A,\left\lfloor\frac{s-r}{q}\right\rfloor+1\right),
\qquad
k\equiv a_{s,d}=(s-r)q^{-1}\pmod{p^d}.
\]
因此每个读数写成一个带符号事件 \((t,d,a,w)\)，表示在真实尾窗 \([t,B]\) 上给该余数类加权 \(w\)。若标签还有自己的右端点 \(u<B\)，在 \(u+1\) 加入同余类的相反权重即可。相同数值标签可合并，但权重须相加。

令 \(V\) 为已插入事件的和。按启用点顺序插入 \(wI\) 时，
\[
\Delta\sum_k V=w|I|,
\qquad
\Delta\sum_k V^2=2w\sum_{k\in I}V(k)+w^2|I|.
\]
对新事件 \((t,e,a,w)\)，旧事件已全部在 \(t\) 或更早启用。深度 \(d<e\) 的旧类只有 \(a\bmod p^d\) 能相交，交集正是新事件的同余类。深度 \(d\ge e\) 时，只取满足 \(b\bmod p^e=a\) 的旧类。其端点计数为
\[
\#\{k\in[t,B]:k\equiv b\bmod p^d\}
=\left\lfloor B/p^d\right\rfloor-\left\lfloor(t-1)/p^d\right\rfloor
+\mathbf1_{b\le B\bmod p^d}-\mathbf1_{b\le(t-1)\bmod p^d}.
\]
所以每个深度只需总权重和两次前缀权重查询。按 `(祖先深度, 实际深度, 祖先余数)` 编组，在实际出现的余数上建压缩 Fenwick 树。若事件数为 \(M\)、最大深度为 \(D\)，时间为 \(O(MD\log(2M))\) 次算术操作，空间为 \(O(MD)\)。这里没有把大整数运算视作常数位复杂度结论。

## 它能控制的真实 Boolean 差异

对正剩余 \(m\)，
\[
\sum_{d=1}^{D}(-1)^{d+1}\mathbf1_{p^d\mid m}
=\min(v_p(m),D)\bmod 2.
\]
取偶数截断 \(D_0\)，并将 \(D\) 取到覆盖窗内最大剩余。记浅层奇赋值拒绝计数为 \(S\)，被浅层漏掉的奇赋值拒绝计数为 \(E\)。用上述算法分别算 \(S,E,S+E\)，便可精确获得 \(\sum E^2\) 和 \(\sum SE\)。尤其
\[
\sum (S+E)^2-\sum S^2=2\sum SE+\sum E^2.
\]

这也给出一个真实两平方过桥。若其他惯性素数门保持精确，仅把 \(p\) 门截在偶深 \(D_0\)，记所得标签计数为 \(U_0(n)\)，真实两平方标签计数为 \(U(n)\)。对非负标签权，
\[
0\le U_0(n)-U(n)\le E(n),\qquad
\#\{n:U(n)=0,\ U_0(n)\ge t\}\le t^{-2}\sum_n E(n)^2\quad(t>0).
\]
因此这是单门的实际零事件误差预算。它还需要其他门的预算，以及对 \(U_0\) 正但很小的目标的控制。多个素数的边际二阶矩不会自动给出其联合误差。

## 原生复验

取 \(p=7\)、\(D_0=2\)、\(2^{14}\le n\le2^{17}\)，枚举所有非负偶指数标签，即 \(9^i+25^j\)。两个切片各有 24 条在窗内启用的标签，完整深度为 6。压缩树计算与逐目标逐标签计数完全一致。下表是未归一化整数和。

| 切片 \(r\) | 目标数 | \(\sum S^2\) | \(\sum E^2\) | \(\sum SE\) | \(\sum(S+E)^2\) |
|---:|---:|---:|---:|---:|---:|
| 71 | 531 | 5678 | 30 | 87 | 5882 |
| 179 | 530 | 5659 | 32 | 100 | 5891 |

还有一个严格的重数边界。固定奇数 \(e>D_0\)，取 \(J\) 条真实标签，固定 \(j\)，让 \(i\) 以 \(\operatorname{ord}_{p^{e+1}}(9)\) 为步长。它们高度互异，但在模 \(p^{e+1}\) 完全重合。把实际目标窗置于最大标签以上，并用 CRT 选取使剩余恰为 \(e\) 阶的目标类，则每个这类目标都有 \(E=J\)。所以即使标签数值互异，真实尾误差也能按 \(J^2\) 进入二阶矩。稀疏算法能精确计入这笔代价。要推出渐近节省，仍需控制完整原生标签在深余数类中的重数，以及跨素数的实际共现。

Replay: `python3 -I -B verify.py`. This implementation uses sparse compressed Fenwick trees, and matches literal brute sums plus 300 deterministic randomized weighted windows. This gives a genuine finite single-gate discrepancy tool, not an all-prime bound.
