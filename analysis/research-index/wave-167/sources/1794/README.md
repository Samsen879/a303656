**原 832 位 \(C\) 和 genus-16 的 \(T\) 仍为 UNKNOWN。** 我在字面 \(C\) 上完成了一次跨二次域的平方类配对计算，并用相同的两个乘子在另一个 832 位整数上实际提取了互素的 413 位和 419 位因子。字面计算中，511 个真实配对全部是同一有理逼近经 21 倍缩放产生的，精确 gcd 都是平凡的。

### 因子提取与字面覆盖

设模数 \(C\) 为奇数。对每个乘子 \(M\)，连分数 \(\sqrt{MC}\) 的收敛分数给出精确等式
\[
p_i^2-MCq_i^2=\sigma_iQ_i,\qquad \sigma_i\in\{-1,1\}.
\]
若两个完整分母满足 \(Q_i=g a^2,\ Q_j=g b^2\)，且均与 \(C\) 互素，则
\[
(p_i b)^2\equiv \sigma_i\sigma_j(p_j a)^2\pmod C.
\]
同号时，两条和差 gcd 直接给出一对饱和块。异号时，商给出 \(\sqrt{-1}\bmod C\)，再以高斯 gcd 恢复整数两平方坐标。配对只需整数 gcd 和 `isqrt`，无需分解完整分母。

字面测试取 \(M=1,441,39929,441\cdot39929\)，每条取前 1024 项。按赋值奇偶和单位字符分桶，任何同平方类的两项必在同一桶中。4096 项均与 \(C\) 互素，也没有单项完整分母为平方。3506 个桶内进行了 608 次精确比较，命中 511 对，其中：

- \(1\) 与 \(441\) 之间有 265 对。
- \(39929\) 与 \(441\cdot39929\) 之间有 246 对。
- 每对都满足整数等式 \(p_2 q_1=21p_1 q_2\)。因此它们都是缩放后的同一逼近，和差 gcd 为 \(1,C\)。

这覆盖了给定四条前缀中的全部两项配对。它没有排除更长前缀、三项以上关系或其他乘子。

**因子正控**用相同的 \(M=1,39929\)，两条首项完整分母为非平方的 \(d,4d\)。和差 gcd 实际提取了两个互素真因子，代码逐整数核对其乘积。另一个 832 位对照用异号配对恢复了真实本原高斯坐标。
## Reproduce

Run `python3 -I -B verify.py`. It checks the exact identities and all 608 matching-bucket comparisons over the specified literal prefixes. The two unrelated 832-bit positive controls recover exact factors or a genuine Gaussian representation. No nontrivial factor, rank-7 or T conclusion for the literal C. Dependencies: #1760, #1768, #1772.
