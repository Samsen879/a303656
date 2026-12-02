# An exact native Cayley-edge square-class test for H91

The rooted check reconstructs the literal residual R and its Hensel center. Both exact endpoints are retained; the right endpoint is rejected by R although the pinned six elementary local square checks pass. The left endpoint's square condition over R remains open. No claim is made that an arbitrary auxiliary norm rotation is reached by the actual orbit.

**原粗格中的 \((7,50044)\) 已被字面 \(R\) 严格排除。** 从 \((7,44)\) 沿原步进 \(n\mapsto n+50000\)，两个端点的配对范数 Jacobi 为 \(-1\)，而左端为 \(+1\)，所以右端为 \(-1\)。两个端点都通过原 \(2,5,7,31,59,103\) 局部门。右端的 \(V\) 与三个旧负号基点的 \(V\) 之差均与 \(R\) 互素，旧等值掩码无法传给它负证。左端 \((7,44)\) 的模 \(R\) 平方性仍未决定。

### 两个 Cayley 因子与配对范数

保留有限 Hensel 中心 \(r\)，写 \(f(x)=(x-r)^2Q(x)\bmod R\)。令 \(N=50000\)、\(s^2=D=250\)，半步 \(\beta^{N/2}=u_0+v_0s\) 给出 \(t=v_0/u_0\bmod R\)。若 \((a_c,b_c)\) 是中点，则两个原端点的二次因子为
\[
Q_\pm=Q(a_c\pm Dt b_c,\ b_c\pm t a_c).
\]
原 \(F_\pm\) 恰为 \(Q_\pm\) 乘 \(u_0^4\) 和相应节点线性式的平方。这保留真平方类，条件是节点线性式为单位。

沿用 \(DV(X)=L_+X+l+L_-X^{-1}\)。令 \(H=\beta^N\)、\(z=H+H^{-1}\)、\(\nu=L_+L_-\)，并在中点 \(X_c\) 取 \(T=L_+X_c+L_-X_c^{-1}\)。直接展开得到
\[
4D^2 V(X_c/H)V(X_cH)=W_c^2-K,\qquad
W_c=2T+lz,\quad K=(z^2-4)(l^2-4\nu).
\]
这是二次范数式。在两端节点因子为单位时，它与原 \(F_-F_+\) 同平方类。沿粗格推进时，\(T_{i+1}=(z^2-2)T_i-T_{i-1}\)，因此区间的边符号乘积给出两端的相对符号。

### 可验的无限配对相位

设 \(W_0\) 是字面中点 \((7,25044)\) 的值。对给定整数 \(u,v\)，取
\[
A=u^2+Kv^2,\quad B=2uv,\quad L=A+BW_0,\quad P=AW_0+KB.
\]
则
\[
P^2-KL^2=(u^2-Kv^2)^2(W_0^2-K).
\]
对实际粗格中的任一配对，令 \(J\) 为 \(LW_c-P\) 命中的完整残余素幂之积，可用一次饱和 gcd 取得。若 \(R/J\) 是平方，且 \(L,u^2-Kv^2\) 和两端节点式在 \(J\) 上均为单位，则 **两端至少一个被 \(J\) 否决**。若左端在同一 \(J\) 上的 Jacobi 为 \(+1\)，便可明确否决右端。

取 \((u,v)=(1,0)\) 时，原步进映射的核给出一个真实无限陪集。每一对都重现基边，两个端点的 \(V\) 保持不同，右端均被否决。另有 \((u,v)=(1,1)\) 的模 \(R\) 算术对照，核验了**不同边值的真平方类传递**；这个额外对照的原指数可达性仍未决定。


Run `python3 -I -B check_cayley.py` to check the paired norm, native endpoint signs and six local reads. Antecedent #2538 (literal torus double root and directed reflection).
