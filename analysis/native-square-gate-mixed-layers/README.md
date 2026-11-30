# Separate mixed native square-gate layers beyond the v² slice

The original native parameters are \(E=20186395111860173428050\), \(U=696150\), \(W=156026934144900\), and \(K=E-U(127\cdot103\cdot131\cdot151+1)/2\), with \((x,y,u,z,v,w)=(3^{E/2},5^{E/2},3^{(K+U)/2},5^{U/2},3^{K/2},5^{(U+W)/2})\), as in #1300. The two additional polynomial degree hypotheses below are not assumed to follow from the full identities. The replay checks the literal three-row identity and all native exponent inequalities using rational bounds, with no expansion of huge native integers.

**在一个明确的 \(R\notin(v^2)\) 子类中，原生平方门可化成三个精确等式。** 这给出一个可复用的排除：若 \(R\) 的 \(y\)-常数层有非零的原生高变量二次部分，就不能满足 \(R_{\rm nat}=(cT)^2\)。下面的完整三行对照同时含 \(y^2z\) 和 \(ixvy\)，且 \(y^2\) 的乘子本身是平方，仍被排除。

### 范围与平方判据

沿用 \(h_1=u^2+z^2,\ h_2=v^2+w^2\)，令 \(H=x^2+y^2\)，并假设
\[
N(F_i)-N(F_0)=R(H-h_i),\qquad
R=y^2R_2+yR_3+R_4.
\]
三条 \(F_i\) 是齐次高斯整数三次式，实部、虚部系数绝对值各不超过 \(2^{18981}\)，\(y^2\) 系数只含 \(z,w\)。比较 \(y^4\) 自动给 \(R_2\in\mathbb Z[z,w]\)。记 \(X=(x,u,v)\)，**额外限制**
\[
\deg_X R_3\le1,\qquad \deg_X R_4\le2.
\]
分母取 \(T=t y+B_0\)，其中 \(B_0=bz+dw\)，\(t,b,d\) 为整数，\(t\ne0\)，且绝对值均不超过 \(2^{21130}\)。

**这两个次数限制是本轮选取的子类，不是从全部三次恒等式推出的。系数盒和分母盒也是定理的显式假设，不是对所有原生分母的覆盖。**

在固定原生点上，该子类的平方门等价于
\[
\boxed{\quad
R_2=(tc)^2,\qquad tR_3=2B_0R_2,\qquad
t^2R_4=B_0^2R_2 .
\quad}
\]
这些是原生数值等式。更强地，若门成立，\(R_4\) 的各个正 \(X\)-次数层在原生点都须分别为零。

### 整数间隙与次数分离

令
\[
P=t^2R_3-2tB_0R_2,\qquad Q=t^2R_4-B_0^2R_2.
\]
则 \(t^2R-R_2T^2=yP+Q\)。按 \(y\) 做首一除法得到整数系数的 \(R\)；比较 \(y^4,y^3,y^2\) 给 \(\|R\|_1<2^{37979}\)。因此 \(\|P\|_1,\|Q\|_1<M=2^{81000}\)。

原生 \(x,u,v\) 均为 \(v\) 的整数倍，且 \(x\ge u,v,z,w\)。用固定指数可严格核对
\[
yv>16M x^2w^2,\qquad
v^2>16M yw^3,\qquad
y>16M xw^3,\qquad
v>16M w^4.
\]
又有 \(|T|>y/2\)。由于 \(P,Q\) 对 \(X\) 至多分别一次、二次，
\[
|yP+Q|\le M(yxw^2+x^2w^2)<T^2.
\]
若 \(R_{\rm nat}=(cT)^2\)，则 \((yP+Q)/T^2=(tc)^2-R_2\) 为整数，故必为零。

再按 \(X\) 次数把零和写成
\[
yP_1+Q_2+yP_0+Q_1+Q_0=0.
\]
五层若非零，其绝对值下界依次为 \(yv,v^2,y,v,1\)。上面四条不等式保证每层的下界都超过后续各层上界之和，所以五层只能分别为零。这就得到方框式及附加的逐层消失。反向直接代入 \(R\) 即可。

### 完整三行对照

取 \(J=ixvy,\ r=h_2-h_1\)，令
\[
F_0=zr+J,\qquad F_1=z(4H-3h_1-h_2)+J,\qquad
F_2=z(4H-h_1-3h_2)+J.
\]
两条完整范数差成立，乘子为
\[
R=8z^2(2H-h_1-h_2).
\]
它在 \(v=0\) 不消失，\(R_2=16z^2\) 是平方，且原生 \(R>0\)。但 \(R_4\) 的二次层为 \(8z^2(2x^2-u^2-v^2)>0\)。因此在所述分母盒内，没有任何整数 \(c\) 通过平方门。


Replay: `python3 -I -B verify.py` (SymPy). Verified output: `PASS`.
