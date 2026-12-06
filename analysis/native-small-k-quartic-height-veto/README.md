# A finite quartic height veto for any supplied native small-k slope

Depends on #935's paired fibres. Convexity reduces the quotient height check to three positions per real CRT progression, no cubic root solve. This is not a computation of either native rounded slope nor a substitute for full pole cancellation and rotation.

**For a supplied native rounded slope, the small-\(k\) height veto reduces to at most three evaluations per literal CRT class.** The search center comes from a quadratic equation in \(k\). The minimum of the actual quartic norm lies within \(1/4\) of that center throughout the native small-\(k\) interval. This gives a finite veto before the full pole lift. I did not recover either native rounded slope or decide whether either branch survives.

### The quadratic search center

Fix \(r=46\) or \(104\), set \(S=T/g\), and let \(I=[-B_k,B_k]\), where \(B_k=g/(1000S^2)\). For a supplied slope, first require the previously proved necessary bracket
\[
\left|s-\frac{pT}{p^2+\delta}\right|<1 .
\]
For real \(k\in I\), use the **actual** quotient to define
\[
V(k)=\frac{\delta+Tk+A k(k-1)-p^2}{2p},\qquad
W(k)=Ak+\frac{T-A}{2}-s(p+V(k)),\qquad
N(k)=W(k)^2+V(k)^2 ,
\]
where \(A=1+s^2\) and \(p=rg\). The real height condition is \(N(k)\le R^2=H/G\).

The bracket and native scales give
\[
S/155<s<S/149,\qquad |V(k)|<32g,\qquad |W(k)|<78g.
\]
For the coordinate bounds, use \(|V_0|<31g\) and \(75g<p+V_0<77g\), where \(V_0=(\delta-p^2)/(2p)\). The \(k\)-dependent terms satisfy \(|V-V_0|<g\) and \(|(k-\tfrac12)A-s(V-V_0)|<g\) throughout \(I\).

Writing \(D_k=T+(2k-1)A\), the derivatives are
\[
V'=\frac{D_k}{2p},\qquad W'=A-\frac{sD_k}{2p},
\qquad
\frac{N''}{2}=(W')^2+(V')^2+\frac{A}{p}(V-sW).
\]
On \(I\), \(|D_k/T-1|<1/1000\), \(0<V'<S\), and \(|W'|>S^2/100000\). In particular, \(W'<0\) for \(46\) and \(W'>0\) for \(104\). The last term in \(N''/2\) has absolute value less than \(3S^3\), whereas \((W')^2>100S^3\). Thus the exact quartic is strictly convex.

Let \(h\) be the zero of \(W\) in \(I\), or the endpoint minimizing \(|W|\) when there is no zero. Outside distance \(1/4\) of \(h\), the sign of \(N'\) is the sign of \(k-h\). Indeed, \(WW'\) points away from \(h\) and has magnitude at least \((S^2/100000)^2|k-h|\), whereas \(|VV'|<32gS\). The ratio of those bounds is
\[
\frac{32\cdot10^{10}g}{S^3}<\frac14
\]
by \(S>5^{30+9\nu/25}\). This proves the localization, including when \(h\) is clamped to an endpoint.

### Exact marked veto

For the supplied \(s\), join the six **paired** \(k\)-fibres from #935, the extra divisor guard, and \(k\equiv1875\bmod3125\). The latter holds at every positive pole depth in this small-\(k\) branch. In each resulting progression inside \(I\), test:

- the largest point below \(h-1/4\), if present;
- the at most one point in \([h-1/4,h+1/4]\);
- the smallest point above \(h+1/4\), if present.

Monotonicity proves that the minimum on the progression occurs among these points. Comparisons to \(h\pm1/4\) can use the sign of the monotone quadratic \(W\), with exact endpoint comparisons. There is no need to solve a cubic for the quartic's stationary point.

The literal fibre maxima give at most **4,608 classes for \(46\)** and **29,952 for \(104\)**, hence at most **13,824** and **89,856** height evaluations. If all tested points exceed \(R^2\), the supplied slope is vetoed. A point passing this test satisfies the real height inequality and the six finite reads at the same pair. The full pole cancellation and integer rotation still need verification.

### Inline replay

The checker regenerates the native fibre caps using modular powers. It also tests the progression-minimum argument on a bounded actual \(3,5\) control with the slope in its exact center bracket. The control has a monotone endpoint minimum and an independently checked marked, rotated ordinary-height pair. Its marks are the control's own.

