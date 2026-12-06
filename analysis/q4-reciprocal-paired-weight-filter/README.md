# Reciprocal and paired-trace weight filters

The algebra and rank-six arithmetic control are independent of the native geometry. The native application below is conditional on the stated complete finite excision, purity and nonempty interior hypotheses. Neither original signed root is decided.

The reciprocal-conjugate filter has an exact **native obstruction at \(2\)**. The full residual polynomial and its reciprocal-conjugate are congruent modulo \(16\), so their modular gcd retains the entire infinity factor. I also verified a corrected filter on the genuine rank-six control. Two paired moments modulo \(2^8\) recover enough of its pure factor to exclude both signs. An independent reciprocal gcd modulo \(10091\) gives signed residues \(5099\) and \(7235\).

The native computation still needs the infinity factor, or a certificate that its spectrum has a single weight together with the paired trace data. Neither native signed root is decided. The checkout stayed read-only at `21ca85cc4eb2058ea165ceedabeb60425532a54d`.

### Exact filter and its limit at \(2\)

Use the established residual boundary sequence after the horizontal removals and **both** finite \(u\)-exclusions. Its weights are zero on the pure quotient and integral \(-h<0\) on the infinity invariant factor. That weight statement is the geometric input. The following filter is algebraic. [Deligne, *Weil II*, §§1.8.4 and 3.2.3](https://archive.numdam.org/item/PMIHES_1980__52__137_0/)

For \(P(T)=\det(1-TF)=\sum_{j=0}^d c_jT^j\), set
\[
P^\#(T)=T^d\overline{P}(1/T)/\overline{c_d}.
\]
It replaces each eigenvalue \(\lambda\) by \(1/\bar\lambda\). Thus, if \(P=P_0Q\) with \(P_0\) the pure factor, then \(P^\#=P_0Q^\#\), and \(Q,Q^\#\) have disjoint complex radii. The **exact** gcd is \(P_0\), normalized to have constant term one. A modular certificate can use the proposed \(P_0\), the two cofactors, and a Bézout identity for their unit ideal.

For a weight-\(-h\) eigenvalue, \(1/\bar\lambda=p^h\lambda\). All normalized eigenvalues are \(2\)-adic units and \(1009\equiv1\bmod16\). Hence
\[
P^\#\equiv P\pmod{16}.
\]
The native interior factor is nonempty for both tuples by the established infinity-invariant bounds, so the unit-resultant hypothesis fails at \(2\). Conjugation preserves the chosen prime above \(2\) on the cyclotomic coefficient field, since \(2^{252}\equiv-1\bmod1009\).

There is a stronger **formal finite-precision obstruction**. Take the genuine pure fibre spectra
\[
U=\mathrm{Kl}_2(303)^{\otimes2}(1),\qquad
V=(\mathrm{Kl}_2(303)\otimes\mathrm{Kl}_2(606))(1).
\]
The determinant \(p\) of the rank-two fibre gives a \(+1\) eigenvalue in \(U\). The replay below excludes both signs in \(V\). Compare \(U\oplus p^{-1}V\) with \(V\oplus p^{-1}U\). They have the same two weight multiplicities and congruent whole polynomials modulo \(16\). Taking \(2^{m-4}\) copies of each for \(m\ge4\) raises the congruence to \(2^m\), since squaring raises the precision by at least one. All positive and negative power traces also agree at that precision, while the pure signed values differ even modulo \(2\). A common sign twist gives the comparison at \(-1\).

These assemblies use genuine spectra to test what the modular data can determine. They are not alternative models of the native compact quotient. Exact full characteristic data over the coefficient field would separate their pure factors. [Katz, *Gauss Sums, Kloosterman Sums, and Monodromy Groups*, §§4.1 and 7.4.3](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf)

### A pinned filter with a small precision cost

If the interior spectrum has one known weight \(-h\), take the two traces on the **same** residual quotient,
\[
t_n=\operatorname{tr}(F^n),\qquad
t_n^\#=\overline{\operatorname{tr}(F^{-n})}.
\]
Then the pure trace is
\[
\boxed{\displaystyle
t_{0,n}=\frac{p^{hn}t_n-t_n^\#}{p^{hn}-1}.}
\]
The precision loss at \(2\) is exactly \(4+v_2(hn)\). With two distinct interior weights, the two streams at a single \(n\) give only two equations for the pure trace and the two weighted traces. A one-weight classification, a separate infinity trace, or richer matched spectral data is needed to use this selector on the native quotient.

The control uses \(V\oplus\{+1/p,-1/p\}\). The scalar pair is the established horizontal-boundary spectrum of an excluded nonsquare orbit, checked at \(b=458\) for \(A\) and \(b=188\) for \(11A\). The opposite \(u\)-addresses have additive trace zero. Here \(h=2\). The first two pure traces are recovered modulo \(4\), and \(e_2=(t_{0,1}^2-t_{0,2})/2\bmod2\) is nonzero. The pure rank-four polynomial is reciprocal, so both signed evaluations reduce to \(e_2\). The odd-prime check computes conjugation before specialization, using the reality of the two raw fibre traces.

A rational infinity excision preserves the signed-root question because the removed spectrum lies strictly inside the unit circle. Taking its saturated intersection with the free compact lattice and forming the cone along the degree-one truncation preserves the top torsion and its Frobenius action. Thus the arithmetic test on the pure cone still uses the corrected length \(h_{146}-h_{148}\).


