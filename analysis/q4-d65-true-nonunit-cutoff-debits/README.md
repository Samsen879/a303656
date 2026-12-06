# Literal low-denominator projection debits on the original hard interval

Retains (x,M)=1 but allows (x,V)>1, tracking true shorter periods and exact hard-boundary counts. Covers the three subtraction terms and isolated auxiliary zero frequency, not the remaining raw unfiltered multi-label main term. Antecedent #2546.

原大分母投影的三条扣项已在**原硬差频区间**上有符号地付到 \(X^{-3/10+\varepsilon}\) 预算。这个结论直接处理硬区间所选的差频对，无需固定 \(J(r)\)，也无需假定两移位导子的公因子为 \(29\)。它适用于原互反投影中 \((x,M)=1\) 的代表，并纳入了 \((x,V)>1\) 的真实留数。

### 扣项与界

记 \(\mathcal A_i\) 为一侧原全谱，\(\mathcal L_i(Y)\) 为其中约化分母 \(\le Y\) 的谱。保留原硬区间及共享相位的双线性和记为 \(\mathcal C_I\)。两侧均保留分母 \(>Y\) 时，准确的改变量是
\[
 -\mathcal C_I(\mathcal L_+,\mathcal A_-)
 -\mathcal C_I(\mathcal A_+,\mathcal L_-)
 +\mathcal C_I(\mathcal L_+,\mathcal L_-).
\]
对 \(1\le Y\le X^{1/5}\)，两条混合项各满足
\[
 \ll_\varepsilon X^{-7/15+\varepsilon}Y^{5/6}
         \sum_{q_j\le u\ {\rm retained}}\omega_j^2.
 \tag{1}
\]
低–低项满足 \(O_\varepsilon(X^{-4/5+\varepsilon}Y^2\sum_{q_j\le u}\omega_j^2)\)。所以 \(Y=X^{1/5}\) 时三项合计在原预算内。若只扣 \(Y\le X^{9/50}\)，混合项已有 \(X^{-19/60+\varepsilon}\) 的界。

### 真实周期与有符号完成

将原留数写成 \(x=a u\)，其中 \(a\) 只含步长 \(V\) 的素因子，\((u,V)=1\)。移位序列的可用周期为
\[
 d_a u,\qquad d_a=a/(a,V).
\]
约化分母相应拆为 \(b=b_s b_u\)，其中 \(b_s\mid d_a\)、\(b_u\mid u\)。这一步保留 \(x\) 与 \(V\) 的公因子。原 \(x\) 的 Fourier 谱也无需搬到另一个代表上。

合并同一约化频率后，系数模至多 \(b_u^{-1/2}X^\varepsilon\)。证明是在 \(u\) 部分把 \(b_u\) 的素因子完整剥离。剩余部分给出原 Ramanujan 因子，带这些素因子的部分用 Weil 界。\(a\) 部分的归一化系数模至多 \(1\)。所有只由 \(V\) 的素因子生成的相关整数，共有 \(O_\varepsilon(X^\varepsilon)\) 个可能值。由此低谱的平方和 \(\ll YX^\varepsilon\)。

低谱还有一个带符号的点值界。固定约化分母后先合并所有原分子，得到 Ramanujan 投影。若 \(b\) 整除周期 \(D\)、\(|f|\le1\)，则
\[
 \left|\frac1D\sum_{s\bmod D} f(s)c_b(r-s)\right|\le \tau(b).
\]
在 \(a\) 部分用实际周期 \(d_a\)，在 \(u\) 部分保留剥离出的 Ramanujan 因子。由此低谱的移位值 \(L(r)\) 满足
\[
 |L(r)|\ll YX^\varepsilon,\qquad
 \sum_{r\in\mathcal R}|L(r)|^2
 \ll_\varepsilon (|\mathcal R|+Y^2)YX^\varepsilon
\]
对任意连续移位块 \(\mathcal R\) 成立。第二式用已合并约化频率的 \(Y^{-2}\) 间隔。

对硬差频指标临时卷积到尺度 \(S^{-1}\)。**主和先保留符号**，按同一个 \(r\) 把上述低谱与另一侧原留数完成相乘。对 \(|r|\ll X^{1/4}\) 的穿零段，用低谱点值界和原移位导子下界。对更长的二进块，用低谱二阶矩与另一侧带符号完成作 Cauchy。高侧的 gcd 因子平方后，按原非零 \(h'\) 求和耗 \(O_\varepsilon(KX^\varepsilon)\)。合计在原归一化之前为
\[
 \ll_\varepsilon KX^\varepsilon
 \bigl(YX^{1/4}+X^{1/8}\sqrt Y(\sqrt S+Y)\bigr).
\]

恢复原硬边时，在固定低分母 \(b\) 和真实高侧周期 \(d_a u\) 上，宽 \(S^{-1}\) 的边带至多含
\[
 O\!\left(bd_a u/S+(b,d_a u)\right)
\]
对频点。这里使用实际差频格及其重数。第一项给出 \(KX^\varepsilon X^{3/4}Y^{3/2}/S\)。第二项用 \((b_s,d_a)\le\sqrt{b_s d_a}\) 和 \(d_a\le a\)，抵消非单位步长部分，给出 \(KX^\varepsilon X^{1/4}\sqrt Y\)。取 \(S=X^{5/12}Y^{2/3}\)，主和与恢复误差都在 \(KX^{1/3+\varepsilon}Y^{5/6}\) 内，得到 (1)。低–低项同样恢复硬边，主和用两个低谱点值界即可。

### 零频、原端点与两相位控制

**零频单列。** \(b=1\) 是辅助伴随零频。即便 \((x,V)>1\)，它的合并系数仍为 \(O_\varepsilon(X^\varepsilon)\)。在 (1) 取 \(Y=1\)，零频与全谱的硬窗口交叉项为 \(O_\varepsilon(X^{-7/15+\varepsilon}\sum\omega_j^2)\)。零–零项只在原硬区间收录对应共享扭转时出现，界为 \(O_\varepsilon(X^{-4/5+\varepsilon}\sum\omega_j^2)\)。

原 \(53/77\) 始终留在差频选择和移位相位中。原任意硬 \(q\) 前缀和两个字面物理端点保持原值，最后才使用端点乘积的振幅上界。**真端点原子继续按原归属单列。**

两相位的回放均找到真实 \((x,V)>1\) 的原留数。下表每个样本的真实周期为 \(p\)，且时移谱恰有一个非零频率 \(k/p\)。还用同一 \(53/77\) 扭转核对了原硬频边两侧的严格归属。

| 相位 | 原侧 | \(p\) | \(x\) | \(k\) |
|---|---|---:|---:|---:|
| 73 | \(+\) | 4261 | 18156121 | 1088 |
| 73 | \(-\) | 73 | 5329 | 57 |
| 181 | \(+\) | 4261 | 18156121 | 869 |
| 181 | \(-\) | 8317 | 69172489 | 2676 |


Run `python3 -I -B check_true_debits.py`.
