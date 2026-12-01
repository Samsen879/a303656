# Absorb the small conditional means and lower the effective onset to 135

**The sufficient onset drops to \(2^{2^{135}}\)** without a pointwise lower bound for \(S_Y\). For every real \(X\ge2^{2^{135}}\), the actual exception proportion in \(X<n\le2X\) is strictly below **224.202294756853 ppm**. The existing inverse-moment majorant absorbs the small-\(S_Y\) cases and permits a soft threshold \(23/4\) times the previous analytic limit, with the same joint head score. A separate gate using the original #2057 head and coefficient‑24 tail passes at \(2^{2^{138}}\). [#2057](https://github.com/Samsen879/a303656/pull/2057)

### The support question

The frozen \(\ell\) bounds the seven-row survival \(R\). The continuation factor \(K_7\) enters the certificate for the **inverse moment** of \(S_Y/m\). These facts alone do not give a pointwise lower bound on \(S_Y/m\). For example, a mean-one positive random variable can put mass \(\epsilon/100\) at \(\epsilon\), and the rest at \((1-\epsilon^2/100)/(1-\epsilon/100)\). It has inverse moment below \(1.01<K_7\), respects the support ceiling \(7/4\), and can be paired with \(R=1\). This is a counterexample to the support inference from the certified inputs. It does not assert that those small values occur in the actual arithmetic profile. [Seven-row certificate](https://github.com/Samsen879/a303656/pull/2057/files)

### Absorbing small \(S_Y\) with the existing majorant

Condition on \(S_Y=s>0\). The established continuation has mean \(s\) and variance at most \(\alpha s^2+\beta s\). Put \(A=1+\alpha\) and \(b=As+\beta\). A quadratic with root at \(\max(b,z)\) bounds \((1-S_A/z)_+^2\) from above. Expanding and taking expectations gives
\[
\mathbb E[(1-S_A/z)_+^2\mid s]\le
f(s)+\frac{s}{b}(1-b/z)_+^2,\qquad
f(s)=1-\frac{s}{b}=E+\frac{\beta}{A(As+\beta)}.
\tag{1}
\]
This also holds when \(b<z\), the case left open by the previous direct quadratic argument.

For one frozen seed, use \(x=s/m,\ r=\beta/(Am),\ u=7/4\), and \(\theta=(u-1)/(ua-1)\) with its certified inverse budget \(a\). The old two-point majorant for \(1/(x+r)\) has the exact nonnegative gap
\[
\frac{r(u-x)(x-\theta)^2}
 {(u+r)(r+\theta)^2x(x+r)}.
\]
In the majorant for \(f(s)\), this gap is multiplied by \(r/A\). Write \(h=z/(Am)\). Where the extra term in (1) is positive, it is absorbed by this gap precisely when
\[
x^2\left(1-\frac{x+r}{h}\right)^2
\le r^2\frac{u-x}{u+r}
                 \left(\frac{\theta-x}{\theta+r}\right)^2.
\tag{2}
\]

Set \(\Lambda=23/4\). For \(z\le\Lambda\beta\), positivity of the extra term forces \(x<(\Lambda-1)r\). On this interval the left side of (2), divided by \(r^2\), is at most \(\big((\Lambda-1)^2/(4\Lambda)\big)^2\). For the right side, use
\[
r\le r_*=\frac{\beta}{A m_{\min}},\qquad
\theta\ge\theta_*=\frac{u-1}{u a_{\max}-1},\qquad
x\le d_*=(\Lambda-1)r_*.
\]
The exact rational comparison is
\[
\left(\frac{(\Lambda-1)^2}{4\Lambda}\right)^2
<
\frac{u-d_*}{u+r_*}
\left(\frac{\theta_*-d_*}{\theta_*+r_*}\right)^2 .
\]
For orientation, the two sides are approximately \(0.962318\) and \(0.995692\). This holds uniformly over the frozen seeds. The majorant itself is unchanged, so its expectation is still bounded by the same \(Q_0(m,a)\). The joint refund is used once, through the already certified \(a\). [Staged low-head proof](https://github.com/Samsen879/a303656/pull/2057/files) · [Independent joint-head replay](https://github.com/Samsen879/a303656/pull/2060/files)

### Physical finite-window gate

The established pointwise comparison \(H\ge (8\kappa_\phi/(225C_{\rm sp}))S_A\), with \(\kappa_\phi\ge1\), now gives
\[
\mathbb E(1-H/t)_+^2\le B_{\rm head}
\quad\text{for}\quad
(225/8)t C_{\rm sp}\le(23/4)\beta .
\]
Take \(t=80/2^{24}\) and \(C_{\rm sp}\le23/2\). For the first gate, \(Z=21\cdot2^{129}>3^{80}\), so the previously checked small-order packing extension covers this modulus. The finite verifier still charges the complete mixed tail, finite exponent-box and diagonal errors, squared period error, signed mixed term, and both physical endpoints. The real-window normalization is unchanged. [Staged finite-window proof](https://github.com/Samsen879/a303656/pull/2057/files)

| Onset parameter | Head and tail inputs | Finite payment in \(10^{-18}\) ticks | Strict cap in ppm |
|---:|---|---:|---:|
| 135 | Joint 43/127, coefficient 16 | 801,478,393 | **224.202294756853** |
| 138 | Original #2057, coefficient 24 | 398,573,362 | **224.202225657437** |

The first gate leaves **74,680,948 ticks** below #2057’s original whole-window cap after the two normalization ticks. Both are sufficient onsets, uniform for real \(X\) above the stated threshold.


### Reproduce

`python3 -I -B verify.py` independently evaluates all rational gates, including the pointwise uniform gap, both exact finite-window payments, and the small-order complete tail. The proof uses the same per-seed inverse-moment budget and the prior finite transfer; #2073 is the first direct quadratic step. This is an earlier-onset sufficient cap, not a lower rate than #2073 over the same overlapping range or a pointwise result.
