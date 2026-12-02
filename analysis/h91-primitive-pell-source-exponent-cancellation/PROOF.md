The shared Pell exponent cancels **exactly the cofactor \(\gcd(e,80)\)** in the primitive resultant. Reciprocity then halves the degree in the trace variable. The remaining formal factors have disjoint roots, so these two identities give no further cofactor cancellation. The cancellation also identifies a bounded block worth evaluating: **all \(e\mid80\)** are now excluded from residual common support.

### Exact symbolic reduction and its limit

Let \(h=761\), \(U=B^2\), and use the literal even-control anchor \((j,n_*)\) and clock \(D\) from the previous calculation. Write \(X=A^{2j}\). The anchor root test is
\[
P(XU^{n_*})=0,\qquad
P(W)=W^4+356W^3+49286W^2+356W+1,
\]
where equality is read modulo the candidate prime. In the \(d_r=h\) branch, the order of \(U\) is \(he\) with \(e\mid D\).

Treating \(X\) as free and eliminating a primitive \(he\)-th root \(T\) gives
\[
\operatorname{Res}_T(\Phi_{he}(T),P(XT^{n_*}))
=R_m(X)^{\varphi(he)/\varphi(m)},\qquad
R_m(X)=\prod_{\eta\text{ primitive of order }m}P(X\eta),
\]
where \(m=he/\gcd(he,n_*)\). The literal gcd is \(\gcd(n_*,hD)=80\), so \(m=he/\gcd(e,80)\). The formula follows because powering by \(n_*\) sends the primitive \(he\)-th roots uniformly onto the primitive \(m\)-th roots.

**The reduced factors are squarefree and pairwise coprime over \(\mathbb Q\).** The reciprocal pairs of \(P\) have traces \(t_\pm=-178\pm40\sqrt{-11}\). Its splitting field has degree dividing eight, so a root-of-unity ratio of two \(P\)-roots would have order dividing \(240\). Roots within one reciprocal pair have different absolute values. Equality of \(240\)-th powers across the two pairs would give \(D_{240}(t_+)=D_{240}(t_-)\), where \(D_k\) is the Dickson trace polynomial. The replay checks that \(D_{240}(t_+)\) has \(\sqrt{-11}\)-coefficient \(318\bmod761\), excluding equality. Hence the roots \(\rho/\eta\) of the reduced factors collide only for identical \(\rho,\eta\).

The distinct reduced orders are exactly \(ht\) with \(t\mid D/80\). Using \(\sum_{t\mid N}\varphi(t)=N\), the union has **degree \(38D\)** in \(X\), or **\(19D\)** in \(X+X^{-1}\) after reciprocal pairing. This is a lower bound for a univariate polynomial covering all solutions of this formal elimination model. A compact circuit still exists: with \(N=D/80\), the product can be written using \(X^N\) and the quartic with roots \(\rho^N\). That circuit can be evaluated modulo a supplied integer. It does not itself supply a manageable modulus covering the actual common support.

### The source-cancelled block \(e\mid80\)

This is exactly the block reducing to \(m=h\). With \(C=80\) and \(W=U^C\), use the primitive integer modulus
\[
P_C=\frac{Y(W^{381})+Y(W^{380})}{Y(W)}
    =W^{-380}\Phi_{761}(W),
\]
where \(Y\) is the \(\sqrt{10}\)-coordinate. The replay finds
\[
\operatorname{bits}(P_C)=1{,}595{,}066,\qquad
g=\gcd(P_C,V_*)=1523,\qquad
\gcd(g,P_C/g)=1
\]
for the literal anchor numerator \(V_*\). It took **6.2 seconds** with about **9 MiB peak RSS** on this executor. The literal anchor powers were evaluated modulo \(P_C\).

For residual primes in the block, the previous depth transfer applies: \(v_r(P_C)=v_r(Y(B^{DM}))\). It uses \(r\nmid DM\), so the passage from the exact primitive period to either clock raises a principal unit by an \(r\)-unit. A fixed veto requires \(0<v_r(V_*)<v_r(P_C)\) and odd \(v_r(V_*)\). The strict gcd checks the first inequality without factoring. Here the common gcd itself leaves only \(1523\), whose even valuation is already certified separately. Since the squared even step is the identity modulo every prime in the block, all residual primes in this block stay units throughout the even subfamily.

The earlier \(e\mid576\) certificate and this \(e\mid80\) certificate leave other cofactors open. The local marks and ordinary two-square criterion are unchanged. No global norm or rational witness follows.

Replay with `g++ -O3 replay.cpp -lgmpxx -lgmp -o replay && ./replay`. The earlier cofactor block is [#2925](https://github.com/Samsen879/a303656/pull/2925).
