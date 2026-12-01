The deep-power block contributes **less than \(4.341\times10^{-17}\)** near the proposed \(s=75\) onset. Even when it is combined with the previous outer-prime block and **all mixed products between the two**, the refund is below **\(4.56\times10^{-16}\)**. The tested allocation needs \(4.7039041\times10^{-16}\). These bounds allow every cofactor dividing \(\operatorname{lcm}(1,\ldots,10^6)\) and every omitted prime-power depth in the tested projection range. There is also an exact zero-infimum result for the \(2,3,5\) deep-power subfamily.

### Which conductors the bound covers

Keep \(Z=21\cdot2^{69}\), \(q=\operatorname{lcm}(1,\ldots,Z)\), and \(M=\operatorname{lcm}(1,\ldots,10^6)\). Group the previous projection layers by the least common multiple of their Fourier conductor with \(M\). In the block studied here, each prime coordinate that raises this least common multiple above \(M\) is one of the following:

- An outer prime \(p>Z\), at any depth.
- A retained prime \(p\le Z\), at a depth \(j>v_p(q)\).

Every other prime coordinate can have any depth allowed by \(M\). The estimates hold for any subfamily of these modes in the previous relative-conductor cutoff \(T_0=2^{2^{68}}\). In particular, they apply at \(X=2^{2^{75}}\), and uniformly up to \(\log X\le (25/18)2^{75}\).

Regrouping under the actual weight \(b=1-t^2/T^2\) is valid because \(b\) is measurable modulo the native low-history modulus \(r\mid M\). To obtain an **upper** bound I use \(b\le1\) after regrouping. This matters at retained primes, where \(b\) can depend on a low digit of the very prime being lifted.

### Paying all omitted depths

For an odd prime the primitive kernel at depth \(j\) is
\[
A_{p,j}(h)=p^{-j}{\bf1}_{p^j\mid h}
-p^{-j-1}{\bf1}_{p^{j-1}\mid h}.
\]
For the deep dyadic depths it is \(4A_{2,j}(h)\). If \(a=v_p(q)\), then
\[
\sum_{j>a}|A_{p,j}(h)|\le p^{-a-1}{\bf1}_{p^a\mid h}.
\]
This follows by summing the positive geometric part through \(v_p(h)\) and including the single negative layer immediately afterward. In the pair expansion the remaining kernel is the autocorrelation of the \(M\)-kernel with the active prime coordinates removed. Its absolute value is at most \(\|\nu_M\|_2^2<38\).

Let \(W=\sqrt Z\). For \(p\le W\), the last display costs at most \(Z^{-1}{\bf1}_{p\mid h}\), apart from the explicit dyadic factor. For \(W<p\le Z\) it costs at most \(p^{-2}{\bf1}_{p\mid h}\). The two-base collision and order-packing estimates give a direct bound for the complete-orbit collision \(\rho(p)\):
\[
\sum_{p>y}\frac{\rho(p)}{p-1}
 < \frac{31y^{-3/4}}{\log y}+\frac2y,\qquad y\ge40000.
\]
Indeed, integrating the two \(k_a(p)^{-3/2}\) terms against the reciprocal order-packing bound gives the coefficient \(31\). This step uses the collision itself, so it avoids the logarithmic loss from passing through the unrestricted cofactor function. Partial summation then gives \(\sum_{7\le p\le W}\rho(p)<4800+(62/5)W^{1/4}+2\log W\). N1 collision and order-packing inputs

For the finite rectangle, use \(\rho_{\mu,p}\le(101/100)\rho(p)+101\cdot50/(9\log X)\) at \(p\ge7\) and pay \(2,3,5\) directly. The resulting mean deep-power coefficient is below \(1.039\times10^{-18}\) before the cofactor norm. For nonzero label differences, the pointwise sum of the outer and deep coefficients is less than \(1/11\). Expanding the product over primes therefore costs at most \(11/10\) times the sum of their coefficients, including all mixed products. Equal numerical labels contribute separately: their probability is at most \(3/(L_3L_5)\), and the full product costs at most \(3\log T_0\). These estimates retain the original finite labels and require no physical endpoint charge for the upper-bound argument.

The key rational comparisons are reproducible with:

Run `python3 -I -B verify.py` for the exact certificate and finite controls.

### A subfamily with no uniform positive refund

For the fixed projection range whose **only** active primes are \(2,3,5\), every complete-orbit Fourier coefficient vanishes. At a deep dyadic layer both bases lift. At a deep \(3\)-power the base \(5\) lifts, and at a deep \(5\)-power the base \(3\) lifts. In each case the active local order has a strictly larger \(p\)-part than the order read by the other coordinates. At primes in \(M\) other than \(p\), the \(p\)-part of the order divides \(p^{\lfloor\log_p10^6\rfloor}\); the other active coordinates in \(\{2,3,5\}\) have bounded \(p\)-parts as well. A full orbit thus runs through all lifts at the top digit, annihilating the primitive character. One vanishing base suffices for the pair profile.

The literal prefixes tend to their complete profiles on each fixed projection modulus. Since the cutoff selects a fixed finite family and \(0\le b\le1\), its weighted refund tends to zero as \(X\to\infty\). Its infimum over the required real half-line is therefore **zero**. Finite-prefix energy can still be positive. For example, at \(X=10^7\), with cofactor \(216\), the two lifts of target \(0\bmod216\) to modulus \(432\) have literal profiles \(263/210\) and \(89/70\), giving conditional top-layer energy \(1/11025\).

No useful uniform positive lower bound follows for the full deep block. To reach the tested \(s=75\) target by this refund, the calculation must include conductors outside the bounded family, such as modes with larger retained cofactors. The onset remains uncertified.
