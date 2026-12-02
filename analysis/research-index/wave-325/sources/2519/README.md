**同一起点 \(X\ge2^{2^{30}}\) 的物理矩候选上界降至 \(16.5675\%\)。** 以实际乘法阶的上界分层，在前次 \(27/10\) 单段退款基础上再降约 **1.007 个百分点**。两套标尺均通过全重放。完整 \(Q,Q_I\)、25,820 位 AP 模数余量、\(P=Z\) 的 signed 终段、标签重数和实际分母 \(\lfloor2X\rfloor-\lfloor X\rfloor\) 均沿用原驱动。

| 同一起点方案 | 前缀平方付款 | 安全矩最终分子 | 物理矩最终分子 |
|---|---:|---:|---:|
| \(27/10\) 单段 | `83061348784561482` | `175776468675993716` | `175744350953354686` |
| 实际周期分层 | `72991825355557408` | `165706945246989643` | **`165674827524350612`** |

分子和付款均以 \(10^{18}\) 为刻度。原全尾付款仍是 `1161265482257150324` 个 \(10^{-24}\) 单位。相较未退款的 \(L=2^{-20}\) 候选，物理上界共降约 **1.879 个百分点**。结果待根线程独立审计。

### 实际周期与保留质量

对 \(d\mid q_Z,\ d>Z\)，且有正 Gaussian 权重的导子，令 \(s(d)=2,4,8\) 分别对应奇数、\(v_2(d)=2\)、\(v_2(d)\ge3\)。对底数 \(b=3,5\)，实际循环长度满足
\[
k_b(d)=\operatorname{ord}_{d/b^{v_b(d)}}b
\ \mid\ \lambda(d),\qquad
\lambda(d)\le d/s(d).
\]
奇 \(d\) 至少有两个不同素因子，因为 \(q_Z\) 的每个素幂都至多为 \(Z\)。两个偶数局部阶做最小公倍数时至少省一因子 2。偶 \(d\) 必有非平凡奇部。用 \(\lambda(4)=2\)、\(\lambda(2^e)=2^{e-2}\) 和奇部的偶阶，分别得到 \(d/4,d/8\) 的上界。驱动还用模幂最小性逐一核对了三类原生控制 \(3^{16}\cdot5,\ 4\cdot3^{16},\ 3\cdot2^{26}\)，并在每个底数轴先剥去该底数的全部素幂。

令三类权 \(w_j\) 分别为奇数上的 1、\(v_2=2\) 上的 4、\(v_2\ge3\) 上的 4。对整数 \(K\ge2\)，各类在 \((Z,KZ]\) 的总权重 \(\sum w_j(d)/d\) 至少为
\[
\tfrac12\log K-e_j/Z,\qquad (e_0,e_1,e_2)=(1,4,4).
\]
这是分别对三个调和差做积分夹逼。接着扣除 \(d\nmid q_Z\) 的全部可能性：

- 若最小违规素幂是一次素数 \(p>Z\)，写 \(d=kp\)。逐个 \(k<K\) 用 \(w_j(kp)=w_j(k)\) 和原普通素数斜率 \(1\pm\epsilon\) 支付。其上界是
  \[
  \frac1{\log Z}\sum_{k<K}\frac{w_j(k)}k
  \left[2\epsilon+(1+\epsilon)\log(K/k)\right].
  \]
- 若违规的是奇素数高幂，底数至多 \(\sqrt{KZ}\)，每个底数只有一个最小违规幂。成本至多 \(\lfloor\sqrt{KZ}\rfloor\,\sum_{k\le K}w_j(k)/kZ\)。素数 2 的第一违规幂恰为 \(2Z\)，只在第三类付 \(2H_{\lfloor K/2\rfloor}/Z\)。

因此取到 \(K=8\) 时，真实保留权重的下界已从 \(27/10\) 提高到 **`2938520225261/10^12`**。继续各类、各轴分开累计。固定起点的 3 轴截止 \(K=(79,159,319)\)，5 轴截止 \(K=(54,109,218)\)。这些截点保证 \(KZ/s\le4A_b\)，其中 \(A_b\) 是该轴在起点的长度下界。

对每类的累计下界向下取整、取运行最大值，再把每份新增下界放到它所认证区间的**右端**。由于退款 \(A_b^{-1}-d/(4sA_b^2)\) 对 \(d\) 递减，Abel 求和保证这一放法仍给真实退款的下界。得到下表。其中 \(T_b\) 是放到右端后的计价和，公式只需要这个和及累计质量下界。

| 轴 | \(M_b\) | \(T_b\) |
|---|---:|---:|
| 3 | `6586154913239/10^12` | `765454714600015872/244140625` |
| 5 | `6170533966361/10^12` | `539666048681377792/244140625` |

于是，在两标尺的原 \(\Phi\) 行内，每轴从循环费用扣下至少 \(2(M_b/A_b-T_b/(4A_b^2))\)。\(d\le Z\) 的短期项和两轴瞬态仍按原式支付。新的 \(\Phi\) 写成正系数的 \(c^{-1}\) 与 \(c^{-2}\) 之和，截点固定在左端，故覆盖同一整个实半轴。[原精确前缀周期公式与导子权重](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-308/sources/proofs/PREFIX_L2_REFINEMENT.md) · [原加权整窗及 signed 终段](https://github.com/Samsen879/a303656/blob/46d03fe9fa1252e49dbd1503e18b4976f7698e02/analysis/research-index/wave-309/README.md)

### 可执行的哈希固定驱动

保存下列为 `replay_L20_prefix.py`。第一个参数是上一轮交付的 `replay_L20.py`，第二个参数是包含 `wave-314` 的冻结索引目录。本地对应 `a303656-codex-audit/updates`。驱动校验基准和对数源的字节哈希，随后运行原全量阶段。只想复验累计权重和计价和，可在 `order` 后加 `coefficients`。

```bash
python3 -B replay_L20_prefix.py replay_L20.py /path/to/research-index single
python3 -B replay_L20_prefix.py replay_L20.py /path/to/research-index order
```

本驱动 SHA-256 为 `b1061baa1466e2697d5c03df05b25e8c26568bcaa9508de67e8989033325aef2`。


Same onset as [#2516](https://github.com/Samsen879/a303656/pull/2516). The unchanged complete base replay is included byte-for-byte. Only prefix invoice changes. Not a pointwise result.


For the published narrower bound run:

    python3 -B replay_L20_prefix.py replay_L20.py /path/to/research-index order

The 'single' flag independently replays the simpler refund in the table. For v2(d)>=3 the odd part is nontrivial, since a pure power of 2 exceeding Z could not divide q_Z; the even local orders therefore share the required factor of 2. The fixed right endpoints are admissible on the full increasing-window range. The sum of positive coefficients in c^(-1) and c^(-2) proves that the amended invoice still decreases with c. Both earlier exact scalers re-run with the patched prefix only. This refinement is not a change in onset, not a pointwise result, and cannot override tighter rates at later thresholds.
