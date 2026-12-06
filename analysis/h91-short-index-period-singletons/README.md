I proved a divisor bound for **full-residual-order singleton hits that have a short index–period relation**. It applies to the known \(p=20278919\) hit without using a second hit. I also obtained an exact lift test and a related Pell recurrence for which the same period arithmetic excludes the entire above-linear tail.

### A one-hit divisor bound

Keep the frozen \(n_j=E+S(b+Bj)\). Put \(C=\gamma^{2n_0}\), \(G=\gamma^{2SB}\), and
\[
F(T)=T^4+356T^3+49286T^2+356T+1.
\]
Then \(F(CG^j)=10000(CG^j)^2W_j\). For an eligible row \(r\), \(G\) has exact order \(D_r\), the product of its two split label powers.

If \(r\mid W_j\) and \(aj\equiv k\pmod{D_r}\), with \(a\ge1\) and signed \(k\), then \(r\) divides the fixed integer
\[
I(a,k)=N_{\mathbb Q(\sqrt{250})/\mathbb Q}
 \left(\prod_{F(\alpha)=0}(\alpha^a-C^aG^k)\right).
\]
Indeed \(CG^j\) reduces to a root of \(F\), and its \(a\)-th power reduces to \(C^aG^k\).

The certificate is nonzero. The root moduli of \(F\) are \(M,M,M^{-1},M^{-1}\), with \(M>1\). The product \(U=M^2\) of the outer conjugate roots has trace
\[
(U+U^{-1})/2=12321+200\sqrt{3795}.
\]
The other trace is \(7041/(12321+200\sqrt{3795})\in(0,1)\), so \(U\) has a conjugate on the unit circle. In an extension of that embedding, \(\gamma\) maps to \(\gamma\) or \(\gamma^{-1}\). Taking absolute values and squaring in a putative equality \(\alpha^a=C^aG^k\) would therefore force the power of \(\gamma\) to be zero, then contradict \(M>1\).

The two embeddings give \(\log|I(a,k)|=O(a+|k|)\). On a window of \(N\) indices, take \(R\ge1+N\max(mg)\), so that each \(r>R\) hits at most four times. Counting its possible prime divisors gives the following bound for the number of indices hit by an above-cutoff row with a certificate \(1\le a\le A,\ |k|\le H\):
\[
O\!\left(\frac{A(H+1)(A+H+1)}{\log R}\right).
\]
In particular, \(A=H=o((N\log R)^{1/3})\) gives \(o(N)\) affected indices, including singletons with \(\gcd(D_r,2n_j)=1\).

The exact limitation comes from the congruence lattice. Two certificate pairs in this rectangle have determinant divisible by \(D_r\). When \(2AH<D_r\), they cannot be independent. When \(AN+H<D_r\), the congruence is an integer equality \(aj=k\), so the rectangle covers no \(j>H\). Thus this argument leaves large periods without short relations unresolved.

### Exact lift and comparison

At an ordinary row write \(G^{D_r}=1+r\eta\bmod r^2\). For a simple hit, let \(\widehat\alpha\) be the Hensel lift of the **actual** reduced root. Write \(aj=k+qD_r\) and assume \(r\nmid a\). With
\[
\delta=\frac{\widehat\alpha^a/(C^aG^k)-1}{r}\pmod r,
\qquad
v_r(W_j)=1\ \Longleftrightarrow\ \delta\ne q\eta .
\]
This follows by expanding \((CG^j)^a=C^aG^k(1+rq\eta)\bmod r^2\). A shift \(j\mapsto j+hD_r\) preserves \((a,k)\) while replacing \(q\) by \(q+ah\). Thus the compressed relation alone does not determine the valuation.

On the frozen anchor, \(j=53566\) is the unique \(p=20278919\) hit in \([0,53567)\), with full residual order \(D=921769\) and valuation one. Its minimum compression cost \(a+|k|\) is \(715\), attained by \((a,k,q)=(413,302,24)\). Here \(\eta=10195007\), \(\delta=6729172\), and \(q\eta=1333140\bmod p\). The shift \(h=5419299\) preserves that certificate and gives **exact valuation two**.

For comparison, consider \(V_j=X_{2SBj}-X_{2SB}\) for \(j\ge2\), on the same Pell period. Equal traces force \(G^j=G^{\pm1}\), so \(r\mid V_j\) exactly when \(j\equiv\pm1\bmod D_r\). Every such divisor satisfies \(r\le1+\max(mg)(j+1)\). At the control prime \(p\), this recurrence is a unit at \(53566\) and has exact valuation one at \(D+1\). The linear cutoff in this comparison comes from its roots being powers of \(G\); the nonvanishing proof above excludes that mechanism for \(F\).


Run `python3 -I -B check.py` for independent literal modular replay. Beyond the compression range the real singleton tail and tenth H91 witness are unresolved.
