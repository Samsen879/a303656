# Isolate eight full reading conductors and the real short-window frequency collision

**八枚读素数互异的全远轴余项，可以统一扣除所有缺少至少一枚读素数导子的频率。** 对固定倍宽素数盒，这部分在原硬窗、原权下至多为 \(O(VH\mathcal W^2/\log X)\)。剩下的是两个完整四素数导子的联合本原和。它在短窗内有一个可精确计数的近碰撞区，逐频取绝对值时，每个八素数组在该区都留下常数量级的预算。

### 原权下的导子分离

固定四个实际 \(e_i\)、外层 \(D\) 和低模相位。用
\[
I=(L,R]\cap\mathbb Z,\quad |I|=V,\qquad
\Omega=\{(Z,k):1\le k<H,\ Z,Z+k\in I\}.
\]
内层读地址为 \(D'(Y)=\rho+CY\)。外层真实目标仍由 \(4De_i+t\) 检验。设 \(B_j\) 是八个读槽的命中指示，前四个读取 \(Y=Z\)，后四个读取 \(Y=Z+k\)。第 \(j\) 槽的素数为 \(\ell_j\)，满足
\[
B_j=\mathbf1_{\ell_j\mid e_iD'(Y)+w},\qquad \ell_j\nmid Ce_i.
\]
假设这些仿射值在原窗内非零、大小至多 \(X^{O(1)}\)，且每个读槽的素数位于固定倍宽盒 \([P_j,2P_j]\)，\(P_j\ge X^\epsilon\)。保留八素数互异、全远、primitive 和长关系门，以及真实伴侣表与 Vaughan 权。对每个 \((Z,k)\) 和读素数组，以 \(\mathcal W^2\) 上界两地址原权的绝对总重。位移因子 \(1-k/H\) 也可并入原权。 [提升地址与外层硬窗的定义](https://github.com/Samsen879/a303656/pull/948/files)

令 \(b_j=B_j-1/\ell_j\)。在乘上任何实际权之前，有逐点恒等式
\[
\prod_{j=1}^{8}B_j
=\prod_{j=1}^{8}b_j+
\sum_{\varnothing\ne S\subseteq[8]}
\prod_{j\in S}\ell_j^{-1}\prod_{j\notin S}b_j.
\tag{1}
\]
第一项在八枚读素数上都取非零频。其余各项至少有一个零频槽。对任意固定 \(S\)，用 \(|b_j|\le B_j+1/\ell_j\) 展开绝对预算。每个保留命中的槽只能读取某个字面上非零的仿射值，该整数至多有 \(O_\epsilon(1)\) 枚合格大素因子。每个被省略的槽支付
\[
\sum_{P_j\le p\le2P_j}\frac1p\ll \frac1{\log X}
\]
即可，最后一步只用 Chebyshev 素数计数上界。先在原支持上保留所有门，再为绝对上界扩大求和范围。因此 \(S\) 项合计为
\[
O_\epsilon\!\left(VH\mathcal W^2(\log X)^{-|S|}\right).
\]
这给出整个非本原部分的单对数节省。若把素数范围扩大成跨固定幂的整个长区间，以上倒数和一般只能给 \(O(1)\)，固定倍宽条件在这里有实质作用。

### 剩余本原和的近碰撞

设 \(M=\prod_{i=1}^4p_i\)、\(N=\prod_{i=1}^4q_i\) 分别是两地址的读模数，\(U\bmod M,T\bmod N\) 是各自四条逆元根的 CRT 合并。对每个固定素数组，(1) 的首项恰为
\[
\frac{c_M(Z-U)c_N(Z+k-T)}{MN}.
\tag{2}
\]
因为 \(c_p(x)=p\mathbf1_{p\mid x}-1\)，这条恒等式对真正的共址和错址都成立。设 \(G(Z,k)\) 为该数组原权及全部门，含 \(\Omega\) 的零延拓，取
\(\widehat G(\alpha,\beta)=\sum_{Z,k}G(Z,k)e(\alpha Z+\beta k)\)。保留读签名 \(\sigma=\chi_4(MN)\) 后，该数组的本原贡献是
\[
\frac{\sigma}{MN}
\sum_{\substack{d\bmod M,\ (d,M)=1\\ f\bmod N,\ (f,N)=1}}
 e\!\left(-\frac{dU}{M}-\frac{fT}{N}\right)
 \widehat G\!\left(\frac dM+\frac fN,\frac fN\right).
\tag{3}
\]
相位可写为
\[
-\left(\frac dM+\frac fN\right)U-\frac fN(T-U).
\]
因此待估对象同时读取第一个实际 CRT 地址和**同一数组的实际地址差**。按两地址分别取边际会丢失这两个量的联合位置信息。

短窗自身有如下限制。取 \(G=\mathbf1_\Omega\) 作为单独的窗口核控制，令 \(2\le H\le V/4\)。当 \(N/H\) 和 \(M/V\) 都趋于无穷、八枚读素数都趋于无穷时，取居中频率代表元，在
\[
\left|\frac fN\right|\le\frac1{32H},\qquad
\left|\frac dM+\frac fN\right|\le\frac1{32V}
\tag{4}
\]
内有 \(\asymp MN/(VH)\) 对完整本原频率。证明是先数长度 \(N/(16H)\) 内的 \(f\)，再对每个 \(f\) 数长度 \(M/(16V)\) 内的 \(d\)。排除四个素因子的倍数至多删去相应区间长度乘 \(\sum_{p\mid M}1/p\) 或 \(\sum_{q\mid N}1/q\)，另加四个端点单位。

把 \(Z\) 的相位原点移到窗左端后，(4) 内每个频率在整块 \(\Omega\) 上的相位偏移不超过 \(1/16\) 圈，故 \(|\widehat{\mathbf1_\Omega}|\gg VH\)。所以这个近区的绝对频率预算除以 \(MN\) 后为 \(\asymp1\)，与 \(U,T\) 的取值无关。以 \(p_i,q_i\asymp X^{.428}\)、\(V\asymp X^{.526}\)、\(H\asymp X^{.080}\) 为例，每个数组有 \(\asymp X^{2.818}\) 对这样的近频。完整导子的精确零频已经消失，但短窗的近频计数仍处于这个规模。

**缺失估计**是对 (3) 在实际八素数组上求和，保留 \(\sigma\)、原 \(G\) 及联合相位，证明结果为 \(o(VH\mathcal W^2)\)。一种可检验的工具是对带读素数符号的 \((U,T-U)\) 做二维逆元分散，在 (4) 的斜条内保留地址差的相位，并对其余频率分层支付。上述绝对预算只针对硬窗核，给出逐频绝对值方法的限制。尚无原权本原和的节省，也没有 Boolean 常数的改进。


## Replay

Run `node replay.mjs`. The decomposition holds for arbitrary common bounded gate extensions pointwise; it does not itself remove or smooth their physical dependence on the original addresses. The near-collision lower bound concerns the bare hard-window frequency kernel, not the actual signed sum. Both finite exact controls were replayed.
