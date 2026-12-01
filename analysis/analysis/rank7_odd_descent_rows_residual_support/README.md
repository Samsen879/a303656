**原 \(C\) 和 \(T\) 仍为 UNKNOWN。** 这轮把剩余 \(\delta\) 分支化成了一个精确的逐素数二下降判据。字面合成字符已经排除“选取 \(R\) 的整个平方自由核”这一支。因此，如果有 \(\delta>1\) 的真正提升，它必须在 \(R\) 的奇赋值素因子中**既选入至少一个，又留下至少一个**。有界的两种光滑阶测试均未分出 \(R\)。

### 精确的逐素数判据

令 \(S\) 为 \(k=bc\) 的正平方自由核。字面 \(v_2(k)=2\)，所以 \(S\) 为奇数。写 \(\delta=2^\epsilon D\)，其中 \(D\mid S\)，且 \(D\) 的素因子都为 \(1\bmod4\)。对每个 \(p\mid S\)，两条下降方程
\[
x^2+kq^2=\delta u^2,\qquad x^2-kq^2=\delta v^2
\]
在 \(\mathbb Q_p\) 同时可解，当且仅当对应行通过：
\[
\begin{cases}
(2^\epsilon D/p)=1,&p\nmid D,\\
(2^\epsilon(S/D)/p)=1,&p\mid D.
\end{cases}
\]

对未选入的 \(p\)，奇赋值 \(v_p(k)\) 强制两式的首单位来自 \(x^2\)，故 \(\delta\) 须为平方。反向取 \(x=q=1\)，两个单位均可开平方。对选入的 \(p\)，两式的首单位来自 \(\pm kq^2\)。除去共同的奇赋值层和平方因子，便得到第二行。反向取 \(q=1,\ x=0\)，两商都为平方，因为 \(p\equiv1\bmod4\)。因此这些行是对应奇素数处的完整局部判据，不需要再提高精度。它们不判定 2 处、其余素数处或全局有理点。

### 字面剩余块给出的限制

记 \(P=669637,\ F=3\cdot79\cdot4787\)，令 \(Z\) 为 381 位剩余合数 \(R\) 的平方自由核。则 \(S=FPZ\)。按上轮的记号写 \(D=P^\eta H,\ H\mid Z\)，并令 \(J=Z/H\)。字面实算
\[
\bigl((R/3),(R/79),(R/4787),(R/P),(R/C)\bigr)
=(+,+,+,-,+).
\]
这个向量也属于 \(Z\)，因为 \(R/Z\) 是平方。若 \(H=Z\)，前两个符号强制 \(\epsilon=\eta=0\)，而第四个符号随后要求 \((H/P)=+1\)，与实算冲突。所以整个平方自由核不能被选入。任何剩余分支还须满足
\[
(J/4787)(J/P)=-1.
\]
这给出一条具体的遗漏素数要求：至少有一个未选入的奇赋值素因子在这两个位置的字符相反。

只把未知行全部相乘会丢失判别力。\(J\) 的行乘积是 \((2^\epsilon P^\eta H/J)\)，\(H\) 的行乘积是 \((2^\epsilon FP^{1-\eta}J/H)\)。由互反律，两者之积化为
\[
(2^\epsilon P^\eta/R)(FP/H)=1.
\]
最后的等号对四种 \((\epsilon,\eta)\) 都由字面合成符号自动满足。严格反控是 \(k=420,\ \delta=5\)。三个奇素数行的乘积为 \(+1\)，但 3 和 7 两行各为 \(-1\)。正控 \(k=20,\delta=5\) 有实际平方式 \(5^2+20=5\cdot3^2,\ 5^2-20=5\)。

我还在 \(R\) 上使用了固定指数 \(\operatorname{lcm}(1,\ldots,50000)\)，检验三个乘法底数和两个二次环面迹。五个 gcd 均为 1。下一步需要 \(R\) 的一个实际因子或能分辨单行的独立算术信息。现有结果没有产生字面提升、弱四次根或 \(C\) 的因子。


## Reproduce

Run `python3 -I -B verify.py`. This checks the exact composite symbols, exact literal coordinates and both positive and aggregation-failure controls. Three bounded multiplicative smooth-order and two torus tests yielded gcd 1; this is no claim of complete factorization. Dependencies: #1760, #1768, #1773 and #1777.
