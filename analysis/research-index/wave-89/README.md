# A303656 theorem index · Wave 89

The #787 anchor is 97e92b7b4df474003ba4898ac63ea916c31d10f4. The scopes of #367, #356, #693 and #765–774 are retained. Both #1185 bounds remain \(224883775765992/10^{18}\) overall and \(227576280560369/10^{18}\) in every fixed mod-216 slice.

## #1390 · Fully aligned gate with arbitrary nonzero integer \(t\)

In the original coefficient boxes, let \(F_i-F_0=T^2L_i\) and both full norm differences be \(T^2D\Delta_i\). The native multiplier is assumed nonzero. Set \(S=T/t\), \(\widehat L_i=t^2L_i\), and \(\widehat D=t^2D\). Comparing the highest \(y\) coefficients directly recovers \(\widehat L_i=[y^2](F_i-F_0)\), a Gaussian integer low linear form with each component bounded by \(2B\), and \(\widehat D=[y^4](N(F_i)-N(F_0))\), with integer low coefficients bounded by \(8B^2\). In particular the denominators in monic \(S\) never enter the lattice's numerator coefficient box.

Divide the directions by \(z=5^\zeta\), with \(q_0=w/z=5^J\). Formal independence of the two directions follows from comparing the \(v^2\) coefficient after eliminating their common projection, as in #1333. The native determinant stays nonzero because its low-to-high \(q_0\) blocks have bounded integer coefficients and separated valuations. Solving the two real projection equations recovers exactly \(N(\delta M_1-S^2M_2)/(4G^2 S^2\delta)\). For \(M_1\), the first nonzero block is tested by the original \(5^{40000}\) lattice with the verified \(2B\) directions. For \(M_2\), each nonzero leading coefficient of a direction or their difference has norm at most \(32B^2\), so each split valuation is less than 40000. This bounds the three-factor remainder by 120000. If \(r\) of the three constant direction blocks vanish, \(r=0,1,3\), and \(v_5(G)\) is at least \(0,J,2J\) respectively.

The bound \(5^{20000}>8B^2\) gives \(0\le d_0\le19999\) in \(v_5(\delta)=kJ+d_0\), \(k=0,1,2\). With \(5^{10000}>2^{21130}\), the valuation shift of \(S\) from its leading \(z\) or \(w\) exponent is between \(-9999\) and \(9999\). The \(ty\) term lies beyond those blocks. If \(b=c=0\), \(S=y\), whose exponent puts it in the inner case directly. For \(k\le2j\) with \(j\) the leading \(z,w\) index of \(S\), one has \(2v_5(S)-d\ge656153\). The numerator is then determined by \(\delta M_1\) on both split embeddings, since the two leading \(M\)-block indices obey \(r\ge\epsilon\). In the outer case \(j=0,\ k=1,2\), the exponent \(2\tau\) lies between 676152 and 716148. The leading blocks of \(\delta M_1\) and \(S^2M_2\) have indices \(k+\epsilon,r\); at equality the former wins since \(19999+39999<676152\). There is no untallied cancellation on either split component.

The independent exact integer check evaluated the corners of these valuation intervals after verifying domination in every branch. Its highest envelope is \(-576155\), consistent with the source's strict \(<-570000\). Adding \(H\) leaves this negative valuation unchanged. The initial harness guessed the exact corner value three units too high. The archived receipt records that local assertion failure, and the rerun computes the endpoint from the integer intervals.

The original #1333 verifier was rebuilt and rerun, giving 46438 46440 PASS 14700. A separate Python check used the Wave 78 exported basis to verify both split kernels through conjugation, determinant norm \(5^{40000}\), and the two length bounds against \(2^{37966}\). The \(T=5y-21z\) example independently verifies both identities on 117649 degree-six interpolation points, gives small integer target \(819\) with coordinates \((7,-8),(27,-8),(7,12)\), and has native valuation \(-696150\). The native valuation can also be read by dividing the row by \(2zT\), where the second numerator coordinate is a 5-adic unit and the first has positive valuation. This audit verifies the direct all-aligned extension. The cited branch table describes separate theorems and is beyond the new replay scope.

## #1389 · Degree \(2p\) with arbitrary positive product radii

For prime \(p\ge3\), \(2p<p^2\) makes the \(p\)-part of \(\gamma!\) exactly \(\prod_i p^{\lfloor\gamma_i/p\rfloor}\). The proposed integer-valued basis uses ordinary low powers and the required powers of \(h_i=(x_i^p-x_i)/p\). Its coefficients in the tensor-binomial basis are integral by finite differences. The distinct top monomials give a triangular change of basis with \(p\)-unit diagonal, proving saturation. Translation handles arbitrary integral centers. Substitution into each \(h_i\) gives the same block supports, with the two-denominator columns restricted to the square and pair blocks. The exceptional spill columns are exactly those whose low term contains \(z_i^p\). Ordinary attached blocks use one low row and the smallest \(j-1\) high diagonals for the \(j\)-minor minimum, with a spare high column available to attain it. The determinant supplies the final exponent.

For the six-dimensional pair, exact rational elimination permits all three prescribed pivots over \(\mathbb Z_p\). After the spill-column corrections, pivoting on \(ABp^{r+s-2}\) leaves the two \(H\) pivots \(-BD_i/A,-AD_j/B\) in opposite \(H\) columns. Their row and column ratios have \(p\)-unit denominators, because the bottom entries in their columns have exponent \(f+1\ge\max(pr+s,r+ps)\). Each therefore splits off even when a smaller exponent remains elsewhere. The bottom residual on columns \(L,S_i,S_j\) is
\[
\begin{pmatrix}
0&p^{e_-}&0\\0&0&p^{e_+}\\
p^{f+2}/(AB)&p^{f+1}/B&p^{f+1}/A
\end{pmatrix}.
\]
Its least entry exponent is \(e_-\). The minor minimum \(e_-+\min(e_+,f+1)\) comes from single-product minors, so a valuation tie causes no cancellation. The determinant exponent is \(e_-+e_++f+2\). These facts give the stated pair law, including \(r=s\) and the switch in sorted order at \(s=2r\). At \((p,r,s)=(3,1,3)\), the sorted factors are \(2,6,8,10,13,17\), with spill exponent 8 before \(H\)-pivot exponent 10.

All 48 exact rational pair reductions matched, including reversed radii. Both source scripts ran and an independent digit-level elimination at different nonzero centers reproduced all sixteen literal matrix histograms. This verifies the generic degree-\(2p\) lattice for \(p\ge3\) and positive radii. Higher degrees, \(p=2\) at this degree boundary, and new native chart coverage are outside its scope.

## Local verification

Run python3 -I -S -B check.py. It validates the pinned blobs, archived harness receipt, and manifest. It rebuilds the predecessor C++ verifier in a temporary directory and reruns every passing receipt. GMP and a C++ compiler are needed for that build, and SymPy is needed for the #1390 source verifier.
