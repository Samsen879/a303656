# Gap-24: paired principal modes and the unavoidable positive endpoint guard

Frozen main: `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is scoped to the original fixed-13 nonisotropic geometric slice of [#3632](https://github.com/Samsen879/a303656/blob/f4085148ad13ee0dd095d3e0c645888f2d87c895/analysis/gap24-fixed13-beyond-critical-shells/README.md). It uses its literal completed row estimate and original weights.

The signed principal modes admit a larger Fourier cutoff than the \(25/66\) calculation allowed. The positive endpoint remainder still limits that method. In both original phases, actual determinant-\(24\) rows force a degree-\(K\) endpoint majorant to retain Fourier mass at frequencies of order \(K\). This persists under the original four-disk smoothing.

### Signed principal modes

Write \(Y=\sqrt X\), \(W=H/Y\), and \(B\asymp X^\beta\). Let \(P_K\) be the paired principal Fourier term in the geometric support count. For each branch, differentiate the **actual** endpoint function \(F_\pm(c;m)\) in \(m\). Its derivative and its total variation in \(c\) are \(O(Y^{-1})\). Partial summation in the completed row sum, followed by integration between the two endpoints, gives a factor \(O(hW/B)\) at frequency \(h\). This holds on each smoothing ray with the two endpoints taken from the same smoothing point.

Using the previous composite-modulus completion and averaging the fourth root of its squarefull part gives
\[
 |P_K|\ll_\xi X^\xi\frac{KW}{B}
 \left(\frac{B^2}{\sqrt S}+B^{7/4}
       +B^{5/4}Y^{1/4}(KS)^{1/4}\right).
\]
Here the factor \(KW/B\) applies only to the signed difference. For
\[
 K\asymp X^{2\beta-2/3+\eta},\qquad
 S\asymp B(KY)^{-1/3},
\]
the bound becomes \(X^{17\beta/6-19/36+7\eta/6+\xi}\). Thus for
\[
 \frac{25}{66}<\beta<\frac{43}{102},
 \qquad 0<\eta<\frac{43-102\beta}{78},
\]
the principal term and the positive zero-mode cost \(B^2/K\) each save at least \(X^{-\eta+\xi}\) against \(H\), uniformly at every real start. For example, at \(B=X^{2/5}\), the principal exponent is \(109/180+7\eta/6\). The existing absolute estimate for the **nonzero** remainder modes has exponent \(127/180+\eta/6\), a deficit of \(7/180+\eta/6\) against \(H\).

### Why the positive remainder cannot inherit the gain

Consider a degree-\(K\) nonnegative trigonometric remainder \(R\) that majorizes the residual of the exact interval after subtracting its length and paired principal polynomial. Assume its mean is at most \(A/K\), with \(A\) fixed. The comparison is pointwise in the translated endpoint phase, so \(R\) may depend on the row, the exact interval length, the start, and the smoothing point.

At an included endpoint the count is \(1\), while the length plus paired principal polynomial is \(O(KW/B)=o(1)\). Hence \(R(0)\ge 1-o(1)\) in coordinates centred at that endpoint. At an excluded endpoint the same constraint follows by continuity from the interior. Nonnegativity gives \(|\widehat R(h)|\le A/K\). Consequently,
\[
 \sum_{|h|\ge K/(16A)}|\widehat R(h)|\gg_A1,
 \qquad
 \sum_h |h|^{1/4}|\widehat R(h)|\gg_A K^{1/4}.
\]
Indeed, the low frequencies can supply at most \(1/8+O(A/K)\) of the required value at zero. Also \(\|R'\|_\infty\ll AK\), so \(R\gg1\) throughout an interval of radius \(c_A/K\) about zero. These facts rule out giving this class of remainder the paired saving by an absolute Fourier coefficient estimate.

The constraint occurs on a positive-density set of native rows. Set \(M=216\cdot13^2\), use primitive rows \(c,q\equiv1\bmod M\), and take \(B/2\le c\le B\), \(B\le q\le2B\). For phases \(73,181\) respectively, use seeds \((A,b)=(223,199),(61,37)\) at \(c=q=1\). The determinant congruence \(bc\equiv-24\bmod q\) and the seed residue for \(b\bmod M\) give one exact progression of period \(Mq\). Along it, \(m\equiv\alpha\bmod216\), \(v_{13}(4m)=1\), and \(13\nmid 4m+96\). The full fixed-\(13\) kernel is \(11/156\) on both families. Möbius inversion gives \(\gg_M B^2\) such primitive rows.

At each endpoint the normalized phase has derivative \(\asymp_M (BY)^{-1}\) with respect to \(Z\). The derivative remains comparable on every smoothing ray. For a point at radial distance \(a\le\delta\) and angle \(\vartheta\), the ray intersection satisfies
\[
 \cosh a\cosh r-\sinh a\sinh r\cos\vartheta=1+m/12.
\]
Differentiating gives \(d[12(\cosh r-1)]/dm\asymp1\). The phase therefore traverses \(\asymp Y/B\) periods over the admissible starts. Its \(c_A/K\) neighborhood of zero occupies \(\gg X/K\) of those starts for each row. Integrating the positive guard proves that its supremum over the original real starts is \(\gg B^2/K\), separately in each phase, also after the original smoothing average. At a literal atom the smoothing moves the endpoint phase by \(O(W/B)=o(1/K)\), so it stays inside the same guard.

This is a lower bound for the **positive remainder comparison**. A further extension of the geometric estimate needs cancellation in the actual nonzero-mode sum of that remainder or a different comparison. The argument gives no lower bound for the signed Brun sum and no spectral conclusion.

## Exact replay

Run `python3 -I -B replay.py | cmp - replay.out` with shell pipe failure enabled. Finite checks verify endpoint identities, not the asymptotic obstruction.

