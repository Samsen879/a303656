# Rational Gaussian descent for the literal rank-7 cofactor

**The literal rank-7 cofactor \(C\) remains UNKNOWN.** I obtained a factorization-free coordinate descent from **any rational point** on the reciprocal quartic, and an exact classification of where that quartic can fail locally. The descent accepts rational denominators and does not require the integer block congruence used in #1343. The local classification leaves only inert divisors of the literal \(C\) to investigate. [Integer descent in #1343](https://github.com/Samsen879/a303656/pull/1343/files) · [Jacobi limit in #1348](https://github.com/Samsen879/a303656/pull/1348/files)

### Rational point to integer coordinates

Use the literal \(u=2370\), \(M=C-u^2\), and \(a=u^2+1\). The quartic is
\[
(Y^2+a)^2-MB^2=4C.
\]
For any rational point \((Y,B)\), set \(X=Y^2+a\). Then
\[
N_{\mathbb Q(i)/\mathbb Q}\!\left(\frac{X+iuB}{B+2i}\right)=C
\]
because \(X^2+u^2B^2=C(B^2+4)\).

Write this quotient as \((A+iD)/d\) with \(d>0\) and \(\gcd(A,D,d)=1\). Compute
\[
G=\gcd_{\mathbb Z[i]}(A+iD,d^2).
\]
Then \(N(G)=d^2\), so \((A+iD)/G\) gives integer coordinates of norm \(C\). Indeed, a prime dividing \(d\) cannot be inert, since that would force it to divide both \(A,D\). It cannot be 2 either, since a primitive pair at 2 has norm valuation at most one. At a split \(p\mid d\), exactly one Gaussian orientation can divide \(A+iD\), and that orientation has valuation at least \(2v_p(d)\). The Gaussian gcd removes exactly that much. This proof uses prime factorization to establish correctness. The algorithm uses only Gaussian Euclid and exact division.

The rational control \((u,C,Y,B)=(4,45,19/5,132/25)\) gives the quotient \((1914+447i)/293\). The decoder returns \((3,-6)\), retaining the even inert factor \(3^2\) in \(45\).

### Exact local support on the literal quartic

For this literal \(C\), the quartic has a real point and has a \(\mathbb Q_p\)-point at every prime outside
\[
\{p:p\mid C,\ p\equiv3\bmod4\}.
\]
At a prime in that set it has a \(\mathbb Q_p\)-point **if and only if**
\[
v_p(C)\ \text{is even},\qquad
\left(\frac{-a}{p}\right)=1.
\]
In particular, rational denominators cannot bypass the #1343 inert gate.

- **At inert \(p\mid C\)**, \(M\equiv-u^2\bmod p\) is nonsquare. If \(v_p(Y)<0\), the quartic forces \(v_p(B)=2v_p(Y)\) and \(M(B/Y^2)^2\equiv1\bmod p\), a contradiction. Thus \(Y,B\) are integral locally. The unramified quadratic norm forces \(v_p(C)=2e\) and \(X,B\in p^e\mathbb Z_p\), hence \(Y^2\equiv-a\bmod p\). Conversely, solve the unit norm \(X_0^2-MB_0^2=4C/p^{2e}\) by the finite-field norm and Hensel, then lift \(Y^2=p^eX_0-a\) at its nonzero root.
- **At split \(p\mid C\)**, \(Y=0\) gives a nonzero square for \(B^2\bmod p\). At every \(p\mid M\), the verified root \(i_M^2\equiv-1\bmod M\) gives \(Y=(u-1)i_M,\ B=0\bmod p\). The \(Y\)-derivative is a unit at every such \(p\). This covers the entire support of \(M\) without a factorization or a primality assumption.
- **At other primes \(p\ge7\)**, write \(F=a^2-4C\). If \(p\mid F\), use the nonsingular conic \(M(B/Y)^2-Y^2=2a\). It has \(p+1\) projective points, at most four at infinity or with \(Y=0\), so it gives a smooth affine quartic point. If \(p\nmid F\), the reduced quartic is squarefree and its smooth completion has genus one. The Hasse–Weil lower bound exceeds the at most two points at infinity. At \(2,3,5\), the explicit \(Y\)-values \(0,0,2\) give \(B^2\equiv1\bmod8,3,5\), respectively, and lift. Over \(\mathbb R\), sufficiently large \(Y\) works because \(M>0\). [Weil’s finite-field point bound](https://doi.org/10.1090/S0002-9904-1949-09219-4)

Thus the missing local input is the parity and \(-a\) character on the inert prime support of the **actual** \(C\). Even valuations with a failed character exclude the quartic only. For example, \(1805=19^2+38^2\) with \(u=4\) has \(v_{19}(1805)=2\), but \((-17/19)=-1\). An odd inert valuation would instead rule out the raw Gaussian norm. I obtained neither such a divisor nor a rational point for the literal \(C\).


Replay the exact arithmetic controls with `python -I -B verify.py`. The local classification and the universal correctness of the descent are proved above, rather than inferred from those controls.
