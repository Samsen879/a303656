**冻结轨道的公共 Pell 因子给出了三个独立的平方类约束。** 它们适用于每个冻结相位，并严格排除一个在原 \(65000\) 惯性素数面板上仍局部相容的大族：在下面定义的素数核候选中，**恰有八分之七的扩展剩余类被排除**。这是对候选平方自由核的结论，不能用来计算冻结目标的排除密度。本轮没有得到第十个受保护整数正项。

### 对实际 \(W\) 的约束

令 \(Z_j\) 为原 Pell 生成元的第 \(j\) 个第二坐标，冻结指数为 \(E+St\)。精确计算给出
\[
d=\gcd(E,S)=600836544.
\]
因为 \(\gamma^d\) 模 \(Z_d\) 是标量，故 \(Z_d\mid Z_{E+St}\) 对每个冻结相位成立。于是
\[
W(Z_{E+St})\equiv5\pmod{Z_d}.
\]
写实际整数 \(W=h r^2\)，其中 \(h\) 为平方自由核。对任何与 \(10\) 互素的 \(D\mid Z_d\)，必有
\[
\gcd(h,D)=1,\qquad (h/D)=(5/D).
\]
这里复验 \(5\nmid Z_d\)，所以这些条件没有 \(5\) 处的例外。

从 \(Z_d\) 剥掉所有不超过 \(65000\) 的素因子，记剥掉的完整乘积为 \(J\)。它包含 274 个不同素数，长 3311 位。再令
\[
p_1=73589,\qquad p_2=1210397,\qquad C=\frac{Z_d}{Jp_1p_2}.
\]
两素数在 \(Z_d\) 中的赋值均为一。还直接验证了 \(C\equiv4\pmod5\)，且 \(v_{76934989}(C)=1\)，所以 \(C\) 的 Jacobi 字符非平凡。若实际冻结 \(W\) 是两平方数，则其核 \(h\) 必须满足
\[
\boxed{(h/p_1)=+1,\qquad (h/p_2)=-1,\qquad (C/h)=+1.}
\]
最后一式用到了 \(h\equiv1\pmod4\)。**无需生成巨大整数 \(Z_d\) 或 \(C\)**。计算 \(C\bmod h\) 时，只需将 Pell 递推读到模 \(Jp_1p_2h\)，再做一次整数除法。

### 一个严格排除的大族

我重新构造了原有限面板的共同冻结相位 \(t_*\)，使 \(W(Z_{E+St_*})\) 与所有不超过 \(65000\) 的 \(3\bmod4\) 素数互素。令素数候选 \(h\) 同时满足：

- \(h\equiv269\pmod{440}\)，即与该目标的 \(W\) 同余于 \(8,5,11\)；
- 对每个上述有限面板素数 \(p\)，有 \(h\equiv W(Z_{E+St_*})\pmod p\)。

这是一个既约剩余类。其素数候选在该相位的所有指定场所都满足 \(W/h\) 为局部平方，并且 \(h\equiv1\pmod4,\ (-11/h)=1\)。现在扩展模数，加入 \(p_1,p_2,C\)。三者两两互素，也与原模数互素。三个非平凡二次字符可独立取符号，故恰有八分之一的扩展剩余类满足方框中的条件。其余八分之七**不能成为任何冻结相位的实际 \(W\) 的平方自由核**。每个被排除的既约类都包含无穷多素数。

小对照 \(h=12589,58789\) 均符合 \(8,5,11\) 的规范、\(4259\) 的平方类读数及第一、第三个新门。它们只在第二门分流：\(12589\) 通过三个新门，\(58789\) 被 \(1210397\) 排除。这两个小对照用于核对新门，完整旧面板相容族由上面的 CRT 定义给出。


## Reproduce

Run `python3 -I -B verify.py`. It verifies the modular common factor without ever materializing the giant Pell coordinate, all inert primes up to 65,000 at the chosen simultaneous phase, the three independent square-class gates, and original 9/47 protections. The 7/8 exclusion is in a CRT family of hypothetical prime kernels, not a proportion of frozen target phases. No tenth positive. Dependencies: #1717, #1751, #1758 and #1779.
