# Spectral-side H91 complete-support cuts

### Complete support from the spectral side

Keep literal \(E,S\), \(g=\gcd(E,S)\), \(C=S/(657g)\), \(d=C/275\), and \(H=5215595d\). Write
\[
V_z^-=D_{15gz}(38)-1,\qquad
N_z=\operatorname{Norm}(D_{3z}(T)+1),\qquad F(T)=T^2+356T+49284.
\]
For \(h\mid d\) use the exact integer quotient \(Q_{u,h}=N_{uh}/N_h\). The primitive trace factorization gives
\[
Q_{25,h}=\prod_{\substack{r\mid h\\a=1,2}}R_{9\cdot5^a r},
\qquad
Q_{11,h}=\prod_{s\mid h}R_{99s},
\quad R_j=\operatorname{Res}(F,\Psi_j).
\]
Thus the full block contribution
\[
\gcd(P_t,R_{9\cdot5^a r},R_{99s}),\qquad P_t=\Psi_{10368t}(38),
\]
divides \(Q_{25,1073}\) whenever \(r\mid1073\), and divides \(Q_{11,6409}\) whenever \(s\mid6409\). This is an integer divisibility statement, so it covers every prime-power depth, even for \(t=d\). The product of the two anchors is a complete-support modulus for the union and has at most 4,201,592 bits. The computation uses the anchors separately.

The first gcd in the table reads \(D_{15gd}(38)-1\) modulo each anchor. The second applies \(D_{275}\) to that same stored trace residue, then subtracts 1. Both are units. The second result excludes the listed primitive spectral labels at **every prime of the full signed period \(V_C^-\)**. The all-top block \((t,r,s,a)=(d,d,d,2)\) lies outside these families.

### Obstruction for shorter physical trace moduli

Fix \(t\mid H\), put \(N=10368t\), and let \(\lambda=(3+\sqrt{10})^2\). At every prime of \(P_t\), the reduction of \(\lambda\) has exact order \(N\). Consider moduli built from the nonzero integer reads
\[
D_a(38)-c,\quad c\in\{-2,-1,0,1,2\},
\qquad
D_a(38)-\sigma D_b(38),\quad \sigma\in\{1,-1\},\ a\ge b\ge0.
\]
Allow multiplication, gcd, lcm, exact integer division, and constants separately known to be units on \(P_t\).

Each such read is **coprime to \(P_t\) or divisible by \(P_t\) in full**. For the constant read, the condition is that \(N/\gcd(N,a)\) equal \(1,2,4,3,6\) for \(c=2,-2,0,-1,1\), respectively. These are the exact orders corresponding to the five traces at good primes. For the two-index read use
\[
\lambda^a\bigl(D_a(38)-\sigma D_b(38)\bigr)
=(\lambda^{a-b}-\sigma)(\lambda^{a+b}-\sigma).
\]
The condition is that an exponent \(a-b\) or \(a+b\) be \(0\bmod N\) for \(\sigma=1\), or \(N/2\bmod N\) for \(\sigma=-1\). Whenever the condition holds, the same identity at every complex primitive \(N\)-th root proves divisibility by the monic \(\Psi_N\) before evaluation at 38. Otherwise the read misses every prime of \(P_t\).

A nonzero constant read therefore needs \(a\ge N/6\), attained by \(D_{N/6}(38)-1\). A nonzero two-index read needs \(a\ge N/4\). Since \(\lambda>37\), the log-size of any meeting read exceeds \(5a-1\). At \(t=d\) this gives a bit floor above \(8640d-1>2^{767}\). The permitted compositions cannot introduce missing prime support. This is an obstruction for the stated physical source family. It leaves spectral anchors, other joint identities, and succinct algorithms outside that family open.


Run `python3 -B verify_short.py`, compile `g++ -O3 -std=c++17 anchor.cpp -lgmpxx -lgmp -o anchor`, and run `./anchor 25`, `./anchor 11`. The all-top block and whole stock remain open.
