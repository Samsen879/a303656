# Exclude the two-factor aligned reducible native Y-affine branch

**公共因子 \(v\) 可以精确消去，但早行差的因子预算会改变。** 在齐次 \(Y\)-仿射模型中，设已对齐的早行领先式为 \(Q_1=Q_2=vB\)，其中 \(B\) 是不与共轭相伴的复线性式。对 \([x^2](R/v^2)>0\) 的分支，我排除了以下完整类型：\(R/v^2\) 分裂成两个不同实线性因子，且这两个因子都进入早行差。证明用到了两条完整范数恒等式，系数大小不限。

### 消去公共因子后的精确分类

沿用原标签
\[
h_1=u^2+z^2,\qquad h_2=v^2+w^2,\qquad r=h_2-h_1,
\]
并写 \(F_i=yQ_i+A_i\)。由 \(v^2\mid R\) 和 \(N(Q_0)=N(Q_1)-R\)，在 \(v=0\) 取实、虚部分的平方和可得 \(v\mid Q_0\)。写 \(Q_0=vC\)，并设 \(D=R/v^2=N(B)-N(C)\)。

比较 \(y\) 系数时只能消去公共的 **实因子 \(v\)**。设 \(A=(A_1+A_2)/2\)，则 \(\gcd(B,\bar B)=1\) 给出
\[
A_1-A_2=iBM,\qquad 2M\Im(\bar B A)=v^2Dr,
\]
其中 \(M\) 是实齐次二次式。这里出现的是二次因子 \(M\)，所以先前不可约二次领先式给出的线性早行差论证不能直接套用。

若 \(M\) 与 \(x\) 无关，固定一般的早变量后，\(\Im(\bar B A_1)=v^2Dr/(2M)+N(B)M/2\) 对 \(x\) 至多二次。共同实投影却给出
\[
v^2D(x^2-h_1)\le \frac{\Im(\bar B A_1)^2}{N(B)}
\]
在 \(D>0\) 时成立。因 \([x^2]D>0\)，两边分别按四次和至多二次增长，矛盾。因此 \(M\) 含 \(x\)。又因 \(r\) 是秩四不可约二次式，完整因子清单如下。

| \(D\) 的实因式类型 | \(M\) 的可能类型，忽略非零常数 |
|---|---|
| 不可约二次 | \(D\) |
| 两个不同实因子 \(\ell_-,\ell_+\) | \(D,\ v\ell_-,\ v\ell_+\) |

### 排除分裂情形的 \(M=\kappa D\)

此时
\[
2\kappa\Im(\bar B A)=v^2r.
\]
在 \(B=0\) 的实公共核上，\(v^2r\) 恒为零。该核向早变量的投影是三维的，因为 \(B\) 含 \(x\)。而签名 \((2,2)\) 的 \(r\) 不能在三维子空间上恒为零。因此
\[
v\in W_B:=\operatorname{span}_{\mathbb R}(\Re B,\Im B).
\]

在每条 \(D=0\) 的超平面上，等范数的线性式 \(B,C\) 只能相差单位相位或单位相位加共轭。限制后的 \(B\) 不会为零，否则 \(C\) 也为零，\(D\) 就是该线性因子的平方倍数。同向相位若能在两面选成相同，便有 \(D=0\)。若同向相位不同，则 \(B\) 在两面交集上为零，从而两面上的限制都各自是真实线性式的相位倍数，此时可以改选相反取向。故可归一化为
\[
B=q+iX,\qquad C=q+it,\qquad D=(X-t)(X+t)
\]
其中 \(q,X,t\) 均为实线性式。若一面上的 \(B\) 是实线性式的相位倍数，则该面的因子属于 \(W_B\)。它与 \(v\) 不相伴，由此推出两条因子都属于 \(W_B\)。

若两面上的 \(B\) 都不与各自的共轭相伴，则在 \(X=t\) 上锚行常数层必须有 \(A_0=A\)，在 \(X=-t\) 上必须有 \(A_0=\bar A\)。具体地，等范数与共同实投影留下的另一个选项，需要 \(B\mid A\) 在相应面上成立。那会使 \(N(B)\mid v^2r\) 在该面成立，然而消去 \(x\) 后 \(r\) 仍秩四不可约，右边没有所需的非实线性因子。

因此在两面交集上 \(B,A\) 都为实。投影恒等式再迫使 \(v\in\operatorname{span}(X,t)\)。若 \(W_B=\operatorname{span}(X,t)\)，两面的 \(B\) 都是实线性式的相位倍数。否则两个二维空间的交集就是 \(\mathbb Rv\)，从而 \(X\parallel v\)，导致 \([x^2]D\le0\)。两面都不相伴的情形至此排除。

只剩 \(B,C\) 均由两个实线性坐标生成的情形。独立转相后可写成
\[
B=b+i\alpha v,\qquad C=\gamma b+\delta v+i\beta v,
\qquad \alpha\ne0,\quad |\gamma|<1,
\]
其中 \(b\) 含 \(x\)，最后一个不等式来自 \([x^2]D>0\)。投影方程可直接解为
\[
A=BK-\theta vr,\qquad
\theta=\frac1{2\kappa\alpha},
\]
其中 \(K\) 为实二次式。确切地说，若 \(A=P+iI\)，则 \(bI-\alpha vP=v^2r/(2\kappa)\)，先得 \(v\mid I\)，再取 \(K=I/(\alpha v)\)。

在 \(v=0\)，令 \(J_0\) 为锚行虚部的限制。若 \(\gamma\ne0\)，共同实投影和等范数给出
\[
(J_0/b)^2+(\gamma^{-2}-1)(K|_{v=0})^2
=\frac{\kappa^2(1-\gamma^2)^2}{4}\,b^4.
\]
这里原等式先给 \(b\mid J_0\)。左边是正系数平方和，逐次令 \(b=0\) 并约去 \(b^2\)，即得 \(b^2\mid K|_{v=0}\)。若 \(\gamma=0\)，共同实投影直接给 \(K|_{v=0}=0\)。

以 \(b,v,u,z,w\) 为坐标，按 \(u,z,w\) 的总次数取最高层。两条早行的二次层都是
\[
-\theta v\,r_\perp,\qquad r_\perp=w^2-u^2-z^2.
\]
因为范数差的横向次数至多二，锚行的最高层也是二次，且其范数必须等于 \(\theta^2v^2r_\perp^2\)。\(r_\perp\) 秩三且复不可约，唯一分解迫使锚行该层为 \(\theta v\zeta r_\perp\)，其中 \(|\zeta|=1\)。共同实投影遂给出 \(\Re(\bar C\zeta)=-b\)。在 \(v=0\) 这要求 \(|\gamma|\ge1\)，矛盾。

### 整数系数反控

取
\[
D_0=x^2-16v^2,\quad B=60(x+3iv),\quad C=300v,\quad
A_{1,2}=-5vr\pm iBD_0.
\]
于是 \(R=3600v^2D_0\) 在原生点 \(x>4v\) 为正且非平方，\(M=2D_0\)。两条**完整早行**之差为 \(Rr\)。连锚行的共同实投影也可用整数式 \(A_0=-xr\) 实现。上述证明表明，锚行无论怎样补虚部，都无法同时完成两条范数恒等式。以下已实跑，输出 `PASS`。


If one restriction of B is real up to phase, its hyperplane factor lies in W_B. In the normalized coordinates this means X±t lies in span(q,X), so t and the other factor lie there too. No claim is made for irreducible D, a single D-factor entering M, or self-conjugate B.

Replay the displayed integer control with `python3 -I -B verify.py`.
