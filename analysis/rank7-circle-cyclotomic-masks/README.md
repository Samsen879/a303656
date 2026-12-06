**The 32 rational masks follow from the cyclotomic field structure.** Using that classification, I ruled out every circle-chart radius \(s=a/b\) in lowest terms with
\[
b\in\{1,3,5,\ldots,31\},\qquad |s|\ge 2^{56}b^3.
\]
For integer radii this improves the large-radius cutoff from \(2^{446}\) to \(2^{56}\). The earlier interval \([2^{38},2^{39}]\) remains a separate exclusion. No radii were scanned. The frozen \(C\) remains **UNKNOWN**.

### Why there are exactly 32 rational masks

Keep \(r=3^{20}\), \(T=5^5\), \(\zeta=\zeta_{27}\), and \(\gamma_j=-r\zeta^j\). The trace mask \(J\) is invariant under \(j\mapsto-j\) and omits \(j=0\), since the square \(w=x^2\) takes the small branch at the real embedding.

Write \(\omega=\zeta^9\). The nine powers \(1,\zeta,\ldots,\zeta^8\) are a basis over \(\mathbb Q(\omega)\). Therefore rationality of \(\sum_{j\in J}\zeta^j\) requires choosing either all or none of each triple \(\{a,a+9,a+18\}\) for \(1\le a\le8\). Conjugation pairs the eight choices into four. There is one additional independent choice of whether to include \(\{9,18\}\). This gives \(2^5=32\) masks. Their traces \(\sum_J\gamma_j\) are zero or \(r\), according to that last choice.

For zero-trace masks the second moment vanishes. Applying the same basis argument in \(\mathbb Q(\zeta^3)\) shows that the third moment vanishes only for the empty mask and \(J=\{j:3\nmid j\}\), of size 18. These conclusions use no numerical root separation.

### From masks to the height bound

The degree-27 field condition for a global chart gives \(w=x^2\) with
\[
w^2+(u-\beta)w+\beta T^2=0,\qquad u=s^2-T^2.
\]
Both \(b^2w\) and \(bx\) are algebraic integers by monicity. Put \(\Lambda=T^2r\) and \(U=2^{111}\). Under the claimed radius bound \(u>Ub^6\). The two branches have moduli at most \(1.01\Lambda/u\) and \(1.01u\), respectively. The small branch has \(|x|<2r/\sqrt u\). On the large branch \(\Re w<-u/2\) and \(|\Im w|<2r\), so \(|\Re x|<2r/\sqrt u\) there too. Thus \(|\operatorname{Tr}(bx)|<1\), and \(\operatorname{Tr}(b^2w)\) is even.

The exact root estimate
\[
\beta_j=\gamma_j+\gamma_j^{-6}/27+O(r^{-13}),\qquad
|O(r^{-13})|<r^{-13}
\]
puts \(\operatorname{Tr}(b^2w)+|J|b^2u\) within \(2^{-17}\) of \(b^2\sum_J\gamma_j\). The replay certifies that every nonrational mask is farther than \(2^{-17}\) from an integer for the stated denominators. The trace-\(r\) masks are excluded by parity, since \(b\) is odd.

For a zero-trace mask with nonzero third moment, the **root perturbation** now supplies the obstruction. The first correction to \(\sum_J\beta_j\) is \(\sum_J\gamma_j^{-6}/27\). Its magnitude is at least \(1/(27^3r^6)\). Indeed, the root-of-unity sum is a nonzero conjugate of the third-moment sum in the real cubic field of ninth roots of unity. Its two other conjugates have modulus at most 27, so its nonzero integer norm gives the bound. The signed small-branch trace on the unperturbed roots starts at degree three. The replay bounds that trace, its perturbation, and the raw root remainder together by less than a quarter of the first correction. Thus the trace differs from its proposed integer by a nonzero amount of modulus less than one.

For the size-18 mask, the *other* quadratic root is small at 18 embeddings. Its scaled norm has absolute value at most
\[
1.01^{27} b^{54}\Lambda^{18}/u^9<1,
\]
using \(U>2\Lambda^2\). This contradicts integrality and nonvanishing. The empty mask is excluded by the same norm argument with every branch small.

### Exact replay

See `verify.py`.

The replay passed. The argument separates a symbolic mask classification from the finite denominator separation check, so another odd denominator can be admitted by certifying its trace separation. The result excludes chart identities and produces no odd inert valuation or two-square coordinates for \(C\).

Root replay:
```
32 masks; odd denominators through 31; cutoff 2^56*b^3
```
