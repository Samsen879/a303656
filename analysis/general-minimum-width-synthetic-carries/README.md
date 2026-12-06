# Minimal-width carries in arbitrary degree (synthetic arithmetic)

The minimal top-digit width is \(\lceil P(c)/c^{d-1}\rceil\) for every integer radix \(c\ge2\) and every monic \(P\in\mathbb Z[X]\) of degree \(d\ge1\) with \(P(c)>0\). The same carry rule works in all four radix and degree parity combinations. It terminates at width one, where it can require \(c^{d-1}\) folds even for a small input. Exact modular equality needs a separate residue check whenever the accepted digit range is redundant.

### Minimal width and termination

Put \(M=P(c)\), \(B=c^{d-1}\), and \(h=\lfloor c/2\rfloor\). Carry the lower \(d-1\) digits into \([-h,c-h-1]\), leaving the top coefficient unrestricted. The lower digits represent every integer in \([L,L+B-1]\) exactly once, where \(L=-h\sum_{i=0}^{d-2}c^i\). Adding \(h\) to each digit gives the ordinary unsigned radix expansion and proves uniqueness.

Set \(w=\lceil M/B\rceil\), \(g=\lfloor w/2\rfloor\), \(A=L-gB\), and \(U=wB\). Restrict the top digit to \([-g,w-g-1]\). The accepted vectors then represent precisely the consecutive integers in \([A,A+U-1]\), so they cover all \(M\) residue classes. Any fixed top alphabet of \(k\) digits can cover at most \(kB\) classes. This proves minimality even among nonconsecutive top alphabets. The width itself can be computed with coefficient carries by folding the monic term into the top coefficient, carrying the lower digits unsigned, and adding one to the resulting top coefficient if any lower digit is nonzero.

After each lower carry, let \(t\) be the top coefficient and take \(q=\lfloor(t+g)/w\rfloor\). Stop when \(q=0\). Otherwise subtract \(qP(c)\) in coefficient form and repeat. To see why this terminates, let \(y=V-A\) for the current value \(V\). Then \(q=\lfloor y/U\rfloor\). Write \(y=qU+r\) with \(0\le r<U\), and put \(\delta=U-M\). The next shifted value is

\[
y'=r+q\delta,\qquad 0\le\delta<B.
\]

For \(y\ge U\), one has \(0\le y'<y\). For \(y<0\), one has \(y<y'<U\). Thus each fold strictly reduces the integral distance to the acceptance band, without crossing to its far side.

When \(w\ge2\), each new quotient has magnitude at most \(\lceil |q|/2\rceil\), and the final unit quotient takes at most two folds because \(2M>U\). At width one there is a sharp example for the unit-step regime. For any chosen \(c\) and \(d\ge2\), use the synthetic polynomial \(P(X)=X^d-cX^{d-1}+1\). Then \(M=1\) and \(U=B\). Starting at \(y=2B-1\) takes exactly \(B\) folds to reach \(B-1\).

### Exact zero and equality with redundant digits

Write \(U=kM+r\), \(0\le r<M\). For a shifted residue \(j=(V-A)\bmod M\), there are \(k+1\) accepted vectors when \(j<r\), and \(k\) otherwise. In particular, if \(w\ge2\), two accepted vectors are congruent exactly when their values differ by \(0\) or \(\pm M\). This gives a short exact zero test. Lower-balance the coefficient vectors for \(M\) and \(-M\), keeping the full top coefficient, and compare the accepted input with those two vectors and the zero vector.

For **every** width, one may also compute the unsigned digits of the least nonnegative residue directly. It carries the signed input to obtain its sign and magnitude, then performs radix long division on digit vectors. Each new dividend is below \(cM\), so the quotient digit lies in \([0,c-1]\) and can be found by binary search. For a negative input with nonzero remainder \(R\), it returns the digits of \(M-R\). Thus zero has the empty digit vector, and equality of the resulting residue vectors is exact. Once the unsigned digit vectors are available, division takes \(O(nm\log c)\) digit operations for an \(n\)-digit magnitude and an \(m\)-digit modulus, with \(O(m)\) auxiliary digit storage. The routine does not assemble \(M\) as a scalar integer.

Three synthetic controls distinguish the cases. Vectors are least significant digit first.

| Radix and polynomial | Two accepted vectors | Values and common residue |
|---|---|---|
| \(c=2,\ P=X^2-X+1\) | \((-1,-1)\), \((0,0)\) | \(-3,0\), residue \(0\bmod3\) |
| \(c=3,\ P=X^3-X^2+1\) | \((-1,0,-1)\), \((0,0,1)\) | \(-10,9\), residue \(9\bmod19\) |
| \(c=2,\ P=X^3-2X^2+1\) | \((-1,-1,0)\), \((0,0,0)\) | \(-3,0\), residue \(0\bmod1\) |

The first example disproves comparing balanced digit vectors as a modular zero test. The third shows why the \(\pm M\) shortcut cannot be used at arbitrary width one. If the intended equality is instead in \(\mathbb Z[X]/(P)\), compare monic polynomial remainders. For example, \(X\) and \(2\) already have distinct remainders for \(X^2-X+1\), though their evaluations at \(2\) coincide.



Run `python3 -IB verify.py` for an independent scalar-oracle check of carry steps, widths, redundancy, sign, both radix parities and both degree parities. The checker tests the carry theorem and the exact accepted-band formula. The separate digit long-division description is an algorithmic observation; the checker does not benchmark its complexity.
