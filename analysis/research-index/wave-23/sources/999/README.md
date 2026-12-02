# Exact original companion-weight obstruction at one native address

**在同一原生地址上保留实际伴侣权时，等权反号配对不可能。** 更一般地，任意候选子块若能精确相消，必须通过一组可计算的同余检验。我用这组检验复验了一个 \(M_*=1\)、位于长关系补集的完整有限纤维。它有 20 个正项和 20 个负项，按真实伴侣权求和仍严格为正。这个结论约束同址配对，未给出跨地址的渐近估计。 [#948 的提升地址](https://github.com/Samsen879/a303656/pull/948/files) [#961 的实际硬窗](https://github.com/Samsen879/a303656/pull/961/files)

### 同址配对的必要条件

固定实际 \(Z\)、四个指数和 Vaughan 因子。每个真四读的共同 Vaughan 因子可以提出，余下原权为
\[
\frac{\chi_4(p_1p_2p_3p_4)}{R},
\qquad
R=r_1r_2r_3r_4,
\]
其中 \(r_i\) 是实际伴侣素数。原低模门给出 \(p_i r_i\equiv1\bmod4\)，所以签名恰为 \(\chi_4(R)\)。结合余因子行列式 \(\mathcal D=u_1u_4-u_2u_3\)，有
\[
(-1)^{\mathcal D/2}=\chi_4(g_1g_2g_3g_4R).
\]
因此保持伴侣积模 \(4\) 的映射保持签名。两项若等绝对权，则其 \(R\) 相等，签名也相等。这排除了等权反号配对，即使映射允许更换读素数、交换四条行或更换伴侣。

还可检验**多项成块抵消**。对任意候选子块，设 \(L\) 为其全部分母 \(R\) 的最小公倍数，\(n_R\) 为该分母的项数。整数分子是
\[
H=\sum_R n_R\chi_4(R)\frac LR.
\]
因 \(\chi_4(R)\equiv R\bmod4\)，有
\[
H\equiv L\sum_R n_R\pmod4.
\]
所以块大小必须是 \(4\) 的倍数。对每枚伴侣素数 \(\ell\mid L\)，还必须有
\[
\sum_{\ell\mid R}n_R\chi_4(R)\frac LR\equiv0\pmod\ell.
\tag{1}
\]
这里利用真四读的伴侣互异，故分母平方自由。不含 \(\ell\) 的分母项在乘 \(L\) 后自动消失。如果只有一个分母含 \(\ell\)，且其重数不被 \(\ell\) 整除，整个子块就不能精确相消。这些是原权的精确条件。它们不排除近似相消，也不提供足以封住整个四读和的下界。 [原低模签名门](https://github.com/Samsen879/a303656/pull/894/files)

### 完整原生纤维复验

下列程序在同一个实际 \(Z=25569788\) 上枚举全部合格读素数和伴侣。四条本原形式两两互素，且所有保留项都在此前短关系的补集。共有 40 个不同分母。模 \(4\) 检验未排除抵消，但取 \(\ell=141121\) 时，(1) 的左侧为 \(105010\bmod141121\)。这检验的是整个纤维，包含此前两条反号采样之外的其余项。


## Replay

Run `node replay.mjs` to enumerate the complete finite fibre under its explicit lower cutoff and exact window gates. The resulting positive weighted sum is not an asymptotic lower bound, nor does it exclude approximate or cross-address cancellation.
