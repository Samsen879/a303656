# Recover two-square witnesses from the primitive perpendicular lattice

The equivalence and recovery are factor-free given an actual square-norm lattice vector. Gauss pivots are just one finite subset of that lattice; their failure is not a nonnorm certificate. Run `python3 -I -S -B verify.py`.

**The primitive three-square lattice gives an exact reduction, but no new certificate for \(C\).** I Gauss-reduced the lattices perpendicular to the three known ternary witnesses. Across 245 first-vector pivots, every norm was nonsquare and coprime to \(C\). The three final second-vector norms also had both properties. Thus this descent produced neither a square witness nor a proper gcd. The original rank-seven \(C\) remains **UNKNOWN**.

### What the lattice test decides

For a primitive ternary witness \(v\) with \(\|v\|^2=C\), let \(L=v^\perp\cap\mathbb Z^3\). A primitive basis \(a,b\) has \(a\times b=\pm v\). With Gram entries \(A=a\cdot a,\ B=a\cdot b,\ H=b\cdot b\), its determinant is \(AH-B^2=C\). The exact reduction is
\[
C\text{ is an integer two-square norm}
\quad\Longleftrightarrow\quad
L\text{ contains a vector of nonzero square norm}
\quad\Longleftrightarrow\quad
X^2+CY^2=AZ^2\text{ has a nonzero rational point}.
\]
The last equivalence follows by completing the square in \(A r^2+2Brs+Hs^2\). For the first, a square-norm vector gives a rational unit vector perpendicular to \(v\). A rational Householder reflection sends that direction to the third coordinate axis, leaving a rational two-square representation of \(C\). Conversely, reflecting \(v\) to an integer witness \((u,w,0)\) gives a rational unit vector in \(v^\perp\), which can be cleared to an integer square-norm vector.

The rational-to-integer step needs no factorization. Write the rational pair as \((U/d,V/d)\) with \(\gcd(U,V,d)=1\), and put \(g=\gcd_{\mathbb Z[i]}(U+iV,d)\). Each prime dividing \(d\) is odd and split, and only one of its Gaussian orientations divides \(U+iV\), by primitivity. The identity \(U^2+V^2=C d^2\) then gives \(N(g)=d\) and \(g^2\mid U+iV\). Gaussian Euclid recovers the integer pair from \((U+iV)/g^2\).

**Why the reduced conic does not remove the inert-prime issue.** In each literal lattice the third coordinate \(v_3\) is invertible modulo \(C\). Orthogonality gives the exact identity
\[
\left(\frac{v_1a_2-v_2a_1}{v_3}\right)^2\equiv-A\pmod C.
\]
Since \(A\) is a unit, at every \(p\mid C\) the character of \(A\) is the character of \(-1\). At an inert prime, \(X^2-AZ^2\) has even valuation whenever it is nonzero. The reduced equation \(X^2-AZ^2=-CY^2\) therefore retains the original odd-inert obstruction. The descent puts the question in a smaller binary form and provides exact witness recovery. It did not supply the rational point or the missing local factor information.

A matched control shows both sides. For \(49=2^2+3^2+6^2\), the perpendicular vector \((15,26,-18)\) has norm \(35^2\). The reflection gives \((196/53,315/53)\), and Gaussian Euclid recovers \(49=7^2+0^2\). For \(161=1^2+4^2+12^2\), the first basis norm \(17\) is likewise nonsquare modulo \(7\), but \(v_7(161)=1\) precludes a rational point. In the positive control the corresponding norm \(13\) is also nonsquare modulo \(7\), where \(v_7(49)=2\).

### Inline replay

