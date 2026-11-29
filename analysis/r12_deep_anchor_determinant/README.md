# Deep same-target anchors and a transverse odd-valuation determinant

**两个真平方和锚点可以在同一个整数上强制第三条原生残余出现精确奇赋值。** 我给出一个标签差行列式判据，并构造了两条指数轴都增长的整数族。每个参数对应一个实际 \(n\)，其中两条残余是真平方和，第三条由 \(v_7=1\) 排除。

### 标签差行列式判据

设 \(s_i=3^{c+i}+5^{d+i}\)，选定 \(a,b>0\)，取同一个 \(n>\max(s_0,s_a,s_b)\)。令
\[
g=\gcd(3^a-1,5^a-1),\qquad
(A,B)=((3^a-1)/g,(5^a-1)/g),
\]
\[
\Delta=A(5^b-1)-B(3^b-1).
\]
对任意素数 \(p\ge7\)，若 \(p^m\mid n-s_0,n-s_a\) 且 \(m>r=v_p(g)\)，则
\[
v_p(n-s_b)=v_p(\Delta)\quad\text{当 }v_p(\Delta)<m-r.
\]
若 \(v_p(\Delta)\ge m-r\)，则 \(v_p(n-s_b)\ge m-r\)，其中 \(v_p(0)=+\infty\)。因此，在这个锚点深度下，能同时整除第三条残余的素数只能来自归一化行列式。

证明只需写 \(x=3^c,y=5^d,\ L=Ax+By,\ T=(3^b-1)x+(5^b-1)y\)。已知 \(p^{m-r}\mid L\)，而
\[
AT-(3^b-1)L=\Delta y,\qquad BT-(5^b-1)L=-\Delta x.
\]
\(A,B\) 至少一个是 \(p\)-单位，\(x,y\) 都是单位。结论随即由 \(n-s_b=(n-s_0)-T\) 得到。若锚点的真实平方坐标都被 \(p^h\) 整除，可以取 \(m=2h\)。此时判据给出的奇赋值足以排除第三条平方和。

### 实际同点族与反控

取
\[
p=7,\quad (a,b)=(2,6),\quad
(c,d)=(8+42k,\ 14+84k),\qquad k\ge0.
\]
三个标签模 \(49\) 恒为 \(13,13,20\)。归一化行列式为 \(13440\)，其 \(7\) 赋值恰为 \(1\)。

令 \(X=5^{2d+12}\)、\(K=(s_2-s_0)/98+1\)。取 \(u+v=K\)，就有整数恒等式
\[
n=s_0+(7u)^2+(7v)^2
  =s_2+(7(u-1))^2+(7(v-1))^2.
\]
在二次式首次越过 \(X\) 后检查至多七个 \(u\)，就能使两个锚点的 \(7\) 赋值都恰为 \(2\)。以下代码直接实现这个选择。高度有统一控制：从实数交点到所选整数的距离至多 \(7\)，故 \(0<n-X\le14\sqrt{98X}+4802<X\)。三条标签都严格低于 \(X\)。

在 \(k=0\)，实际目标是 \(9094947017729720974579799787\)，对应 \((u,v)=(9634312714457,-9632817975400)\)。同一组标签、同一高度还有反控 \(n'=9094947017729949951176657978\)。它与 \(n\) 同余模 \(7\)，但第三条余数为真平方，前两条反而都是 \(v_7=1\)。所以把锚点深度降为单纯的模 \(7\) 碰撞会丢失结论。这补充了 [#230 的同目标赋值合同](https://github.com/Samsen879/a303656/pull/230/files)。


For the uniform height check write \(V=5^d\); then \(3^c\le V\), \(s_0\le2V\), \(s_6\le2\cdot5^6 V<X\), and \(K\le34V/98+1\le V\). Thus the real quadratic minimum \(s_0+49K^2/2\) lies strictly below \(X=5^{12}V^2\). Let \(t_*\) be the larger real intersection with \(X\). Since \(n-s_0\) is 49 times an integer, the code may replace \((X-s_0)/49\) by its floor when testing a strict crossing. The isqrt floor computes the last allowed integer \(u\) for that integer threshold, so all following seven integers lie beyond the actual crossing and within seven units. At most one choice modulo 7 fails each two-square condition, since \(-1\) is nonsquare and both corresponding coordinates must vanish for a zero sum; hence a valid choice exists. Expanding the quadratic at \(t_*\) gives the stated upper overshoot. Its ratio to \(X\) decreases as \(X\) increases and is already less than one at \(k=0\).

Run `python3 -B verify.py` for the exact determinant, witnesses and regression control. This addresses the same \(n\) and the specified labels only; it is not a whole-menu theorem, nor a method guaranteed to represent an externally specified \(n\).