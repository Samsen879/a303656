# Exclude all rank-7 first-power witnesses in a 428-bit exact strip

A continued-fraction bracket and residue enumeration covers literal X=c±Nt for t≤c floor√N using 2,855,855 residual steps, no first norm witness or factor. Larger t and higher odd exponent open. Root exact controls replayed.

**The literal \(C\) and genus-16 \(T\) remain UNKNOWN.** I completed an exact search for first-power norm witnesses \(X^2-NY^2=C\) in the range \(X=c\pm Nt\), \(1\le t\le c\lfloor\sqrt N\rfloor\), with \(c=2370\). A continued-fraction bracket reduced this **428-bit range** to 2,855,855 residue steps and 1,404,520 exact norm tests. The run took about eight seconds and found no witness. A batched gcd of both signed norm residuals with \(C\) was **1**, so the same computation gave no factor.

### Why the search is complete in this range

Since \(N\) is the certified prime and \(C=N+c^2\), every first-power witness can be signed so that \(X\equiv c\bmod N\). Writing \(X=c\pm Nt\) gives
\[
Y^2-Nt^2=\pm2ct-1 .
\]
The case \(t=0\) is impossible. Reduction modulo \(8\) gives \(4\mid Y\) and \(t\) odd.

Let \(s=\lfloor\sqrt N\rfloor\) and \(s_0=\lfloor\sqrt{\max(0,N-2c-1)}\rfloor\). For \(Y\ge0\), the equation gives \(Y/t\ge s_0\), hence
\[
|Y-t\sqrt N|\le \frac{2c+1}{s+s_0}.
\]
Choose rational endpoints \(p/q,P/Q\) bracketing \(\sqrt N\) with \(|Pq-pQ|=1\) and \(Q>T\), where \(T=c s\). The code constructs them as a convergent and a truncated next step, then checks the bracket by squaring. Every witness in range has integer residual \(r=QY-Pt\) satisfying
\[
|r|\le \left\lfloor\frac{Q(2c+1)}{s+s_0}+\frac{T}{q}\right\rfloor.
\]
Because \(4\mid Y\), a residual determines \(t\) modulo \(4Q/\gcd(P,4Q)>T\). Thus each residual gives at most one candidate in the whole interval.

The factor probe batches the two residuals \(Y^2-Nt^2+1\pm2ct\). It detects a proper factor on a control even before that control’s first norm witness. The literal gcd of \(1\) excludes such residual hits throughout the enumerated strip. Larger \(t\) and higher odd exponents remain open.

### Standalone replay

Run `python3 -I -B check.py` in this directory.
