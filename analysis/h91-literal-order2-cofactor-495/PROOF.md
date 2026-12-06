The literal even clock has no order-two hit at any prime whose odd order cofactor divides \(495\). This excludes both actual hit masks on that block, at every prime size. Outside the block, I obtained an exact signed gcd criterion and a degree bound for the order-only resultant. The full order-two branch remains open, so the order-one/\(p\) pattern is still a separate possibility.

### Exact signed test

Write \(H=64H_0\), \(\beta=B^2\), \(w_0=A^{2j}\beta^n\), and \(T_0=w_0+w_0^{-1}\). Use the literal \(j,n,H\) in the replay. Put \(F(T)=T^2+356T+49284\). At a good prime \(r\equiv3\bmod4\), order two means
\[
\operatorname{ord}_r(\beta)=128m,\qquad m\mid H_0,\qquad
\beta^H\equiv-1\bmod r.
\]
Let \(X_H=X(B^H)\) be the rational coordinate of \(B^H\). The identity
\[
\beta^H+1=2X_H B^H
\]
gives the clock depth \(s=v_r(X_H)\). It also gives \(w(u)\equiv(-1)^u w_0\bmod r^s\). Consequently the even and odd masks are constant vetoes exactly when, respectively,
\[
0<v_r(F(T_0))<s
\quad\text{or}\quad
0<v_r(F(-T_0))<s,
\]
with the indicated valuation odd. The masks are disjoint at the good primes by the no-antipodal-hit calculation. In particular, a covering pair needs strict odd depth on **both** signed supports, supplied by different primes.

For any \(C\mid H_0\), set \(X_C=X(B^{64C})\). The same identity gives
\[
r\mid X_C\quad\Longleftrightarrow\quad m\mid C
\]
within the order-two branch. Thus \(\gcd(X_C,F(T_0))\) and \(\gcd(X_C,F(-T_0))\), with denominators cleared by powers of \(31\), test an entire cofactor block. The native calculation gives
\[
\gcd(H_0,jn)=495,\qquad
\gcd(X_{495},F(T_0))=\gcd(X_{495},F(-T_0))=1.
\]
Here \(495\) selects exactly the order-two sector where \(\beta^{jn}\) has order eight. The modulus has 831,113 bits. The GMP replay took about four seconds.

### Where the order-only resultant stops

The native gcd \(\gcd(H,n)=80\) gives
\[
\operatorname{ord}_r(\beta^n)=8t,\qquad t=m/\gcd(m,5),\qquad t\mid H_0/5.
\]
If the Pell residue is eliminated using only that order, the two signed resultants coincide:
\[
\operatorname{Res}_Y(\Phi_{8t}(Y),P(XY))
=\operatorname{Res}_Y(\Phi_{8t}(Y),P(-XY)).
\]
Negation permutes the primitive \(8t\)-th roots. Thus this projection forgets which parity has the actual hit, even on stock coprime to \(495\).

There is also a degree cost in this particular univariate model. After the checked block \(t\mid99\), a polynomial vanishing on every remaining formal source value \(X=\rho/Y\) has degree at least \(16(H_0/5-99)\). Each sector contributes \(4\varphi(8t)\) distinct values. To check distinctness, the splitting field of \(P\) has degree dividing eight, so any root-of-unity ratio of its roots would have order dividing \(240\). Within a reciprocal pair the two absolute values differ because its trace is nonreal. Across pairs, equality of \(240\)-th powers would give \(D_{240}(-178+40\sqrt{-11})=D_{240}(-178-40\sqrt{-11})\). The Dickson recurrence gives \(224+318\sqrt{-11}\bmod761\) on the first trace, which rules out equality. This bound concerns the expanded order-only eliminant. The unresolved input is the signed strict-depth gcd on the remaining stock with the actual Pell residue retained.

The archived \(199,6367\) survivor \(u=94525\) still belongs to the release with step \(S\). The calculation here uses the literal even step \(H\).

### Standalone replay

Compile with `g++ -O2 check.cpp -lgmpxx -lgmp`. The output is `80 99 495 831113 19040 0 1 1 1`.

The exact GMP source is `check.cpp`. The separate `check_dickson.py` evaluates the coefficient control used in the order-only degree bound.

Companion to [#2942](https://github.com/Samsen879/a303656/pull/2942).

