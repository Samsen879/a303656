# Exclude a genuine nonsquared native quotient on two irreducible hyperplanes

Scope: homogeneous Y-affine cubic numerators, v² dividing D, strictly positive x²v² coefficient, with the stated complex irreducibility hypotheses. This is independent of the scalar lattice bound and does not claim exclusion when either hyperplane restriction splits, when lower layers are present, or for actual arbitrary integer targets.

在**齐次、对 \(Y\) 仿射、且 \(v^2\mid R\)** 的三次分子模型里，我排除了一个完整的非平方分支：若早行的共同领先二次式在 \(R/v^2\) 的两个实因子超平面上都保持复不可约，则正号三行恒等式不能成立。另一个独立排除是：若早行领先二次式在 \(v=0\) 的限制复不可约且不同伴于其共轭，则所需的正 \(x^2v^2\) 首系数必为零。两条结论都保留真实的两条早标签。尚未构造出非平方的原生整数正例。

### 精确分支与证明

写 \(x=X_0,u=X_1,v=X_2,y=Y,z=Y_1,w=Y_2\)，令
\[
h_1=u^2+z^2,\qquad h_2=v^2+w^2,\qquad r=h_2-h_1.
\]
设 \(F_i=yQ_i+A_i\)，其中 \(A_i\) 是与 \(y\) 无关的齐次三次式，而 \(Q_i=d_i xv+q_i(u,v,z,w)\)。用 \(N(F)=F\bar F\)。要求完整的正号恒等式
\[
N(F_i)-N(F_0)=R(y^2+x^2-h_i),\qquad i=1,2.
\]
比较 \(y\) 次数得 \(R=D=N(Q_1)-N(Q_0)=N(Q_2)-N(Q_0)\)。以下假设 \(v^2\mid D\)、\([x^2]D=\delta v^2\) 且 \(\delta>0\)，并假设 \(Q_1\) 复不可约且不与其共轭相伴。证明本身无须压缩系数，因此也适用于原有的有界系数盒。

**先取得一个真实线性因子。** 由唯一分解，可对早行作不改变范数的常相位旋转或共轭，使 \(Q_1=Q_2=Q\)。记 \(A=(A_1+A_2)/2\)。共同实投影及 \(\gcd(Q,\bar Q)=1\) 给出
\[
A_1-A_2=iQL,\qquad 2L\Im(\bar Q A)=Dr
\]
，其中 \(L\) 是非零实线性式。若 \(L\) 与 \(x\) 无关，固定一般的实早变量后，\(\Im(\bar Q A_1)\) 对 \(x\) 至多二次。共同实投影和 \(N(Q_0)=N(Q)-D\) 在 \(D>0\) 时又给出
\[
D(x^2-h_1)\le \frac{\Im(\bar Q A_1)^2}{N(Q)}.
\]
令 \(|x|\) 增长，左边四次，右边至多二次。故 \(L\) 含 \(x\)，并整除 \(D/v^2\)。若 \(D\) 不是实多项式的平方，则 \(D/v^2\) 有两个不同的实线性因子，二者都含 \(x\)。

**两条超平面迫使相反的共轭选择。** 假定 \(Q\) 在这两条超平面上的限制均复不可约。每条超平面上 \(Q_0\) 必为 \(Q\) 或 \(\bar Q\) 的单位相位倍数。若选择相同，在 \(v=0\) 比较即知相位相同，因为两个含 \(x\) 的超平面都允许自由选择其余早变量，且 \(Q|_{v=0}\ne0\)。于是相应的差同时整除于两个因子，但其 \(x\) 次数至多一，故差为零，与 \(D\ne0\) 矛盾。

对相反选择归一化相位后，两条超平面上的关系为 \(Q_0=Q\) 与 \(Q_0=\bar Q\)，且边界 \(Q|_{v=0}\) 为实。两个差分别是 \(v\) 乘相应线性因子的常数倍。取实部并用两个因子线性独立，得这两个常数都是纯虚数。因此可写成
\[
Q=q+i d vX,\quad Q_0=q+i d vt,\quad L=k(X-t),\quad q=a+evX,
\]
其中 \(X=x+s\)，\(s,a\) 与 \(x\) 无关，\(d k\ne0\)，且 \(X-t,X+t\) 都含 \(x\) 并互不相伴。必要时共轭锚行即可把 \(L\) 放在 \(X-t\) 一侧。

