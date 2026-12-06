# Strip the known H91 factors before centered root recovery

**Strip known factors before searching for a centered root.** On an explicit infinite frozen H91 progression, this reduces the worst-case multiplier range by more than \(1400\times\) compared with keeping the known split factor and choosing its best CRT orientation. The bound concerns a search that treats the unresolved root as unknown. I also obtained an exact exclusion across the entire centered search range: a multiplier \(h\) with \(hD\) square cannot work, where \(D\) is the stripped factor. No tenth witness was found.

### Exact frozen progression and search

For \(t=957018684+3030034285770047\,j\), \(j\ge0\), the original Pell orbit gives
\[
W\equiv1232\cdot1439^2\pmod{1439^3},\qquad
W\equiv1186\cdot2017\pmod{2017^2}.
\]
Both valuations are exact throughout the progression. The Pell step is the identity modulo each displayed modulus. Put
\[
D=1439^2\cdot2017=4176644257,\qquad U=W/D .
\]
Since \(1439\) is inert and \(2017=44^2+9^2\) is split, \(W\) is a Gaussian norm exactly when \(U\) is.

The constructive search tests \(11+hU\) for a square \(r^2\) with \(0<2r<U\). A hit gives an actual pair. Using \(C=50Z^2+9\) and \(25W=C^2+44\), compute
\[
i_0\equiv Cr/22\pmod U,\qquad i_0^2\equiv-1\pmod U.
\]
A Gaussian gcd \(g=\gcd_{\mathbb Z[i]}(U,i_0+i)\) has norm \(U\). The two original coordinates are the coefficients of
\[
(2+i)\,1439(44+9i)\,g,
\]
whose norm is \(5W\). A full centered scan decides the branch in which the residual allocation is primitive. If an extra square divisor \(s^2\mid U\) is available, the same construction applies to \(U/s^2\), with the recovered coordinates scaled by \(s\).

The frozen divisibilities \(2^7 3^3 7^2 23^2\mid Z\) give a pre-sieve directly on \(h\). At each \(q\in\{2^{16},3^6,7^4,23^4\}\), test whether \(11+5D^{-1}h\) is a square modulo \(q\). The four tests are independent by CRT. In \(1\le h<300\), the only survivors are \(37,133,142,262,289\). These are sieve candidates.

### Why the known orientation gives a weaker guarantee

Suppose \(M\) is the retained known factor and \(U\) is coprime to it. For a fixed unresolved root \(b\bmod U\), the normalized CRT lifts modulo \(MU\) are
\[
\frac{aU^{-1}\bmod M}{M}+\frac{bM^{-1}\bmod U}{U}\pmod1,
\qquad a^2\equiv11\pmod M.
\]
Let \(G\) be the largest circular gap between the known nodes \(aU^{-1}\bmod M\), measured in integer units modulo \(M\). The exact worst-case centered radius \(B\), maximizing over the unresolved grid and minimizing over known orientations, satisfies
\[
\frac{UG-M}{2}\le B\le\frac{UG}{2}.
\]
The midpoint of a maximal gap gives the continuous worst case. A nearest point on the \(1/U\)-grid is within \(1/(2U)\) of that midpoint, which gives the lower bound.

For the literal progression above, \(M=2017\), \(U\equiv1272\pmod{2017}\), and the known nodes are \(851,1166\). Thus \(G=1702\). With \(U\ge2017\), the multiplier cutoff \(\lfloor(B^2-11)/(2017U)\rfloor\) is more than \(1400\) times the direct cofactor cutoff \(\lfloor(((U-1)/2)^2-11)/U\rfloor\). The limiting ratio is \(1702^2/2017\). This is a minimax statement about the unresolved residue grid. A particular root can land closer to a known orientation.

### An entire multiplier class is impossible

More generally, take any odd stripped divisor \(D>1\) with \(W=DU\) and \(C>275D^2\). Suppose a centered hit has \(hD=H^2\). Then
\[
(5Dr)^2-(HC)^2=275D^2+44H^2.
\]
The integer \(d_0=\prod_{p\mid D}p^{\lceil v_p(D)/2\rceil}\) divides both \(D\) and \(H\), so the positive difference \(5Dr-HC\) is at least \(d_0\ge3\). Centering gives \(H<\sqrt W/2\), hence \(44H^2<5HC\). The difference of squares is therefore at least \(6HC+d_0^2\), while its prescribed value is less than \(275D^2+5HC<6HC\). This contradiction excludes the class at every height satisfying the stated inequality.

On the frozen progression, every index is at least 2. The literal Pell value (Z_2=2cdot39480499cdot2496966) gives (50Z_2^2+9>275D^2); (Z) increases on the positive orbit. The excluded multipliers are exactly the class \(h=2017a^2\), \(a\ge1\), throughout the centered search range.

### Offline replay

The pinned verifier replayed the nine positives, 47 negatives and literal \(e=73\) gate. For an independent end-to-end positive control, at auxiliary \(Z=22\) the stripped cofactor search finds its first root at \(h=2390\), versus \(h=240694\) with the known split factor retained. The Gaussian construction returns \((348,-10821)\) and verifies its original integer norm. The code also checks the literal frozen negative at \(t=205\).


Run `python3 -I -B verify.py`. It reconstructs the frozen valuations with independent modular Pell operations using the literal pinned constants, without executing the archived source. The >1400 comparison is a worst-case guarantee on the unknown residue grid, not a speed measurement, and restricts the primitive residual branch. The centered root and H91 tenth still have not been found.
