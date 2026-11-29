# Exact secant/tangent floor sums for rank-seven circle windows

**\(C\) 的两平方和状态仍是 UNKNOWN。** 我证明了一个针对原式的有限几何排除：令 \(N=441\cdot39929\,C\)，则 \(X^2+Y^2=N\) 的任何整数解，其任一坐标绝对值都不能落在 \(3^{270}\) 或 \(5^{135}\) 的闭半径 \(10^{13}\) 内。这个结论覆盖两段共 \(40000000000002\) 个候选坐标，未扩大素因子扫描。

这个排除可以直接传回 \(C\)。因为 \(441\cdot39929=2100^2+3633^2\)，任何 \(a^2+b^2=C\) 都会给出
\[
X=2100a-3633b,\qquad Y=3633a+2100b,\qquad X^2+Y^2=N.
\]
因此上述限制也约束这两个高斯线性组合。其余方向仍开放。独立重建还验证了 \(C\equiv1\bmod8\)、\(\gcd(C,30\cdot441\cdot39929)=1\) 和 \(2^{C-1}\not\equiv1\bmod C\)。最后一条证明 \(C\) 合成，无法决定其范数状态。

### 可迁移的整点排除

在每个整数块 \([l,r]\) 上，函数 \(f(x)=-\sqrt{N-x^2}\) 是凸的。取 \(S=2^{96}\)、\(b_x=\lfloor S\sqrt{N-x^2}\rfloor\)。连接 \(-b_l/S\) 和 \(-b_r/S\) 的割线给出上界。令 \(q=b_l+1\)，由导数单调性得到严格下界
\[
f(x)>-q/S+(Sl/q)(x-l).
\]
每个可能的整数 \(f(x)\) 都位于两线之间。两条线的向下取整和可用欧几里得递推求出，差为零即可一次排除整块。两个原生窗口分别用了 **167451** 和 **1** 次块检验，均未到达单点。把 \(S\) 换成 \(2^{64}\) 或 \(2^{128}\) 得到相同计数。

匹配对照使用同一组小幂和同一分母，令
\[
C_T=(3^8+5^{10}-5^6-3^5+T)/5.
\]
\(T=-2873\) 时，工具找到分子的坐标 \((81,3122)\)，且 \(C_T=1950689=1265^2+592^2\)。\(T=-2833\) 时，\(C_T=1950697\equiv7\bmod49\)，所以 \(v_7(C_T)=1\)，对应局部窗口也被排除。两者均为 \(1\bmod8\)。


Run `python3 -B verify.py`. The routine bounds the convex negative square-root graph between a strict rational lower line and a weak upper line, so each integer ordinate on integer x would contribute to the difference of their floors. The code uses a slightly more conservative lower line, subtracting 1 from its rational numerator. The Euclidean recurrence evaluates the whole sum without enumerating every candidate x. Positive and negative small fixtures, random signed floor sums, and direct small circle-strip comparisons are included.

Each giant certified window contains 20,000,000,000,001 integer x positions. These windows only concern two special coordinate neighborhoods, not arbitrary angles or every integer coordinate. C remains UNKNOWN; compositeness is not a non-norm certificate.
