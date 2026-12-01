**The rational affine family \(d=4^n u^8c^2\), with \(c,u\in\mathbb Q\) and \(n\in\mathbb Z\), is excluded at every height.** The proof couples the two embeddings at each of 5 and 17. I also obtained a denominator restriction for arbitrary Gaussian rational affine parameters. Literal \(C\) and global \(T\) remain **UNKNOWN**.

### Coupled exclusion over \(\mathbb Q\)

For rational \(c,d\), the projective parameter \([1:c:d]\) has the same reduction at both embeddings of a split prime. I intersected the necessary residue screens for the corrected pair \(N=A+sB,\ E=\bar D=z\bar B-s\bar A\) at those embeddings. The results are:

| Prime | Joint surviving sectors | Necessary residues of \(d/c^2\) |
|---:|---:|---|
| 5 | 2 | \(1,3\) |
| 17 | 10 | \(3,6,8,9,10,12,13,15\) |

All these sectors are integral, with \(c,d\) both units. In the proposed family, this also makes \(u\) a unit at both primes. At 5, \(u^8=1\) in the residue field and \(4^n=(-1)^n\), so the first row forces \(n\) even. At 17, even \(n\) gives \(4^n\in\{1,-1\}\), and \(u^8\in\{1,-1\}\). Their product is excluded by the second row. The unit conditions also rule out \(c=0\) or \(u=0\).

### A denominator restriction for the full pair

At an odd finite place where \(s\) has a pole in its coefficients and both \(B\) and \(\bar A\) have nonzero reductions, clear a common denominator and reduce. The paired supports become \(kB\) and \(-k\bar A\), where \(k\) is a nonzero residual polynomial of degree at most one. For each irreducible residual factor \(f\) on which \(h=-zgJ\) takes a nonzero nonsquare value, a necessary condition is
\[
v_f(B)\equiv v_f(\bar A)\equiv v_f(k)\pmod2.
\]
An odd residual multiplicity forces a root field of odd residue degree over the residue field of \(f\), so the nonsquare persists there. This proves the condition even at repeated residual factors. In particular, a nonsquare factor of odd multiplicity in exactly one of the two fixed polynomials rules out **every** denominator direction at that place.

If one reduction is identically zero, start with the primitive normalization of that individual support instead; no general assertion is made here at the inert places above 3 and 7. The split-place screen below has nonzero reductions.

There is a literal example at \(5,\ i\equiv-2\). The factor \(z+3\) is simple in \(B\), absent from \(\bar A\), and its ordinate is a nonsquare unit. Choosing \(k=z+3\) doubles its multiplicity in the numerator but makes it simple in the denominator. Thus this direction fails the simultaneous test even though it removes that particular odd-multiplicity veto from the numerator.

### Exact replay

The following PARI/GP replay verified the coupled tables and the denominator example.

Run `python3 wave250_rational_coupling.py` with SymPy (independent) or `gp -q verify.gp` with PARI/GP.
