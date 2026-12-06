# Pay the native two-anchor multi-point fibres and pin conditional near-frequency collisions

**双锚都有真命中时，所有含至少两个候选地址的纤维可以从签名余项中扣除。** 在原指数盒内，它们的原权绝对总和为
\[
O\!\left(VH\mathcal W^2\,\frac{(\log\log X)^2}{\log X}\right).
\]
删除条件只读取每个地址的一枚读素数和共同硬窗。剩余非空纤维各只有一个 \((Z,k)\)。完整本原频率在这些锚定支持上仍有精确同相碰撞，因而剩余节省须来自**跨锚对的签名平均**。

### 双锚硬窗只有一条格线

固定四个原生 \(e_i\)、外层 \(D\) 和低模相位。读地址仍为 \(D'(Y)=\rho+CY\)。固定第一个地址的一枚真实读素数 \(p\) 和第二个地址的一枚真实读素数 \(q\)，从各自原生仿射式取得根 \(r_p,r_q\)。定义
\[
\mathcal F_{p,q}=\{(Z,k):L<Z,Z+k\le R,\quad 1\le k<H,\quad
 Z\equiv r_p\pmod p,\quad Z+k\equiv r_q\pmod q\},
\qquad V=R-L.
\]
原伴侣表、Vaughan 权、primitive 门、长关系门及全远轴门仍在原求和内。这个纤维在读取其余六个命中之前便已确定。真实目标仍用外层 \(D\) 检验。 [原生提升地址和外层硬窗](https://github.com/Samsen879/a303656/pull/948/files)

设 \(H<\min(p,q)\) 且 \(2(V-1)(H-2)<pq\)。写 \(Z=r_p+pu,\ Z+k=r_q+qv\)。相对纤维内任一点的两条差向量 \((a,b),(a',b')\) 满足
\[
q|ab'-a'b|
\le (|a|+|a'|)(H-2)
\le \frac{2(V-1)(H-2)}p.
\]
因此行列式严格为零。若纤维有多点，取正向本原步长 \((a,b)\)。因为 \(H<\min(p,q)\)，按 \(Z\) 递增时两个坐标都递增。共同硬窗在线上截出连续整数段，其容量至多 \(1+V/(qb)\)。实际内门可以进一步删点。

### 多点纤维的原权预算

假设两锚素数均在固定倍宽、互相比值有界的 \(P\) 尺度盒内。令 \(J=\lceil c_0 V/P\rceil\)，其中常数 \(c_0\) 足以容纳步长。对多点纤维，本原步长满足
\[
1\le b\le J,\qquad a\asymp b,\qquad (a,b)=1,\qquad
pa-qb=\delta,\qquad 0<|\delta|\le H-2 .
\tag{1}
\]
这里取 \(J<\min(p,q)\)，故 \(\delta=0\) 会与互异素数及短步长冲突。纤维容量为 \(O(J/b)\)。

**先固定 \((a,b,\delta)\)，再同时筛两枚锚素数。** (1) 的整数解是一条进程
\[
p=p_0+bn,\qquad q=q_0+an.
\]
两个原素数盒将 \(n\) 限制在长度 \(O(P/b)\) 的区间。对 \(\ell\nmid 2ab\delta\)，两条素数形式恰有两个不同的禁止根。若 \(P/J\ge X^\kappa\)，标准 Selberg 上界筛一致给出
\[
\#\{p,q\text{ 真素数}\}
\ll_\kappa \frac{P}{b(\log X)^2}
 \prod_{\ell\mid 2ab\delta}(1+2/\ell).
\tag{2}
\]
具体可取权支撑 \(z=(P/b)^{1/12}\)。每个平方自由模 \(m\) 的整数窗计数误差至多 \(2^{\omega(m)}\)，用粗权界 \(|\lambda_d|\le d\) 即给 \(O(z^6)\) 余项。完整筛分母 \(\gg(\log z)^2\)，删除坏素数至多损失 (2) 的 Euler 因子。该乘积对 \(2ab\delta=X^{O(1)}\) 一致为 \(O((\log\log X)^2)\)，在 \(\log X\) 处拆分素因子并用 Mertens 乘积界即可。 [Selberg 上界筛的平方权推导](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/comment-page-1/)

对每个 \(b\)，有 \(O(b)\) 个 \(a\) 和 \(O(H)\) 个 \(\delta\)。把容量 \(O(J/b)\) 乘入 (2) 再求和，得到
\[
\sum_{p,q:\,|\mathcal F_{p,q}|\ge2}|\mathcal F_{p,q}|
\ll \frac{HPJ\log(2J)(\log\log X)^2}{(\log X)^2}.
\tag{3}
\]
在 \(P\asymp X^{.428}\)、\(V\asymp X^{.526}\)、\(H\asymp X^{.080}\) 时，\(J\asymp X^{.098}\)、\(P/J\asymp X^{.330}\)、\(VH/P^2\asymp X^{-.250}\)，满足全部条件。给定锚和共址后，其余读槽只可从各自的非零原生仿射值取大素因子，所以补全数有界。将 (3) 乘以原权绝对上界 \(\mathcal W^2\) 即得开头的结论。若其余槽已写成中心化因子，同一上界也成立，每个固定倍宽盒内 \(\sum_\ell|\mathbf1_{\ell\mid F}-1/\ell|=O(1)\)。

### 剩余斜近频的精确碰撞

设 \(M,N\) 是两个四素数读导子，\(U,T\) 是各自合并的根。把两个锚命中固定后，完整本原频率 \((d,f)\) 的项在任意原权支持上只依赖
\[
d\bmod M/p,\qquad f\bmod N/q.
\]
确实，将 \((d,f)\) 增加 \((jM/p,lN/q)\)，相位变化为
\[
j(Z-U)/p+l(Z+k-T)/q\in\mathbb Z .
\]
其余硬门取任意真子集仍保持这条逐点同相。若斜条内有 \(K_0\asymp MN/(VH)\) 对本原频率，按以上剩余类分组、记组大小为 \(n_\gamma\)，则
\[
\sum_\gamma n_\gamma^2
\ge \frac{K_0^2}{\varphi(M/p)\varphi(N/q)}.
\]
在原盒中，斜条频率所在组的平均重数至少为 \(\gg pq/(VH)\asymp X^{.250}\)。这是固定锚内的相位碰撞。它容许不同锚对之间的 \(\chi_4(pq)\) 和其余读符号发生抵消。

下一条可检验的估计是对 `恰有一个硬窗候选点` 的锚对，用该点读取其余六条原生形式，再以原伴侣及 Vaughan 权求签名和，证明 \(o(VH\mathcal W^2)\)。该截断可由两个锚根和硬窗独立确定，保留了六个未读命中。当前 (3) 已支付所有多点纤维，单点部分仍无签名节省。


## Replay

Run `node replay.mjs`. It reproduces four actual candidates from the two anchored reads and a collision of full primitive frequencies. The other six reads do not hit there; this is a bounded exact support and frequency control, not an actual full eight-prime lower bound. The weighted singleton-anchor mean remains open.
