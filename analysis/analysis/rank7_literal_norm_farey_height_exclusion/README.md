**原 \(C,T\) 仍为 UNKNOWN。** 对字面方程 \(U^2-CV^2=NW^2\)，我完成了一个同时覆盖可变分母和可变高度的精确排除。设 \((U,V,W)\) 是本原整数解，换 \(U\) 的符号使 \(U\equiv cV\bmod N\)，并置 \(Z=(U-cV)/N\)。则
\[
\boxed{\quad 0<|W|\le 2^{212}\ \Longrightarrow\ |Z|>2^{1024}.\quad}
\]
在这个分母范围内，任何解还必须满足 \(|V|>2^{1439}\)、\(|U|>2^{1855}\)。这是字面有限高度的真排除。

### 精确枚举

用已证的素数 \(N\) 做定分母下降，令 \(A=V-cZ\)，得到 \(A^2+W^2=CZ^2\)。本原性强制 \(\gcd(A,Z)=1\)。在每个二进区间 \(B\le |Z|<2B\)，只需枚举既约分数
\[
\sqrt{C-(W_{\max}/B)^2}\ \le\ |A/Z|\ <\sqrt C
\]
且分母不超过该区间上限。用整数平方根向外包住两个端点，再用 Stern–Brocot 相邻分数枚举。当中项在区间外时，一次整除跳过整串中项。跳步只越过严格在区间外的分数，边界候选保留。

分母至多 \(2B-1\) 的不同既约分数相距至少 \(1/(2B-1)^2\)，而包络宽度为 \(O((1+W_{\max}^2/\sqrt C)/B^2)\)。因此每个区间的候选数量由 \(W_{\max}^2/\sqrt C\) 控制，无需逐个扫描 \(W\) 或 \(Z\)。

字面运行生成 **170454** 个分数，其中 **59053** 个通过精确的分母和差值范围检查，**零个**使 \(CZ^2-A^2\) 成为平方。正控捕获了 \(305=4^2+17^2\)，并恢复 \((U,V,W)=(329,10,17)\)。其中 \(A/Z=4/1\) 不是 \(\sqrt{305}\) 的收敛分数，核验了算法确实覆盖非收敛分数。负控 \(21\) 由 \(v_7(21)=1\) 独立判负。

**全局缺口仍然明确。** 范数换源把有理解条件归到 \(C\) 的两平方条件。字面 \(C\equiv1\bmod8\) 已处理 2 处，实处及所有分裂素数亦无障碍。剩下的必要且充分条件是：每个 \(3\bmod4\) 的素因子在 \(C\) 中赋值为偶数。本轮未识别出违反它的素因子，也未得到超出上述高度范围的解。


## Reproduce

Run `python3 -I -B verify.py` for the exact variable-denominator enumeration, inclusive endpoints, 170454 enumerated and 59053 checked literal fractions, brute finite interval comparisons, and unrelated primitive positive and negative controls. Depends on #1760 and #1805. The Pell equation outside both finite caps is not decided.
