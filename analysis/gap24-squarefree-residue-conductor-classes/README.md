# Pointwise Gap-24 conductor reduction on full-width squarefree row classes

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Independent from the [#3687 heavy-square pointwise tail](https://github.com/Samsen879/a303656/blob/118ee900ee495df8dd117f92390061d11e63cb35/analysis/gap24-prime-square-fullwidth-tail/README.md). This covers sparse selected short-coordinate classes, not unrestricted squarefree rows.

There is a pointwise saving on a **squarefree subfamily with many long moduli and full angular extent**. Put
\[
 B=X^{2/5},\qquad P=X^{7/125},\qquad A=\lfloor X^{1/300}\rfloor.
\]
Use squarefree long coordinates \(q\asymp B\) with a prime factor \(p\asymp P\). For each \(q\), retain any fixed set of at most \(A\) unit classes of the other primitive coordinate \(c\bmod p\), across the entire angular block. The positive lattice count in **every** original real interval of length \(H\) is
\[
 \boxed{O_{C,\xi}(HX^{-1/300+\xi}).}
\]
This is independent of the heavy-squareful tail. There are \(\gg B/\log X\) eligible long moduli even with \(q\equiv1\bmod216\cdot13^2\). The selected residue classes extend across the angles; their density among the short coordinates is \(A/p\), rather than the full primitive row set.

### Conductor reduction on the residue class

Write \(q=pv\) and \(c=a+pj\), where \(a\) is a retained unit class. For the original determinant equation, let \(k=24/d\) in gcd fibre \(d\). The exact endpoint Fourier phase has inverse factor
\[
 e_q(-hk\bar c)
 =
 e_p(-hk\bar v\,\bar a)\,
 e_v\!\left(-hk\bar p^{\,2}\overline{j+a\bar p}\right).
\]
The first factor is constant on the class. The inverse sum now completes modulo the **squarefree** \(v\), with all its prime factors retained.

If \(F_\pm(c;m)\) are the two literal quadratic endpoints for the top coordinate, the real phase on this progression is \(F_\pm(a+pj;m)/p\) over modulus \(v\). Writing \(N=B/P\) and \(Y_p=\sqrt X/P\), its third derivative in \(j\) is \(O(Y_p/N^3)\). One lag followed by rational completion therefore gives, on each class, the floor discrepancy budget
\[
 X^\xi\left[
 \frac{N}{K}+\frac{N}{\sqrt S}
 +N^{3/4}\left(1+\left(\frac{K Y_pS}{N^2}\right)^{1/4}\right)
 \right].
\]
Here the two-pole Weil bound is applied at every prime of \(v\), and the exceptional lag and harmonic divisibilities are averaged. The positive endpoint guard includes the integer equality atoms. [Pinned short-lag prime-field completion #3629](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-paired-shell/README.md)

Take \(K\asymp N^{3/7}Y_p^{-1/7}\) and \(S\asymp K^2\). The discrepancy per retained class is
\[
 O_\xi(X^\xi N^{4/7}Y_p^{1/7})
 =O_\xi(X^\xi B^{4/7}X^{1/14}P^{-5/7}).
\]
The literal progression length contributes \(O(H/(P\sqrt X))\) per class. Summing over \(O(B)\) eligible moduli and at most \(A\) classes gives the discrepancy exponent
\[
 \frac7{10}-\frac57\frac7{125}+\frac1{300}
 =\frac{199}{300}.
\]
The gain comes from the reduced completion modulus; the candidate rows themselves are too numerous for a cardinality bound at scale \(H\).

The original phases are kept in the geometric count and may be discarded only in its positive upper bound. The estimate is uniform for real physical levels, so applying it on each ray of the original four-disk average retains both actual endpoints. The original signed Brun contribution on this subfamily is bounded by the displayed count times \(a_vX^\xi\).



### Details and exact replay

The progression step p reduces both the number of short-coordinate terms and the completion modulus to scale N=B/P. Exact decomposition into mod p and v uses additive CRT with inverse p squared at v; the mod-p phase is a fixed unimodular factor for each class, not identically one. From the original quadratic endpoint third derivative O(Y/B³), the third derivative of the scaled endpoint F(a+pj;m)/p is O(Y p²/B³)=O(Y_p/N³). The classical lag K and S balance is inside the legitimate ranges 1≪K≪S≪N, as checked by exact exponent arithmetic. A positive count may discard the original phase constraints and retain its arithmetic fixed-13 coefficient envelope at the end, as in #3683; the original CRT lifts are not replaced in signed formulas. If the geometric convention subtracts a deterministic orbital mean, the same progression-length term pays it by absolute domination. The selected class density is about A/P, and the number of rows can be much larger than H. Counting squarefree long moduli uses primes in a fixed unit class and squarefree complementary factors in a fixed unit class of M, coprime to the selected prime. Counting pairs (p,v) gives ≫B/log X by the fixed-progression prime theorem and elementary squarefree Möbius density. Since q≤O(B), the number of primes of size P in any q is bounded uniformly, so this is also a lower bound on distinct long moduli. These cardinalities describe chosen rows, not a density-one pointwise estimate.

Run `python3 -I -B replay.py | cmp - replay.out`. It verifies a native squarefree long modulus including the prime p in the required range, exact CRT phase including the nontrivial mod-p factor, and the literal equality-atom count 0,1,1,0 in both actual phases and radial branches.
