**Equal-norm addition and subtraction cannot escape the ten-anchor obstruction for literal \(C\).** I proved this for arbitrarily many such operations, even after adjoining \(\sqrt C\) as a new generator. I also checked two unequal-norm families: six full additive cosets are excluded modulo \(8\), and all 89 distinct signed two-anchor norm magnitudes are nonsquares. **The ordinary two-square status of \(C\) remains UNKNOWN.**

### An additive closure theorem

Let \(w=\sqrt C\), \(\alpha_i=z_i+w\) for the ten literal anchors, and \(M_i=C-z_i^2\). Work in the multiplicative group
\[
G=\mathbb Q^\times\langle w,\alpha_1,\ldots,\alpha_{10}\rangle
\subset\mathbb Q(w)^\times .
\]
This includes the conjugates since \(\alpha_i\bar\alpha_i=-M_i\). The eleven positive rational square classes \(C,M_1,\ldots,M_{10}\) are independent: the ten \(M_i\) have pairwise coprime private nonsquare remainders, every \(M_i\) is coprime to \(C\), and \(C\) is nonsquare. Thus an element of \(G\) with square norm magnitude has even exponents on all eleven generators. Its norm is positive.

**If \(A,B\in G\) and \(|N(A)|=|N(B)|\), then each nonzero \(A+B\) and \(A-B\) belongs to \(G\).** In fact, independence forces all generator exponents in \(A/B\) to be even. Absorbing the even power of \(w\) into a rational scalar gives \(A/B=c\gamma^2\), with \(\gamma\) a product of the original anchors and \(c\in\mathbb Q^\times\). The norm equality gives \(cN(\gamma)=\pm1\), hence
\[
A/B=\pm\gamma/\bar\gamma.
\]
Therefore the two outputs are, up to order and sign,
\[
\frac{B}{\bar\gamma}(\bar\gamma+\gamma),
\qquad
\frac{B}{\bar\gamma}(\bar\gamma-\gamma).
\]
The first parenthesis is rational, and the second is a rational multiple of \(w\). This proves closure, including when the summands are first rationally rescaled to equal absolute norm. Repetition cannot create a negative square norm. Also, two elements of \(G\) cannot have opposite norms of equal magnitude.

On the literal first pair of anchors, \(A=(z_1+w)(z_2-w)\) and \(B=\bar A\) give the two nonzero outputs \(2(z_1z_2-C)\) and \(2(z_2-z_1)w\). The latter has negative norm, but its magnitude has square class \(C\). This is an actual additive relation and explains why adjoining \(w\) is necessary in the closure statement.

### Unequal norms and the scope of the obstruction

In \(O=\mathbb Z[w]\), six of the literal anchors have \(z_i\equiv2\bmod4\). Every element of each full coset
\[
z_i+w+4O
\]
has norm \(3\bmod8\), since \(C\equiv1\bmod8\). None can have negative square norm, even after rational rescaling. Separately, any signed unweighted sum of two anchors or their conjugates has \(w\)-coefficient \(0\) or \(\pm2\). The coefficient-zero case has nonnegative norm. The other cases give 89 distinct magnitudes \(4C-(z_i\pm z_j)^2\), all verified nonsquare.

The field closure statement is independent of the order used to represent its elements. The congruence statement uses the displayed \(4O\) cosets. Replacing \(O\) by \(\mathbb Z[(1+w)/2]\) does not authorize replacing \(4O\) by four times that larger order.

**An exact escape control.** At \(D=13481\), the anchor \(66+\sqrt D\) comes from \(D=66^2+17^2+94^2\). Its whole \(4O\) coset is excluded by the same congruence. But adding the rational integer \(50\) gives \(116+\sqrt D\), of norm \(-25\), and the actual representation \(D=116^2+5^2\). The summands have norms \(-9125\) and \(2500\). This shows both why the equal-norm restriction matters and why the coset obstruction cannot be weakened to \(2O\).

A negative-square identity with denominator coprime to the target would recover **primitive** Gaussian coordinates. Ordinary representations can instead have inert square content. For example, \(833=7^2+28^2\) gives \(N(7+\sqrt{833})=-28^2\), but the denominator shares \(7\) with the target and \(v_7(833)=2\). By contrast, \(161\bmod49=14\) gives \(v_7(161)=1\) and excludes even an ordinary representation. None of these scoped additive exclusions supplies an odd inert valuation for literal \(C\).

### Standalone replay

Run `python3 -I -S -B verify.py`.

The literal receipt was `literal 10 [4, 6] 89`. Unrestricted unequal-norm sums remain open on \(C\); an actual negative-square identity with unit denominator, two-square coordinates, or an odd inert valuation would change its status.