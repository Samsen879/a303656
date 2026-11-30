# Elliptic half-translation limits at literal rank 7

`python3 -I -S -B verify.py` checks three frozen witnesses of the exact original cofactor and two matched controls. The short Weierstrass equation is over the residue algebra of C (or of the control integer), where u²+v²+w²=0. The result concerns torsion and x-coordinate equality of halves of one marked point, not arbitrary elliptic factoring algorithms.

**Rank-seven \(C\) remains UNKNOWN.** The prior work used Gaussian lattices, three-square orbit comparisons, and norm-one tori. I used the same three exact ternary witnesses to construct elliptic curves with full rational \(2\)-torsion. This gives a new exact obstruction to factoring \(C\) by comparing the four halves of a marked point. The replay also verifies that the degree-five test can detect an odd inert valuation on a matched control.

### Elliptic reduction and its limit

For any of the three witnesses \(C=u^2+v^2+w^2\), work modulo \(C\) and set
\[
A=u^2v^2+u^2w^2+v^2w^2,\qquad B=(uvw)^2,\qquad P=(0,uvw).
\]
The curve is
\[
\mathcal E:\quad y^2=x^3+Ax+B=(x+u^2)(x+v^2)(x+w^2).
\]
The replay checks that the squares are pairwise distinct and nonzero at every prime dividing \(C\), so all these reductions are smooth.

The four halves of \(P\) have explicit coordinates. Choose signed \(r,t,z\) from \(u,v,w\) with \(rtz=-uvw\). Put \(S_1=r+t+z\), \(S_2=rt+rz+tz\). Then \(Q=(S_2,-uvw-S_1S_2)\) satisfies \(2Q=P\). Indeed, subtracting the square of the line \(y=-uvw-S_1x\) from the cubic gives \(x(x-S_2)^2\). The four sign choices give the four halves, differing by rational \(2\)-torsion.

For odd \(k\), a half \(Q_i\) can satisfy \([k]Q_i=O\) only if \([k]P=O\). Two distinct finite points \([k]Q_i,[k]Q_j\) can have equal \(x\)-coordinates only if they are negatives, which implies \([2k]P=O\). For even \(k\), all four images equal \([k/2]P\). Thus varying the half cannot reveal new support beyond the indicated torsion test on \(P\). This is a statement about the final identity and \(x\)-collision tests. It leaves other elliptic constructions open.

For all three literal witnesses, unit-denominator computations certify that \([2]P,[6]P,[10]P\) are affine at **every** divisor prime. Thus the half-comparison tests for \(k=1,3,5\) have empty support.

### A degree-five test with matched controls

For the marked point, the degree-five condition is
\[
[5]P=O\quad\Longleftrightarrow\quad
F_5=A^6-32A^3B^2-256B^4=0
\]
over each good residue field. To see this, put \(\lambda=A/(2uvw)\), so \(x(2P)=\lambda^2\) and \(y(2P)=-uvw-\lambda^3\). Comparing \(x(2P)\) and \(x(3P)\) gives the displayed equation after clearing denominators. If \(A=0\), \(P\) has order three and \(F_5\ne0\). Completing the square also shows that any prime hit by \(F_5\) must have \(2\) as a quadratic residue.

On the two matched controls, the saturated gcd with \(F_5\) returns:

| Integer | Three-square witness | Saturated block | Exact conclusion |
|---:|---|---:|---|
| \(28241\) | \((1,4,168)\) | \(31\) | \(v_{31}=1\), so no two-square norm |
| \(89643041\) | \((1,4,9468)\) | \(31^2\) | \(496^2+9455^2\) |

The triples agree modulo \(31\) and give the same marked point of order five there. Their different valuations explain why the same local elliptic hit has different norm consequences. On the literal \(C\), the degree-five gcd is \(1\) for every witness.

