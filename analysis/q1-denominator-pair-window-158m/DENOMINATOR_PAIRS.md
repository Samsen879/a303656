Both strict scalers passed at **\(X\ge 2^{158\,000\,000}\)**. The new bound uses the exact distribution of differences between two primitive-denominator blocks, together with the Gaussian coefficient weights. It preserves the full \(Q,Q_I\), the mod-\(p\) survivor gate, and all literal label multiplicities.

| Scaler | Strict exception ceiling in \((X,2X]\) | Numerator at scale \(10^{-18}\) |
|---|---:|---:|
| Physical moment | **39.0162281443674266%** | `390162281443674266` |
| Safe moment | **39.0237074019459976%** | `390237074019459976` |

The bounds hold for every real \(X\) in the half-line with denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\). This advances the onset by \(49{,}800{,}000\) in \(\log_2 X\). The stronger physical and safe ceilings of **28.7368832835741250%** and **28.7432894434745035%** still apply from \(2^{207\,800\,000}\). 

### Exact denominator-pair estimate

Let \(\mathcal A_N\) average over the \(N=\lfloor2X\rfloor-\lfloor X\rfloor\) consecutive physical integers. For either Gaussian profile, write \(R\) for the sum of primitive Fourier modes with denominators \(d>D\). Each coefficient of denominator \(d\) has absolute value at most \(2/d\).

For \(d,e\mid Q\), put \(l=[d,e]\) and \(g=(d,e)\). The map
\[
(a,b)\longmapsto a(l/d)-b(l/e)\pmod l
\]
from \(\mathbb Z/d\times\mathbb Z/e\) is onto and every fiber has size \(g\). Restricting \(a,b\) to primitive numerators can only decrease each fiber. The zero fiber under that restriction contains only identical frequencies, which give the modular diagonal.

For the nonzero fibers, the exact geometric sum over the physical interval gives
\[
\sum_{k=1}^{l-1}\left|\mathcal A_N e(kn/l)\right|
 \le \frac lN\sum_{j\le l/2}\frac1j.
\]
Multiplying by \(g\) and the coefficient bound \(4/(de)\) leaves at most \(4(1+\log l)/N\) for the entire ordered denominator pair, since \(gl=de\). Consequently
\[
\boxed{\displaystyle
\left|\mathcal A_N|R|^2-\mathbb E_Q|R|^2\right|
\le\frac4N
 \sum_{\substack{d,e\mid Q\\d,e>D}}
 \sum_{j\le[d,e]/2}\frac1j.}
\]
The modulus size enters this error through a harmonic sum. With the certified \(T=2^{15230000}>\tau(Q)\), it yields
\[
\|R\|_{L^2(\mathcal A_N)}^2
 \le \frac{4T}{D}+\frac{4T^2(1+\log Q)}N.
\]
This replaces the earlier \(\sqrt Q\) spacing penalty. It also applies to \(J\), whose coefficient bound uses the same Gaussian kernel with the original finite label multiset. 

### Payment at the earlier point

Take \(D=2^{20000000}\). At the new onset the physical high norm is below \(2^{-2384998}\). The low weighted mixed term uses periods at most \(MD<\sqrt X\), and the low weighted square uses periods at most \(MD^2\), with the original weight period \(M\). The raw transfer exponents are
\[
(-43744154,\,-2384927,\,-87514155,\,-2384956).
\]

The signed polynomial keeps degree 1500, the same Bonferroni cutoff, and auxiliary period logarithm \(118\,044\,000\). Its near-linear transfer against \(Y_X\) uses \(\eta=2^{-60000}\). Its products with the low Gaussian profile use periods at most \(2^{118044000}D\). The exact pair bound pays its high Gaussian contribution after the coefficient and subset factors. The five transfer exponents are \((-11471,-78951475,-19869413,-4677478,-2336477)\); the inherited modular remainder is below \(2^{-1484}\). 

The diagonal comparison is valid at \(c=.99\log X\ge2^{26}\), by the same decreasing rational envelope evaluated at \(2^{26}\). The requirement \(A_5=.621c>Z\) still holds. With the directed lower bound on \(\log 2\), that retained phase-length guard requires integer \(\log_2 X_0\ge157480848\). The new Fourier estimate clears it with room to spare. This is a limit of the retained guard. The AP reserve at the tested point is \(20890\).

Both scalers gave outward raw sum \(r=389229793188828517\) at scale \(10^{-18}\). Each paid
\[
\left\lfloor\sqrt{16r\,10^{18}/4503^2}\right\rfloor+2
=554193058944644
\]
in its signed row. The once-rounded totals were `390012872434453566` safe and `389938079858667856` physical. The complete tail stayed `375913635795596043` at scale \(10^{-24}\). Both shifted endpoints use the same integer \(\sigma\), so the difference of their floors is exactly \(N\). The earlier calculation covers through \(2^{207\,800\,000}\), where the stronger bounds take over.