**完整常数层排除相反选择。** 写 \(A=P+iI\)。虚投影给
\[
qI-dvXP=\frac{d^2}{2k}v^2(X+t)r.
\]
令 \(X=0\)。因 \(v\nmid a\)、\(r\) 是秩四不可约二次式、\(t|_{X=0}\) 是非零线性式，必有 \(a=\mu r\)，\(\mu\ne0\)。令 \(\eta=d/(2k\mu)\)。解上式得
\[
P=qL_0+e\eta v^2(X+t),\qquad
I=dvXL_0+d\eta v^2(X+t).
\]
若 \(t\not\parallel v\)，共同实投影在 \(t=0\) 上给
\[
q|_{t=0}\mid vX^2(L_0+\eta v)|_{t=0}.
\]
这里 \(q|_{t=0}\) 与 \(vX\) 互素。限制到 \(X=t=0\) 时，签名 \((2,2)\) 的 \(r\) 不会在三维早变量子空间上恒为零。限制到 \(v=t=0\) 时，签名 \((1,2)\) 的 \(r|_{v=0}\) 也不会在至少二维的早变量投影上恒为零。次数遂给 \(L_0=-\eta v+\lambda t\)。若 \(t=\beta v\)，锚行的一个实投影解是 \(P+iXI/t\)，所有解与它相差 \(iQ_0W\)。在 \(v=0\) 用等范数得到 \(q|_{v=0}\mid L_0|_{v=0}\)，同样得到上述形式。

因此锚行可写为 \(A_0=P+iJ+iQ_0W\)，其中
\[
I=dvt(v\eta+\lambda X),\qquad J=dvX(v\eta+\lambda X).
\]
在 \(v=0\) 的等范数式给 \(W=\epsilon k(X-t)/2+\omega v\)，\(\epsilon=\pm1\)。在 \(X=t\) 上，未加 \(iQ_0W\) 的锚与两条早行相同，其虚投影被 \(v^2\) 整除。等范数式除以 \(v^2\) 再取 \(v=0\)，得 \(\omega^2(q|_{X=t,v=0})^2=0\)，所以 \(\omega=0\)。

最后，将两条 \(y=0\) 恒等式取平均并除以 \(D\)，得到
\[
x^2-\frac{h_1+h_2}{2}
=-(v\eta+\lambda X)^2+\frac{k^2(X-t)^2}{4}
-\frac{\epsilon k}{dv}\bigl(q(v\eta+\lambda(X-t))-etv^2\eta\bigr).
\]
因 \(v\nmid q(X-t)\)，多项式性迫使 \(\lambda=0\)。配方后
\[
\left(\frac{k(X-t)}2-\frac{\epsilon e v}{2\mu k}\right)^2
=x^2-h_j+v^2\left(\eta^2+\frac{e^2}{4\mu^2 k^2}\right),
\qquad j=\begin{cases}1&\epsilon=1,\\2&\epsilon=-1.\end{cases}
\]
右边在 \(j=1\) 时限制到 \(x,u,z\) 仍有秩三，在 \(j=2\) 时限制到 \(x,w\) 仍有秩二。左边秩至多一，矛盾。

**独立的 \(v=0\) 快速判据。** 若 \(Q|_{v=0}\) 复不可约且不同伴于其共轭，单在 \(v=0\) 就能把 \(Q_0,Q\) 对齐为同一个二次式 \(q_*\)。比较 \(D\) 的 \(xv\) 次项再取 \(v=0\)，得 \(\Re(\overline{q_*}(d_1-d_0))=0\)。由于 \(q_*\) 的实虚部线性独立，\(d_1=d_0\)，与 \(\delta>0\) 矛盾。此判据无需检查两个因子超平面。

### 复验与剩余范围

取真实早标签的形式 \(r=v^2+w^2-u^2-z^2\)，令 \(Q=r+iv(x+u)\)、\(Q_0=r+ivu\)。这对领先式确有 \(D=v^2x(x+2u)\)，且在两个因子超平面上给出相反相位。两条限制的 Hessian 行列式均为 \(12\)，故均不可约。它通过领先层却无法完成三行，给出这条排除所针对的精确反控。

以下 SymPy 检查已运行，输出 `PASS`。

The [algebra check](verify.py) verifies the displayed identities and concrete negative control using SymPy.

在上述齐次仿射、\(v^2\mid D\) 的范围内，剩下的非平方候选必须在至少一条因子超平面上发生复因子分裂，并且在该处出现真正的混合分配。含 \(Y^2z,Y^2w\) 或低次层的模型仍需单独处理。原生普通高度的整数三标签问题仍未判定。
