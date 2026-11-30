# Zero-anchor obstruction at the first native YX0X2 support

This is a subcase of the original three-label bounded-cubic model of [#1179](https://github.com/Samsen879/a303656/pull/1179), not a new unconditional bound on all denominator scalars. The homogeneous pure-X quadratics of the three Y-linear top terms have support restricted to {X0X2, X1², X1X2, X2²}. We assume the anchor's homogeneous quadratic is zero and retain the full formal polynomial identities. The frozen negative control is over real coefficients, not an integer counterexample.

**首个 \(YX_0X_2\) 支撑中，锚行 \(Q_0=0\) 的分支可以排除。** 这里 \(Q_i\) 是第 \(i\) 行纯高位三次项中 \(Y\) 的系数。另有一个保留原生两个早标签的精确实数反控，说明冻结早坐标后，**三条范数恒等式、正号与普通高度可以同时成立**。因此，仅靠冻结后的乘积式不能完成排除。真正起作用的是解冻后 \(X_1,X_2\) 的二次型秩。

### 排除完整的 \(Q_0=0\) 分支

记 \(x=X_0,\ u=X_1,\ v=X_2\)，\(A_i\) 为纯 \(X\) 的齐次三次部分。首个支撑允许
\[
Q_i=d_i xv+q_i(u,v),\qquad \deg q_i=2.
\]
令 \(Q_0=0\)。原系数恒等式的对应最高次项给出
\[
N(Q_1)=N(Q_2)=D,\qquad
\Re(\overline Q_i A_i)=0,\qquad
N(A_i)-N(A_0)=D(x^2-X_i^2).
\]
以下排除 \(D\ne0\)。若 \(D=0\)，两条早行的 \(Q_i\) 也为零，回到已证的不含 \(YX^2\) 分支。

先冻结 \(u,v\)，取 \(u^2\ne v^2\)。若早行 \(Q_1(x)\) 的根非实，则同范数的 \(Q_2(x)\) 也有非实根。各 \(Q_i\) 与其共轭互素，正交式迫使 \(A_i=iQ_i B_i\)，其中 \(B_i\in\mathbb R[x]\)。于是
\[
(B_1-B_2)(B_1+B_2)=v^2-u^2\ne0.
\]
两因子都为常数。锚行式却要求 \(N(A_0)=D(B_1^2-x^2+u^2)\)，在充分大的实 \(x\) 上为负。若非实根分支在任一处出现，就能在开集里选到上述冻结点。因此剩余早行可经常数相位调整为同一个实二次式 \(q\)，并写 \(A_i=iB_i\)。没有 \(xv\) 项的情形已由上一轮符号定理排除。

现在在完整多项式环中使用
\[
(B_1-B_2)(B_1+B_2)=q^2(v-u)(v+u).
\]
若 \(q\) 不可约，两边的两个三次因子各分到一个 \(q\)，故 \(B_1/q\) 与 \(x\) 无关，仍给出同一负范数矛盾。若 \(q\) 可约，由其 \(x\) 系数是非零常数乘 \(v\)，必有
\[
q=\gamma v\ell,\qquad \ell=x+t(u,v),
\]
其中 \(t\) 为实线性式。若两个 \(\ell\) 分居两因子，\(B_1\) 在冻结后至多关于 \(x\) 一次，锚行所需的四次增长再次失败。若两个 \(\ell\) 同居一个因子，其余线性因子只能是 \(v,v-u,v+u\) 之一。后两种沿各自零线取 \(v\ne0\) 即失败。唯一剩余分配是
\[
B_1=v\bigl(\alpha\ell^2+\beta(v^2-u^2)\bigr),
\qquad 4\alpha\beta=\gamma^2>0.
\]

锚行式迫使 \(v\mid A_0\)。令 \(Z=A_0/v\)。在 \(\ell=0\) 处，利用 \(v-u,v+u\) 两个实因子，旋转常数相位后可写
\[
Z=\beta(v^2-u^2)+i\ell P(u,v)+d\ell^2
\]
，其中 \(P\) 是实线性式。一阶范数系数保证了 \(\ell P\) 项纯虚。比较四、三、二次系数依次得到
\[
|d|^2=\alpha^2-\gamma^2,\qquad
(\Im d)P=\gamma^2t,
\]
\[
P^2+\gamma^2t^2
=2\beta\bigl((\alpha+\Re d)u^2+(\alpha-\Re d)v^2\bigr).
\]
左边的秩至多一，因为 \(t\) 与 \(P\) 成比例。右边正定、秩为二，因为 \(|\Re d|<|\alpha|\) 且 \(\alpha\beta>0\)。矛盾。至此，**首个含 \(X_0\) 支撑的整个 \(Q_0=0\) 正号分支闭合**。剩余是 \(Q_0\ne0\)。

### 同一原生标签的冻结反控

冻结 \(u,v,z,w\) 于原生值，保留原来的
\[
h_1=u^2+z^2,\qquad h_2=v^2+w^2.
\]
设 \(L^2=(h_1+h_2)/2\)、\(\eta=(h_2-h_1)/4\)，取
\[
F_0=v(xL+i\eta),\quad
F_1=v\bigl(xY+i(x^2+\eta)\bigr),\quad
F_2=v\bigl(xY+i(x^2-\eta)\bigr).
\]
直接展开得
\[
N(F_i)-N(F_0)=v^2x^2(Y^2+x^2-h_i),\qquad i=1,2.
\]
这里恰有 \(Q_0=0,\ Q_1=Q_2=vx\)，而且在原生 \(x=X_0\) 处公共系数严格为正。取 \(T=Y,\ c=vx/Y\)，实数共同目标满足
\[
n-H=L^2+\eta^2/x^2,\qquad 0<n-H<3x^2<H,
\]
最后一步用原生 \(h_i<2x^2\) 及 \(Y>16x\)。

**整性反控也可精确判别。** 原生 \(L^2\equiv6\pmod8\)，故 \(L\) 无有理值。又 \(v_3(\eta)=4\)，所以 \(L^2+\eta^2/X_0^2\) 不是整数。这个反控通过冻结的正号与高度检查，失败点是解冻秩及原生整性。

Run `python3 -I -S -B verify.py` for the residue, height and coefficient arithmetic. The general polynomial factor argument is in the text above.
