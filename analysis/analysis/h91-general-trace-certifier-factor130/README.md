# Certify H91 frozen factor-130 spacing with generalized Pell trace intervals

**The generalized certifier verified every band through \(4n<\ell\le129n\) for \(n\ge256\).** Together with the earlier bounds, this gives
\[
\boxed{t'>130t+129E/S}
\]
whenever two values on the frozen H91 orbit have the same squarefree kernel. The restriction \(n\ge256\) covers that entire orbit. **129 was the largest upper slope tested.** The corrected certifier had no unresolved cell through that cap. The new bands for \(n<256\) and the slopes beyond the cap remain unclassified.

### What changed

- **Automatic Taylor degrees.** Given a rational upper slope \(R\), the certifier uses \(p=\lceil2R\rceil+1\) and \(m=\lceil R\rceil+1\). In the established expansion \(G/\sigma=h^{-2}f(u)+h^{-1}g(u)+\mathcal E\), with \(u=q^{-n}\), \(h=q^{-\ell}\), and \(\sigma=550^2\), these degrees put both omitted tails at exponent at least \(2n\). The combined error is bounded by \((5\cdot10^{3(p+1)}+5\cdot10^{3(m+1)}+6\cdot10^{12})q^{-2n}\).
- **Exact small-gap subdivisions.** The original dominance check first failed in the band \(6<\ell/n\le7\), on \((25/4,19/3)\). There the exponent difference \(19n-3\ell\) can equal one, and the second term can outweigh the first. The new test covers every small difference by solving its affine slice exactly. Outside those slices, the uniform dominance estimate applies.
- **Precision from the quadratic norm.** Fixed sums reduce to \(a+bz\), where \(z=q^{-1}\) and \(z^2-Tz+1=0\), \(T=2X_2\). Integer square roots enclose \(z\) on an arbitrarily fine binary grid. For \(b\ne0\), the norm of \(a+bz-k\) is a nonzero integer. For an adjacent integer \(k\), the conjugate has magnitude at most \(2|a|+(T+1)|b|+2\). This supplies an explicit precision target even after severe cancellation. The earlier precision rule stopped on \(\ell=32n+10\) in the band ending at 33. The new rule places that slice in \((-1,0)\).
- **Exact integer limits.** If \(b=0\) on an unbounded slice, the limiting sum is exactly the integer \(a\). The certifier subtracts it, aggregates the remaining terms by their growth rate along the slice, and reduces each group in the quadratic ring. It discards exactly zero groups and checks the sign of the first surviving group against the remaining tail. The synthetic controls \(24-Tz+z^2\pm q^{-n}=23\pm q^{-n}\) passed from both sides. No genuine slice through 129 required this branch.

The first unresolved slice at fixed \(N=64\) was \(\ell=62n+19\) in the cell \((249/4,187/3)\). It is bounded in \(n\), and the band passed with \(N=128\). At fixed \(N=128\), the analogous first failure was \(\ell=123n+37\) in \((493/4,370/3)\). That band passed with \(N=256\). These were failures of the interval estimates at the smaller thresholds. The code reports a separate failure if the controlled Taylor tail precedes the first surviving term after subtracting an exact integer.


### Replay

Run `python3 -I -B replay.py protected.py`. Exact generator with automatic Taylor degrees, quadratic irrational precision, signed small-gap subdivisions, and exact-integer limit handling. Tested slopes through 129 for n>=256; together with predecessors this covers the actual frozen orbit. Exact protected 9/47/e73 replay retained. Independent general certificate audit pending; no tenth positive.
