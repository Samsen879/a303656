# Exact rough-divisor complement and four-factor sign graph

**原标签门下，第一个未消去的粗扇区恰有两枚惰性素数，且每条保留行的约化权都等于 \(+1\)。** 四素数扇区则允许负权。在中间分裂高度，它的权精确等于 \(1-\text{顶点数}+\text{边数}\)，其中边的判定使用原乘积门。以下是逐行结论，未计算这些行的渐近质量。[#1385](https://github.com/Samsen879/a303656/pull/1385)

### 奇偶审计与严格互补门

原目标标签是 \(t=3^c+5^d\)，其中 \(c\ge4\) 为偶数，\(d\equiv5\bmod18\)。因此 \(t\equiv20\bmod27\)、\(t\equiv6\bmod8\)。由 \(n\equiv11\bmod216\) 得
\[
m=(n-t)/9\equiv2\bmod3,\qquad m\equiv5\bmod8,
\]
即 \(m\equiv5\bmod24\)。这里必须用到实际标签门。仅有 \(n\equiv11\bmod216\)、\(9\mid n-t\) 及模 \(7\) 避让，仍不能推出 \(m\equiv1\bmod4\)。

按 #1385 写 \(m=SDJ\)，其中 \(S\) 是分裂部分、\(D\) 是已提出的完整惰性平方、\(J\) 是平方自由粗惰性部分。设
\[
y=\frac K{SD},\qquad z=\frac mK,\qquad yz=J,\qquad
T=\sum_{\substack{d\mid J\\ d<y}}\lambda(d),
\quad \lambda(d)=(-1)^{\Omega(d)}.
\]
原门给 \(\lambda(J)=1\)。不过互补恒等式在两种奇偶下都成立：
\[
T+\lambda(J)\sum_{\substack{d\mid J\\d\le z}}\lambda(d)
=\mathbf1_{\{J=1\}}.
\]
一个端点严格、另一个包含等号，是原硬门的直接结果。

若 \(J>1\)，取任意素因子 \(r\mid J\)，将互补侧的除子成对写成 \(b,rb\)，得到
\[
\boxed{\displaystyle
T=-\lambda(J)
       \sum_{\substack{b\mid J/r\\z/r<b\le z}}\lambda(b).}
\]
这给出了任意粗因子数下的唯一配对。每组只有跨过 \(z\) 才能留下贡献。

### 第一个正扇区与第一个混合符号扇区

在保留区 \(SD<K\)、\(\max P(J)\le z\) 上，\(y>1\)，而 \(J=1\) 与 \(m\asymp X>K\) 矛盾。故原偶数奇偶下，最小可行粗因子数是二。

若 \(J=r_1r_2\)、\(r_1<r_2\)，由 \(r_2\le z\) 得 \(r_1=J/r_2\ge J/z=y\)。所以只有空乘积通过短门，**\(T=+1\)**，包括 \(r_1=y\) 的边界。这一项精确化为对真实方程
\[
Aqp+(s-t)/9=SD\,r_1r_2
\]
的非负计数，仍须保留 \(b(A)=1\)、\(S\) 的完整分裂支撑、两枚粗惰性素数的素性，以及原 \(p\) 窗。没有同一行内的符号可以再配掉它。

若 \(J=r_1r_2r_3r_4\)，任何三素数积都至少是 \(J/r_4\ge y\)。对 \(r_i<y\) 画顶点，对 \(r_ir_j<y\) 画边，并分别记数 \(v,e\)，则
\[
T=1-v+e.
\]
在剩余中间分裂高度 \(SD>K^2/m\) 上，\(y^2<J\)。两条不交的边若都通过门，其乘积就是 \(J<y^2\)，矛盾。因此 \(e\le3\)，并且：

- \(T>0\) 当且仅当 \(v=0\)，或 \(v=3\) 且三个短顶点组成三角形。两种情况下 \(T=1\)。
- \(T=0\) 当且仅当 \(e=v-1\)。
- 其余情形 \(T<0\)，最低为 \(-3\)。

此前保留的 \(S>\exp(L^\delta)\) 对任意固定 \(\delta>0\) 最终保证这一中间高度条件，因为 \(K^2/m\ll L^{2B}\)。这给出了最早两层粗核的精确符号分割。二素数块的真实计数，以及四素数负块能否补偿它，仍未求出。

### 原生控制

同一实际素数进程给出二素数 \(+1\) 与四素数 \(-3\)。第二行再换成模 \(7\) 仍避让的奇指数标签，可核查只凭目标同余会把余量奇偶读错。




输出为 `484091856019235 2 1`、`480764180700155 4 -3` 和 `3368 3`。全程只读。
The original target label condition is an explicit hypothesis in the even sector. Without it the two-parity complement identity still holds. No averaged counting claim is made.
