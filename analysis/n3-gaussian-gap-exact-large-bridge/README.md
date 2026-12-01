I obtained an **exact Gaussian residue test for the unbounded mixed region**. For each oriented exponent tuple with \(k>16L\) that passes the signed size bound, the bridge is equivalent to one Gaussian norm comparison on a uniquely determined reduced residue. This excludes a literal mixed example outside the earlier exponent cone. It does not exclude a complete mixed assignment or decide the literal \(C\). **\(C\) remains UNKNOWN.**

### Gaussian orientation and the square gap

Let \(X=W-U=d k_X\), \(Y=W+U=e k_Y\), with \(de=r\) and \(k_Xk_Y=k\). At a prime power assigned to \(X\), \(W+iV\) and \(U+iV\) select the same Gaussian prime. At a prime power assigned to \(Y\), they select opposite Gaussian primes. This follows from \(W\equiv U\) or \(W\equiv-U\), respectively, modulo the entire assigned prime power.

Choose the primitive Gaussian divisor \(\gamma\mid W+iV\) of norm \(k\). For each exponent tuple there are exactly 16 prime-orientation choices up to units. Write \(W+iV=\gamma\lambda\), so \(N(\lambda)=L\) and \(\gcd(\gamma,\bar\gamma)=1\). The trace equation forces
\[
\lambda\equiv (X+Y)\gamma^{-1}\pmod{\bar\gamma}.
\]
Let \(\lambda_0\) be the nearest-to-zero residue in this coset, obtained by rounding both coordinates in the Gaussian lattice. Its squared distance is exact. Any two distinct coset members are at distance at least \(\sqrt{k}\). Thus for \(k>4L\), \(\lambda_0\) is the only possible member of norm \(L\).

For **\(k>16L\)** and \((X+Y)^2\le4Lk\), the single comparison \(N(\lambda_0)=L\) is necessary and sufficient for that orientation. Indeed,
\[
\Delta=2\Re(\gamma\lambda_0)-(X+Y)
\]
is an integer divisible by \(\bar\gamma\) and, by conjugation, by \(\gamma\). Hence \(k\mid\Delta\). If the norm comparison passes, the size bound gives \(|\Delta|\le4\sqrt{Lk}<k\), so the exact trace follows. Taking \(V=\Im(\gamma\lambda_0)\), \(W=\Re(\gamma\lambda_0)\), and \(U=(Y-X)/2\) then recovers a primitive bridge point. This is the non-Archimedean gap. Real balance alone gives only the size inequality used in the proof.

### Exact controls and global formulation

- **Positive control.** For \(n=5,\ L=8,\ r=3\), the point \((U,V,W)=(-7,-26,22)\) has \(k=145>16L\). With \(\gamma=1+12i\), residue reduction gives \(\lambda_0=-2-2i\), of norm \(8\), and their product recovers \(22-26i\).
- **Literal mixed control.** The exponent tuple \((8,1,10,4)\), with \(P\) alone on the \(X\) side and \(d=P\), passes the exact signed size bound and the \(2,7\) seed conditions. Here \(k\) has 933 bits. Across all 16 orientations, the smallest reduced-residue norm has **921 bits**, while \(L\) has **882 bits**. This excludes that tuple even though it lies outside the earlier \(\max(a,b,c)\le2f\) exclusion.

There is also an exact global formulation for any fixed donor \(\lambda\) of norm \(L\). Write \(\gamma=\gamma_X\bar\gamma_Y\) and \(z=\gamma_X/\gamma_Y\). The trace equation is equivalent to
\[
|dz-\bar\lambda|^2=n.
\]
For each fixed split assignment and Gaussian orientation, \(z\) lies in a rank-four multiplicative group. The resulting three-term equation in \((z,\bar z,z\bar z)\) is nondegenerate. A vanishing proper subsum would either equate a negative real term to the positive right side or force \(L=de=r\), whereas \(L=n+r\). The uniform \(S\)-unit theorem therefore bounds the number of candidates for each \((d,\lambda,\text{orientation})\) by \(\exp(5\cdot18^9)\). This is a global cardinality bound. It supplies no usable exponent cutoff or enumeration of the remaining solutions. [Evertse–Schlickewei–Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604)



Run `python3 verify.py` for the positive and original mixed controls. For the global form, divide the trace equation by kY to get `2 Re(z λ)=d|z|²+e`, equivalent to `|dz−conj(λ)|²=L−de=n`. Normalizing its three monomials gives the stated rank-four nondegenerate equation. It bounds the number of points, not their heights. No complete mixed assignment or literal-C decision is claimed.
