# Frozen H91 spectral anchor antichains

### Exact union criterion

Use literal \(E,S\), \(g=\gcd(E,S)\), \(C=S/(657g)\), \(d=C/275\), and \(H=5215595d\). Separate the two 5-exponents:
\[
A_1(h)=N_{5h}/N_h,\qquad A_2(h)=N_{25h}/N_{5h},\qquad B(h)=N_{11h}/N_h
\quad(h\mid d).
\]
Their primitive factors are respectively \(R_{45r}\), \(R_{225r}\), and \(R_{99s}\), with the cofactor dividing \(h\). An interval quotient, such as \(A_1(h)/A_1(k)\) for \(k\mid h\), selects exactly the divisors of \(h\) that do not divide \(k\).

Let \(W\) be the lcm of any union of these anchors or interval anchors, and let \(U_1,U_2,U_B\) be the selected cofactor sets. For the literal signed defect \(\Delta\),
\[
\boxed{\displaystyle
\gcd(\Delta,W)=
\prod_{\substack{t\mid H,\ r,s\mid d,\ a\in\{1,2\}\\r\in U_a\ \text{or}\ s\in U_B}}
\gcd(P_t,R_{9\cdot5^a r},R_{99s}).
}
\]
At a prime of \(\Delta\), the signed guard and the two distinct spectral orders give exactly one physical label and exactly two primitive spectral labels, one on each side. A selected label supplies at least the entire defect valuation. If neither label is selected, no anchor supplies the prime. This proves the equality at every depth, including when different raw anchor integers have overlapping prime support elsewhere. For a unit certificate, testing the anchors individually against \(V_C^-\) suffices. There is no need to materialize \(W\).

### Verified antichains and their limit

The endpoint bounds on the fixed trace polynomial give
\[
\log_2 A_1(h)<192h,\qquad
\log_2 A_2(h)<960h,\qquad
\log_2 B(h)<480h.
\]
I used the corresponding conservative index cutoffs at the common bit budget. Each cutoff is below \(13\cdot17\cdot29\), so its allowable divisors consist of \(1\), single primes, and prime pairs. The frontier consists exactly of the allowed pairs and the isolated singleton primes. It is the unique minimal principal-anchor cover at that index cutoff: a maximal divisor has no other permitted multiple.

| Layer | Index cutoff | Covered cofactors | Frontier anchors | Largest measured anchor |
|---|---:|---:|---:|---:|
| First 5-power | 1,365 | 102 | 83 | 254,971 bits |
| Second 5-power | 273 | 40 | 37 | 253,475 bits |
| 11-side | 546 | 63 | 57 | 249,266 bits |

There is also a compact exact product for the union of distinct labels in one layer. If \(P\) is its eligible singleton set and \(\mathcal E\) its graph of allowed pairs, and \(A\) denotes the layer’s anchor function, the product is
\[
A(1)^{|\mathcal E|-|P|+1}
\prod_{p\in P} A(p)^{1-\deg(p)}
\prod_{\{p,q\}\in\mathcal E} A(pq).
\]
A pair contributes once, a singleton contributes \(\deg(p)+1-\deg(p)=1\) times, and the exponent at label \(1\) is also one. This compresses the label union without assuming the integers attached to distinct labels are coprime.

Merging with the previous \(h=1073\) and \(h=6409\) certificates gives selected set sizes \(102,41,64\). With \(D=2^{89}\), the newly merged spectral coverage is exactly \(271D-9152\) formal blocks \((a,r,s)\) per physical label. The residual is \((D-64)(2D-143)\). The previous physical slices \(t\mid385\) or \(t\mid221\) retain their separate all-spectral coverage.

**Limiting obstruction.** In the principal-anchor model restricted to \(h\) proper in \(d\), covering all pairs except the all-top spectral pair forces an anchor \(h=d/q\) on each side for every prime \(q\mid d\). The pair \((d/q,d)\) forces the left anchor, and \((d,d/q)\) forces the right one, since \(d/q\) is maximal proper. This requires 178 side-specific anchors if the 25-side is merged, or 267 if all three layers are separate. Even the cheapest first-5-power anchor there has
\[
\log_2 A_1(h)>180h\ge180d/17923>2^{746}.
\]
This is a lower bound for that structural cover using expanded principal anchors. The all-top block remains outside the verified region.


The two previously checked spectral cuts are included under spectral-slices.md. Compile with GMP, run ./frontier 1, ./frontier 2, ./frontier 0, and compare the exact independent root receipt. The unrestricted stock remains open.
