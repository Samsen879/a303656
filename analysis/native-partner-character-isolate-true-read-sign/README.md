# Isolate the actual reading-prime sign after averaging admissible prime companions

**真实伴侣素数平均可以支付四读和中除 \(\chi_4^{\otimes4}\) 外的全部伴侣字符分量。** 这个消去在原硬窗内成立，且对实际 CRT 根、primitive 条件和长关系筛选一致。最后留下的 \(\chi_4^{\otimes4}\) 分量把签名留在四枚实际读素数上。那一项仍需要跨地址的带符号估计。 [#894 的原签名和固定模输入](https://github.com/Samsen879/a303656/pull/894/files) [#948 的实际提升地址](https://github.com/Samsen879/a303656/pull/948/files)

### 伴侣字符的实际平均

固定一个已通过真实四读的地址、指数及读素数元组。对一条行，设 \(W\) 为原固定低模，\(C_0\subseteq(\mathbb Z/W)^\times\) 为原门允许的乘积类，\(I(p)\) 为实际伴侣区间。区间保留 \(r>p\)、原乘积上下限和其他硬截断。由于 \(C_0\) 中的类都等于 \(1\bmod4\)，原权可写成
\[
\sum_{r\in I(p)\ {\rm prime}}\frac{\chi_4(r)}r\,\mathbf1_{pr\in C_0\bmod W}.
\]
展开乘积类指示，得到精确的字符分解
\[
\frac1{\varphi(W)}
 \sum_{\psi\bmod W}\widehat{\mathbf1}_{C_0}(\psi)\,\psi(p)
 \sum_{r\in I(p)\ {\rm prime}}\frac{(\psi\chi_4)(r)}r.
\]
**只有 \(\psi=\chi_4\) 时，内侧是主字符。** 其外层系数为 \(|C_0|\chi_4(p)/\varphi(W)\)。固定模素数定理及分部求和因此给出
\[
\frac{|C_0|}{\varphi(W)}\,\chi_4(p)
  \int_{I(p)}\frac{dt}{t\log t}
  +O_A((\log X)^{-A}).
\tag{1}
\]
误差对两个实际区间端点一致。区间可以很短，此时 (1) 仍是绝对误差界。

四条行的伴侣互异门也能付清。一个伴侣等于某个固定读素数时，少掉的倒数和至多为一个原尺度素数的倒数。两个伴侣相等时，相应和由 \(\sum_{r\ge X^\epsilon}r^{-2}\) 支付。故可先在真实和中保留这些门，再以幂小误差使用四个单行字符和。原 Vaughan 权保持在外层。对于非零的实际仿射值，每条形式只有 \(O(1)\) 枚原尺度读素因子。因此，(1) 的误差可以对整个实际硬窗、原指数标签和四读地址求和。若四条指数支撑的大小为 \(J_i\)，合计误差为
\[
O_A\!\left(V\prod_i J_i\,(\log X)^{-A}\right).
\]
这一论证也允许先按实际 CRT 地址筛选，只要筛选在选择伴侣之前已确定。

在原乘积窗中，还可把剩余伴侣积分冻结到读素数的短比例盒。具体说，若 \(|\log(p/p_0)|\le(\log X)^{-B}\)，由 \(p\)、固定端点和 \(K_\pm/p\) 形成的实际区间，其积分变化为 \(O((\log X)^{-B-1})\)，包括区间刚变空的情形。于是使用多项式对数个盒，就能把**伴侣变化**支付到任意对数精度。剩下的瓶颈是每盒中真实四读的 \(\chi_4(p_1p_2p_3p_4)\) 平均。伴侣素数定理无法移去这一签名，因为它已经乘在实际的读素数整除条件上。

### 跨地址精确复验

下面用同一组实际指数和 Vaughan 因子，核对两个不同的 \(M_*=1\) 肩部地址。对每行穷举硬区间内真实伴侣，分别计算完整伴侣权和精确的 \(\psi=\chi_4\) 投影。计算在素数模 \(1000003\) 上进行，所有有理分母均可逆。最后一列是其余字符的精确有限余数，**它不用于估计渐近误差**。


## Replay

Run `node replay.mjs`. These exact finite controls compare distinct native addresses and verify finite character projection residues; they do not themselves give the analytic error. The limiting statement requires fixed W and a companion interval determined by the actual product cuts and frozen pre-companion gates. The original signed read-prime average remains open.
