# Exact modular content for the literal H91 coupled primitive block

This rank-16 test computes the exact gcd with a supplied composite modulus without factoring that modulus, expanding a cyclotomic polynomial, or constructing the joint norm pencil. It follows the physical decomposition in [#2480](https://github.com/Samsen879/a303656/pull/2480). The full support remains an open separate problem.

### Exact joint resultant

Keep the literal \(E,S\), \(g=\gcd(E,S)\), \(C=S/(657g)\), \(d=C/275\), and \(H=5215595d\). For a block \(t\mid H,\ r,s\mid d,\ a\in\{1,2\}\), put
\[
m_0=10368t,\qquad m_1=9\cdot5^a r,\qquad m_2=99s,\qquad
M=\operatorname{lcm}(m_0,m_1,m_2).
\]
Write \(K=\mathbb Q(\zeta_M+\zeta_M^{-1})\). Take all triples \(s_i=\zeta_M^{k_i}+\zeta_M^{-k_i}\) with \(\operatorname{ord}(\zeta_M^{k_i})=m_i\), and choose one representative \(\tau=(s_0,s_1,s_2)\) per **diagonal** Galois orbit. The conductors keep the 5-side and 11-side ordered.

Set
\[
A=38-s_0,\qquad B=356+s_1+s_2,\qquad J=49284-s_1s_2,
\qquad
F_\tau(X,Y,Z)=N_{K/\mathbb Q}(AX+BY+JZ).
\]
The last two residuals enforce the actual trace involution and the fixed trace polynomial. This norm form is one resultant in a primitive variable \(U\): substitute \(s_i=D_{k_i}(U)\) and take the resultant against \(\Psi_M(U)\).

With the previous primitive anchors \(P_t=\Psi_{m_0}(38)\) and \(R_m=\operatorname{Res}(F,\Psi_m)\), the exact identity is
\[
\boxed{\displaystyle
\gcd(P_t,R_{m_1},R_{m_2})=\prod_\tau \operatorname{cont}(F_\tau).
}
\]
The factors on the right have pairwise coprime support.

Here is why the content keeps all depths. For an integral triple \(A,B,J\) in a number field, the content of its norm form is the index of the ideal \((A,B,J)\). In a \(p\)-adic splitting field, the minimum coefficient valuation of a product is the sum of the minima, by primitive reduction. A prime of ramification index \(e\), residue degree \(f\), and ideal depth \(h\) contributes \(h/e\) in each of its \(ef\) embeddings, for a total of \(fh\).

For the block identity, a common hit forces \(s_0=38\) and both spectral equations \(F(s_i)=0\), since \(F(s_i)=s_iB+J\). The spectral phases remain distinct modulo \(p\), since their reciprocal orders differ. Conversely, the two equations \(F(s_i)=0\) give \(B=J=0\) to the same depth by subtracting and using the unit \(s_1-s_2\). The physical hit implies \(p\mid V_d^-\), so the signed guard excludes the conductor and discriminant primes. The resulting genuine split crossing has \(p\equiv1\bmod M\). Thus all the phase lifts are simple and their distances from the actual three traces give precisely the primitive resultant depths.

There is only one matching trace triple at a reference reduction above \(p\). The stabilizer before passing to the real field consists of multipliers congruent to \(\pm1\) modulo each \(m_i\). All three conductors share a factor of 3, forcing the signs to agree. The stabilizer is therefore exactly simultaneous inversion. Across the orbit representatives and their places, exactly one contributes to the rational prime.


### Exact modular identity

Keep the literal \(E,S\), \(g=\gcd(E,S)\), \(C=S/(657g)\), \(d=C/275\), and \(H=5215595d\). Use the order
\[
\mathcal A=\mathbb Z[\sqrt{-11},\alpha_1,\alpha_2,\sqrt{10}],
\qquad
u=(\epsilon^2,\alpha_1,\alpha_2),\quad \epsilon=3+\sqrt{10}.
\]
Its 16 squarefree monomials form an integral basis for this order. Its index in the maximal order is supported on \(2,3,5,11,23\). Strip from \(m\) the full support of the signed guard \(2\cdot3\cdot5\cdot7\cdot11\cdot19\cdot23\cdot31\cdot C\), giving \(m'\). The literal guard is coprime to \(V_d^-\), so this strip preserves the desired gcd.

Fix \(m_0=10368t\) with \(t\mid H\), and distinct ordered spectral conductors \(m_1,m_2\) in \(9\{r:r\mid C\}\). Put \(M=\operatorname{lcm}(m_0,m_1,m_2)\). For an orbit \(\tau\), choose its exponents \(k_i\) modulo \(M\), with \(M/\gcd(M,k_i)=m_i\). Bézout gives \(b_i\) with \(\sum_i b_i k_i\equiv1\bmod M\). Define
\[
v=\prod_i u_i^{b_i},\qquad
I=(m',\,u_i^{m_i}-1,\,v^{k_i}-u_i:\ i=0,1,2),\qquad
B=\prod_i\prod_{q\mid m_i\ {\rm prime}}(u_i^{m_i/q}-1).
\]
Then
\[
\boxed{\ [\mathcal A:I:B^\infty]=\gcd(m,c_\tau)^2.\ }
\]
Here the left side denotes \([\mathcal A:(I:B^\infty)]\). Omitting the three \(v^{k_i}-u_i\) rows gives \(\gcd(m,G_{\rm block})^8\) instead.

**Why the phase and depth agree.** The saturation discards exactly the places where an order is a proper divisor of its conductor. The surviving physical order forces the signed minus period. The two distinct spectral orders force the trace roots to split. The inert Pell case would make both \(\theta_i-2\) nonsquares, contrary to their product \(50000\) having symbol \((5/p)=-1\) on that branch. Thus every surviving \(p\) splits in \(L\). At such a place, \(u_i^{m_i}=1\bmod p^h\) reads the same depth as the primitive trace root, by the unit derivatives of \(X^{m_i}-1\) and \(X+X^{-1}\).

If the phases are \(u_i=z^{k_i}\), Bézout reconstructs \(v=z\) to the same depth. Conversely, if the three binomials pass then \(v\) has order dividing \(M\), and its powers have orders with lcm \(M\), so \(v\) is primitive. The ordered spectral labels fix the trace assignment. Without the phase equations, four spectral signs and two Pell signs give eight places. With them, only the two simultaneous inversions remain: the signs of a common multiplier must agree modulo 3. All selected places have the same capped depth.

**Why the modular saturation stays small.** Let \(Q=\mathcal A/I\), with \(|Q|\le(m')^{16}\), and take \(b=16\operatorname{bitlength}(m')\). The image of multiplication by \(B^b\) has stabilized. It is zero on the components where \(B\) is nonunit and full where \(B\) is a unit. Hence
\[
[\mathcal A:(I:B^\infty)]
=\frac{[\mathcal A:I]}{[\mathcal A:I+B^b\mathcal A]}.
\]
Both indices use 16 rows and at most 112 and 128 columns respectively, including the implicit modulus columns. The replay uses extended-gcd elimination while keeping residues bounded by \(m'\). With the conductor factorizations supplied, the ring-operation count is
\[
O\!\left((1+\textstyle\sum_i\omega(m_i))\log M+\log\log(2m')\right)
\]
plus fixed-dimension lattice work polynomial in \(\log m'\). No factorization of \(m\) or expansion in cyclotomic degree is needed.

### Verified controls

On the supplied composite modulus \(m=67763063787851521^2\cdot8566145281\), the archived native **nested** overlap gives saturated index \(p^2\) for its actual orbit and \(p^8\) for the whole ordered block. Doubling the second spectral phase keeps its conductor and gives index 1. Inflating the first spectral conductor by 13 keeps the unsaturated \(p^2\) hit, and the lower-order saturation removes it. The inflated label still divides \(9C\). The literal \(25\)–\(11\) top block returns 1 on this same supplied modulus.

These are modular reads, not a search for a complete-support modulus. The previous unit slices \(t\mid385\) and \(t\mid221\) retain their scope. Full-stock support, the top block away from this modulus, \(G_9\), and \(H_B\) remain unresolved. The original nine positives, 47 negatives, and literal \(e=73\) protection replayed unchanged. No GitHub writes were made.


## Reproduction

Run `python3 -B verify.py`. The independent root replay checks the true nested native overlap and exact valuations on the same unfactored composite input, the mismatched phase (unit), the saturation that removes an inflated conductor, and the literal top block (unit only on the supplied modulus).
