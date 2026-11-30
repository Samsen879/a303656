# Joint edge-CRT modulus for four distinct native exponent indices

**四个实际指数互异时，六个成对公因子会共同强制一条 CRT 进程。** 设这些公因子的最小公倍数为 \(M_*\)。在 #945 的实际肩部硬窗内，固定四个指数后，\(M_*\ge X^\eta\) 的真四命中至多有
\[
O_\varepsilon\!\left(X^\varepsilon(VX^{-\eta}+1)\right)
\]
个，其中 \(V\) 是窗长尺度，\(0<\eta<.5256\)。这同时支付了各成对公因子都低于阈值、但合并步长超过阈值的部分。小 \(M_*\) 上的带符号四读和仍未解决。 [#945 的肩部尺度](https://github.com/Samsen879/a303656/pull/945/files) [#948 的实际提升地址](https://github.com/Samsen879/a303656/pull/948/files)

### 六个约束只读一个整数地址

固定四个互异的实际指数 \(e_i\) 及低模类 \(D'=\rho+CZ\)，其中 \(C=cL_0\)。写
\[
\frac{D'e_i+w}{c}=A_i+B_iZ,\qquad B_i=L_0e_i,
\]
并把每条形式约去 \(g_i=(A_i,B_i)\)，得到本原形式 \(F_i'=A_i'+B_i'Z\)。在真四命中上写 \(F_i'(Z)=p_i u_i\)。

在原盒中，\(p_i\nmid w\)、\(p_i>|e_i-e_j|\)。若 \(p_i\) 还整除另一条 \(F_j'\)，则它整除两个原仿射值。由于 \(D'\) 在模 \(p_i\) 上是单位，这会强制 \(p_i\mid e_i-e_j\)，矛盾。因此
\[
d_{ij}:=(u_i,u_j)=(F_i'(Z),F_j'(Z)).
\]
这一步使六个 \(d_{ij}\) 只依赖实际 \(Z\) 和指数，选哪枚读素数或伴随素数都不改变它们。

每个 \(d_{ij}\) 都整除非零整数
\[
\Delta_{ij}=B_j'A_i'-B_i'A_j'
=\frac{L_0w(e_j-e_i)}{cg_i g_j},
\]
且与两条斜率互素。给定候选 \(d_{ij}\) 后，该边强制
\[
Z\equiv -A_i'\overline{B_i'}\pmod{d_{ij}}.
\]
共享顶点的两条边自动兼容。对不相交的边 \(ij,kl\)，兼容恰要求
\[
(d_{ij},d_{kl})\mid\Delta_{ik}.
\]
因此只需检查三对不相交的边。兼容时，六条约束合成一个模 \(M_*=\operatorname{lcm}_{i<j}d_{ij}\) 的余类。在真实硬窗内，它至多读取 \(O(V/M_*+1)\) 个整数。

六个非零 \(\Delta_{ij}\) 均有多项式大小，故全部候选向量只有 \(X^{o(1)}\) 个。每个地址的每条非零形式又只有 \(O(1)\) 枚原尺度读素因子。这证明所报界。对带权和，乘各条原行绝对权的上界即可，原 Vaughan 因子、伴随素数和签名都可保留。这里估计的是大合并步长的密度，未声称小 \(M_*\) 区有符号相消。


## Replay

Run `node replay.mjs`. Two original finite hard-subwindow controls verify a genuinely distinct-index hit with M*=1 and a hit where every edge gcd is 317 but the common modulus is only 317. This is not a signed estimate for small M*.
