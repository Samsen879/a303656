# A factorized eighth-layer veto and a genuinely surviving native line

**The row-28 veto factors across 121 genuine mod-\(1331\) parents.** On this plane it is \(10(a-5)^3\) after division by \(11^7\). It excludes 110 parents at level eight. The other eleven each have exactly \(31\cdot11^{21}\) original-coordinate roots modulo \(11^8\). I verified a full 32-coordinate eighth-layer root and a seventh-layer root in the **same** surviving parent that has no eighth-layer child.

### Scope and counts

Use catalog index 1, twist \(1\), gauge \(x_2=1\), and zero-based coordinate and row indices. Set \(p=11\). The unit graph below uses \(h=(x_{27},\ldots,x_{31})\) as its absolute free coordinates. The precise parents are the graph points modulo \(p^3\) at
\[
h_{a,b}=(114,0,41,33,44)
+p^2\big[(0,2,3,8,6)+a(5,10,1,0,3)+b(7,4,0,1,0)\big],
\qquad 0\le a,b<p.
\]
Use the displayed integer representatives in higher-layer evaluations. The two directions are independent modulo \(p\), so these are 121 disjoint parents. The previously checked parent is \((a,b)=(0,0)\).

| Parents | Number of parents | \(N_6\) per parent | \(N_7\) per parent | \(N_8\) per parent |
|---|---:|---:|---:|---:|
| \(a\ne5\) | 110 | \(p^{15}\) | \(22p^{17}\) | \(0\) |
| \(a=5\) | 11 | \(p^{15}\) | \(p^{19}\) | \(31p^{21}\) |

Here \(N_e\) counts all 32-coordinate roots of the original gauged equations modulo \(p^e\) in the specified mod-\(p^3\) parent. The result covers this plane through layer eight.

### Proof

The evaluator is polynomial over \(\mathbb Z_{(11)}\). Its only inverse denominators are units at \(11\). A rank-27 unit minor gives a unique implicit graph for the 27 regular coordinates at each positive precision in the catalog seed. The six residual rows on that graph are \(14,15,28,29,30,31\).

Put \(h=h_{a,b}+p^3u\). The graph's formal Taylor coefficients are \(11\)-integral, by recursive inversion of the unit minor. Consequently, modulo \(p^8\) the residuals have weighted support \(2i+2j+3|\nu|\le7\) in \(a^ib^ju^\nu\). The 55 Newton nodes of that lower set certify the following congruences coefficientwise. Each factorial through the relevant degree is a unit.

- Rows \(14,15\) are divisible by \(p^6\). Rows \(28,29,30,31\) equal \(p^7(10(a-5)^3,0,0,0)\) modulo \(p^8\), including every higher free-coordinate choice \(u\).
- Write \(u=(x,y,r,s,t)\), \(X=x-2r-7s-t\), and \(Y=y-7r-4s-t\). Modulo \(p\), the divided heads \(H=F_{14}/p^6\), \(B=F_{15}/p^6\) satisfy
  \[
  (H,B)(a,b,u)=(H,B)(a,b,X,Y,0,0,0)+((a-5)(r-4t),0).
  \]
  For \(a\ne5\), \(B\) has 22 zeros in \((X,Y)\) for each parent. The first head then fixes one of the three kernel digits. For \(a=5\), the simultaneous zeros are the line \(Y=2X+9-b\), with all three kernel digits free. This yields the stated seventh-layer counts.

At \(a=5\), both divided heads modulo \(p^2\) are quadratic in \(u\), so 21 nodes recover their full coefficients for each \(b\). Write a first-digit root with its literal representative
\[
u_0=(X,Y,0,0,0)+r(2,7,1,0,0)+s(7,4,0,1,0)+t(1,1,0,0,1).
\]
The next digit solves
\[
D_u(H,B)(u_0)\,\eta=-\frac{(H,B)(u_0)}p\pmod p .
\]
The divided right side here uses the actual head residues modulo \(p^2\). The matrix is constant along the three kernel directions at each \((X,Y)\). It has rank one at ten points of the line and rank zero at the point \(Y=10\).

For every rank-one point, projecting along the image leaves a quadratic in \(r+7t\) with exactly two distinct zeros. Thus \(2p^2\) first-digit kernel choices are compatible there. At the rank-zero point, both carries are independent of \(s\) and their common zero set in \((r,t)\) has exactly \(p\) points, giving \(p^2\) compatible choices. The verifier checks both assertions from the actual carry coefficients. Each compatible first digit contributes \(p^{5-\mathrm{rank}}\) next digits and \(p^{15}\) unrestricted top digits. Hence the eighth-layer count is
\[
10(2p^2)p^{19}+p^2p^{20}=31p^{21}
\]
per parent on \(a=5\).

### Matched controls

On \((a,b)=(5,0)\), the literal section \(u=(118,7,0,0,7)\) gives a full original-coordinate root modulo \(11^8\). In the same parent and over the same \((X,Y)=(1,0)\), \(u=(1,0,0,0,0)\) gives a genuine seventh-layer root. Its eighth-layer divided packet is \((66,33,0,0,0,0)\). The verifier independently tests the full 33-row original Jacobian at that root and finds the next-digit system inconsistent. On the distinct parent \((1,0)\), it assembles a genuine seventh-layer root with original row 28 equal to \(9p^7\bmod p^8\).

### Inline replay

Run `python3 -B verify.py FROZEN_DIR`, where `FROZEN_DIR` contains `ramified.py` and `final_cpp_canonical.json`. I ran this against the local frozen copies and checked both SHA-256 digests. [Pinned upstream path](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
