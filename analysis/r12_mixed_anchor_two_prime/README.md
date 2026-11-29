# Mixed deep-anchor determinants: two positive and two blocked residuals

**得到一个同点四标签族。** 对每个整数 \(k\ge0\)，取
\[
c=29+2310k,\qquad d=62+4620k,\qquad X=5^{2d+8}.
\]
记 \(s_{ij}=3^{c+i}+5^{d+j}\)。在 \(X<n<2X\) 内，有 \(\gg\sqrt X\) 个不同的整数 \(n\)，各自同时满足下表。四条标签的 \(3\) 指数两两不同，\(5\) 指数也两两不同。

| 标签偏移 \((i,j)\) | 同一 \(n\) 上的正残余 | \(v_7\) | \(v_{11}\) |
|---|---|---:|---:|
| \((0,0)\) | 真平方和 | 2 | 2 |
| \((2,1)\) | 真平方和 | 2 | 2 |
| \((1,4)\) | 被 \(7\) 阻断 | 1 | 0 |
| \((3,2)\) | 被 \(11\) 阻断 | 0 | 1 |

### 可迁移的混合偏移判据

固定同一个 \(n\)，设两个锚点是 \(s_{00},s_{ab}\)。令
\[
(A,B)=(3^a-1,5^b-1),\quad g=\gcd(A,B),\quad (A',B')=(A/g,B/g).
\]
对测试偏移 \((i,j)\)，令 \((C,D)=(3^i-1,5^j-1)\)、\(\Delta=A'D-B'C\)。若 \(p\nmid15\) 且两个锚点残余都被 \(p^m\) 整除，取 \(h=m-v_p(g)>0\)，则
\[
\min\{v_p(n-s_{ij}),h\}=\min\{v_p(\Delta),h\}.
\]
这里约定 \(v_p(0)=\infty\)。

证明只需两个恒等式。设 \(x=3^c,y=5^d\)、\(L=A'x+B'y\)、\(T=Cx+Dy\)。锚点差给出 \(p^h\mid L\)，而
\[
A'T-CL=\Delta y,\qquad B'T-DL=-\Delta x.
\]
因 \(A',B'\) 至少一个是 \(p\)-单位，且 \(x,y\) 都是单位，得到 \(T\) 的截断赋值。再用 \(n-s_{ij}=(n-s_{00})-T\) 即得结论。

这也给出一个**矩形限制**：若两锚点是相对的角 \((0,0),(a,b)\)，另两角的归一化行列式为 \(\pm AB/g\)。因此每个素数上，两角的截断赋值相同。特别地，若 \(p\nmid g\)，两角都是单位。上表的混合偏移绕开了这个限制，归一化行列式分别为 \(1246=2\cdot7\cdot89\) 和 \(22=2\cdot11\)。

### 真平方坐标与高度

按表顺序将标签写成 \(a_0,b_0,r,s\)，令 \(M=77^2\)。四标签模 \((49,121)\) 的余数依次为
\[
(44,40),\ (44,40),\ (37,28),\ (32,73).
\]
基例直接算得，且 \(3^{2310}\equiv5^{2310}\equiv1\pmod M\)，所以所有 \(k\) 共用这张表。因 \(b_0-a_0\) 为偶数且被 \(M\) 整除，令
\[
K=1+\frac{b_0-a_0}{2M},\qquad v=K-u.
\]
对每个整数 \(u\)，同一目标由下面两条恒等式给出：
\[
n=a_0+M(u^2+v^2)
 =b_0+M\big((u-1)^2+(v-1)^2\big).
\]
对 \(p=7,11\)，第一条未缩放平方和只在 \(K\equiv0,\ u\equiv0\pmod p\) 时为零。第二条只在 \(K\equiv2,\ u\equiv1\pmod p\) 时为零。因此每个素数至多删去一个 \(u\) 类，每段连续 77 个整数至少有 60 个合格。余数表随后给出另外两条残余恰好是一阶奇赋值。

高度也可直接核验。对全部 \(k\)，有 \(3^{4(c+3)}\le X\le3^{8c}\) 和 \(5^{2(d+4)}=X\le5^{3d}\)，因此四标签均小于 \(2\sqrt X\)，两指数轴都随 \(\log X\) 增长。二次式 \(n(u)\) 的最小值为 \(a_0+MK^2/2<X\)，因为 \(K<2\sqrt X/M\)。设 \(u_0\) 为上升支上 \(n(u_0)=X\) 的实根。在
\[
u_0<u\le u_0+\frac18\sqrt{X/M}
\]
内，二次式的增量至多 \((\sqrt2/4+1/32)X<X\)。区间内至少有 \(60\lfloor\sqrt{X/M}/616\rfloor\) 个合格整数，且 \(n(u)\) 严格递增。

**同高度反控。** 对同样四条标签，取 \(N=s+121(z^2+4)\)，其中 \(z\equiv24\pmod{49}\)，并取严格越过高度 \(X\) 的最小正 \(z\)。则 \(X<N<2X\)，且 \(N\equiv n\pmod{49\cdot11}\)。此时 \(s\) 行有真坐标 \((11z,22)\)，而两个旧锚点在 \(11\) 处都变成一阶。\(r\) 行仍有 \(v_7=1\)。这直接检验了模 \(121\) 深度的作用。

### 标准库复验


The simultaneous height comparisons follow directly from the linear dependence of the exponents on \(k\); for the upper comparison with \(3^{8c}\) use \(5^3<3^5\) and \(5(2d+8)\le24c\). Let \(V=5^d\), so \(3^c\le V\), the anchor difference is at most \(14V\), and \(\sqrt X=625V\). This proves the required strict \(K<2\sqrt X/M\). The final unused congruence step for the reverse control is at most 49, so its overshoot above \(X\) is \(O(\sqrt X)\) with an absolute constant already smaller than \(X\) at the initial scale; the same estimate only improves with increasing \(k\).

Run `python3 -B verify.py` for the exact controls. The determinant identity extends the diagonal theorem in #250, but the full four-label example is a single shared actual target with two different inert obstructions, not a product of fictitious independent targets. There is no arbitrary-\(n\) or whole-menu conclusion.
