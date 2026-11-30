# Exact all-depth parity densities for three inert Pell-250 factors

**The exact all-depth two-prime survivor density inside \(k\equiv21\bmod89\) is**
\[
\boxed{\frac{9595}{14362464}\approx0.0668061\%.}
\]
This is the natural density of indices where the valuations at **both 1423 and 491 are even**. It is an upper bound for the relative upper density of actual \(+20\) norms in that progression. The replay also checks all 47 original negative gates, including \(2t+73\equiv17108403\bmod4259^2\). [Original frozen progression](https://github.com/Samsen879/a303656/pull/213)

### All-depth lift

Write \((Y,Z)\) for the coordinates of \(\beta^{2(R+Mk)}\), where \(\beta=39480499+2496966\sqrt{250}\). Then
\[
t+20=20F_+F_-,\qquad F_\pm=5Z^2+1\pm Z.
\]
The factors are coprime, so the parity of either inert-prime valuation gives a direct norm test.

Let \(G=\beta^{2M}\), \(h=\operatorname{ord}_p(G)\), and \(U=G^h\). In each row below, \(U\equiv1+p\gamma\sqrt{250}\bmod p^2\) with \(\gamma\ne0\bmod p\). The binomial theorem gives
\[
U^{p^i}\equiv1+p^{i+1}\gamma\sqrt{250}\pmod{p^{i+2}}
\quad(i\ge0).
\]
Thus \(G\) has exact order \(hp^{\ell-1}\bmod p^\ell\). On a root branch \(k=r+hj\), changing \(j\) by \(p^i d\) changes \(F_\sigma\) by
\[
p^{i+1}(10Z+\sigma)\gamma Yd\pmod{p^{i+2}},
\]
with the coefficient evaluated modulo \(p\). Every displayed slope is a unit. Each digit is therefore determined uniquely, giving one root \(\alpha\in\mathbb Z_p\) per branch and the exact identity
\[
v_p(F_\sigma(r+hj))=1+v_p(j-\alpha).
\]
The other factor is a unit on the branch. The first two digits below are in increasing powers of \(p\).

| \(p\) | \(h\) | Root \(r,\sigma\) | Slope | First two digits of \(\alpha\) |
|---:|---:|---:|---:|---:|
| 1423 | 89 | \(21,+\) | 480 | \(26,1112\) |
| 1423 | 89 | \(59,-\) | 943 | \(358,1292\) |
| 491 | 41 | \(1,-\) | 24 | \(236,258\) |
| 491 | 41 | \(33,+\) | 467 | \(200,304\) |
| 2671 | 89 | \(22,+\) | 1781 | \(1767,2357\) |
| 2671 | 89 | \(58,-\) | 890 | \(2137,509\) |

### Density and the overlap control

On a root branch, even valuation means \(v_p(j-\alpha)\) is odd. Its density is
\[
\sum_{i\ge0}(1-p^{-1})p^{-(2i+1)}=\frac1{p+1}.
\]
For a rigorous natural-density limit, truncate at \(v_p(j-\alpha)<L\). The omitted set is one residue class modulo \(p^L\) in the branch and has relative density \(p^{-L}\). The tails tend to zero, including the infinitely deep root.

Inside \(k\equiv21\bmod89\), the 1423 branch is always active. The 491 branch is active in two of the 41 equiprobable tame classes. After fixing a tame class, the two lift congruences are independent by CRT. Hence the relative density is
\[
\frac1{1424}\left(\frac{39}{41}+\frac{2}{41\cdot492}\right)
=\frac{9595}{14362464}.
\]

The third prime illustrates why conditioning matters. Its two tame classes share period 89 with 1423 and are disjoint from the 1423 classes. It is inactive on \(k\equiv21\bmod89\). More generally, when the common tame period is coprime to the tested primes, average \(\prod_{p\ \mathrm{active}}1/(p+1)\) over its residue classes. Independence applies to the lifts *within* a tame class. Here the three-prime density over all frozen indices is
\[
\left(1-\frac2{41}\frac{491}{492}\right)
\left(1-\frac2{89}\left(\frac{1423}{1424}+\frac{2671}{2672}\right)\right)
=\frac{4040732755}{4447277134}.
\]

Run `python3 verify.py`. It checks branch digits and both exact local densities, including all original frozen negatives. Density means only survival of the named inert-prime parity tests; no actual +20 norm or tenth positive is certified.
