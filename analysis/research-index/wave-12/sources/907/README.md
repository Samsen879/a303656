# Prefix-only hull barrier in an actual physical critical cell

Depends on #900, #902, and #904. The obstruction is for a one-box horizontal/vertical hull and the specified jet degrees. It is not a lower bound for all pruning algorithms. In the proof the cubic coefficient is a 5-adic unit by reducing the root to −(δ/625)/(T−1−s²) and expanding around either critical center. Check with `python3 -I -S -B verify.py`.

**A prefix-only hierarchy cannot prune the native \(r=104,\ s>0,\ k>0\) branch early, even with tight real bounding boxes.** In one fixed genuine six-mark cell, every quadratic-jet prefix survives through level \(\lfloor\nu/5\rfloor\). For affine jets, every prefix outside the central child survives through level \(\lfloor13\nu/50\rfloor\). This is a lower bound for the specified box filter. It does not establish integer survival under the full quotient and height tests.

### Scope and surviving-prefix bound

Write \(S=T/g\), \(\kappa=k/625\), and \(b=\lfloor\nu/10\rfloor+1\). Fix either critical disk and the native \(r=104\) physical cell verified below. Its non-\(5\) period in both coordinates is
\[
M=93002850929664<5^{20}.
\]
Consider a filter that splits \(s\bmod5^a\), retains the fixed physical cell, and encloses the **real** ordinary-height quotient curve in one axis-aligned box over the whole signed slope interval. It tests that box against a uniform affine or quadratic residue for \(\kappa\). The real enclosure may be the tight hull and may restrict \(s\) to the actual integer slope progression of the cell. The real step relaxes \(k\) to a continuous variable.

Under these rules, an explicit prefix list has at least
\[
5^{\lfloor\nu/5\rfloor-b}
\quad\text{or}\quad
4\cdot5^{\lfloor13\nu/50\rfloor-b-1}
\]
survivors at the indicated quadratic or affine level, respectively. These bounds hold per critical disk. A method that splits the ordinary **real slope interval**, uses a slope-dependent \(k\)-window, or keeps a curved joint constraint is outside this lower bound.

### Why even the tight real hull is wide

Put \(v=V/g\), \(\Delta=\delta/g^2\), and \(A=1+s^2\). For a fixed positive real slope, choose \(V=gv\) and impose \(W_0=0\) by setting
\[
k(v)=\frac{s(p+V)-(T-A)/2}{A},
\qquad
Y(v)=\frac{p+V+s(T-A)/2}{A}.
\]
The equation
\[
k(v)^2+Y(v)^2=\delta+V^2
\]
is exactly the condition \(F=p(p+2V)\) for these coordinates. Therefore a root has the actual quotient and normalized target norm \(V^2\).

Use the following two bands, both inside the necessary positive-slope interval \((S/280,S/100)\).

| Real slope band | Root bracket for \(v\) | Bound on \(kS/g\) at a root |
|---|---:|---:|
| \([S/142,S/141]\) | \((0,20)\) | \(4000<kS/g<8000\) |
| \([S/170,S/168]\) | \((40,60)\) | \(kS/g>9500\) |

Indeed,
\[
\left|\frac{Y(v)}g-\frac{S}{2s}\right|
\le \frac{|104+v|+S/(2s)}{A}+\frac{s}{2g}<\frac1{100}.
\]
Here \(S>10^{12}\), \(S<g^{3/8}\), and \(4800<\Delta<4900\). Also \(|k(v)|/g<1\) in the brackets. In the first band \(70.49<Y/g<71.01\); in the second \(83.99<Y/g<85.01\). Substituting these bounds at the two endpoints gives opposite signs of \(k^2+Y^2-\delta-V^2\) in each bracket. The intermediate value theorem gives the root. All roots have \(0<V^2<3600g^2<R^2\), and \(ks=p+V-Y\) gives the displayed \(k\)-bounds. In particular they are on the positive-\(k\) complementary branch.

Each slope band has length greater than \(S/25000\). For every prefix considered here that exceeds \(M5^{a+1}\), using \(S>5^{30+9\nu/25}\). Thus **every** slope progression of the physical cell and prefix meets both bands. Its real \(\kappa\)-hull has width greater than
\[
\frac{9500-8000}{625}\frac gS>\frac{2g}{S}.
\]

### Why the lower-degree residues cannot prune it

The exact depth-two cancellation digit is constant on a prefix of these depths. Its analytic root for \(\kappa\) has unit cubic coefficient. Hence no uniform quadratic residue on the prefix can have precision above \(3a\): take four consecutive physical slope indices. Their third finite difference has valuation exactly \(3a\), since the index step contributed by the physical period is a \(5\)-adic unit.

Outside the central child of a critical disk, the quadratic coefficient has valuation exactly \(b\). The same argument with three consecutive indices gives exact second-difference valuation \(2a+b\). Thus the maximum uniform affine precision there is \(2a+b\). The slope bands are long enough to make both finite-difference tests within the physical progression.

After adjoining the physical \(k\)-residue, the combined moduli satisfy
\[
M5^{3a}<g/S\quad(a\le\lfloor\nu/5\rfloor),
\qquad
M5^{2a+b}<g/S\quad(a\le\lfloor13\nu/50\rfloor).
\]
The checked inequalities use \(M<5^{20}\) and \(S<g^{3/8}\). An interval of width greater than \(2g/S\) contains an integer of every residue modulo either combined modulus. Thus each prefix has a nonempty box test, even when the filter uses the maximum valid jet precision. Splitting the vertical interval alone cannot make all its pieces empty.

The obstruction is the loss of real slope–quotient correlation when the two bands share one box. A next filter would need to retain that correlation or separate the bands. The argument gives no native ordinary-height witness and no exclusion over the full chart.

