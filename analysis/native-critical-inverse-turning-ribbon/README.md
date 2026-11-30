# Inverse ribbon through the native critical turning sector

Depends on #904 and #912. The two complementary sectors exhaust the stated ordinary critical disks, not the full native chart or the separate small-k test. The affine root slope is a unit at both critical residues: reduce the implicit root to −(δ/625)/(T−1−s²) modulo 5 and differentiate, using units δ/625, 2s and T−1−s². The output has no native enumeration or existence claim. Run `python3 -I -S -B verify.py`.

**The missing near-turning sector admits an inverse ribbon in \(\kappa=k/625\).** Its slope half-width is a fixed \(50\) before secant approximation. The affine depth-two lift can be inverted in the same physical cell, so a floor sum counts the intersection. Together with #912, this covers the entire complementary ordinary-height region **inside the two critical disks**. The small-\(k\) candidates still require their separate test. No native enumeration or existence result follows.

### Invert through the turning point

Use \(S=T/g\), \(v=V/g\), \(y=Y/g\), \(\Delta=\delta/g^2\), and \(j=kS/g\). In the near-turning sector \(|v|<10\), fix \(\tau=\operatorname{sgn}s=\operatorname{sgn}Y\). Define on \([-11,11]\)
\[
y_0(v)=\tau\sqrt{\Delta+v^2},\qquad
J(v)=2y_0(v)(r+v-y_0(v)),\qquad h(v)=\frac1{2y_0(v)}.
\]
The margin from \(10\) to \(11\) allows for the real approximation error. The derivative
\[
J'(v)=2\left[\frac{\Delta+2v^2+rv}{y_0(v)}-2v\right]
\]
has sign \(\tau\) and absolute value greater than \(50\) throughout this interval, uniformly in all six cofactors. This uses \(4800<\Delta<4900\) and \(r\le104\). In particular, the inverse has no singularity at \(v=0\).

The exact norm difference and \(T=s(2Y+s)+1+2X\), with the complementary scale bounds, give
\[
|y-y_0(v)|<80000/S,\quad
|s-Sh(v)|<11,\quad
|j-J(v)|<10^8/S .
\]
For the last estimate, use \(ks=p+V-Y\) to write \(j=2y(r+v-y)+(ks/g)(s/g)+(k/g)(1+2X)/g\). These estimates use the actual quotient coordinates. Since \(S>10^{12}\), the inverse \(\widehat v=J^{-1}(j)\) exists on the expanded interval and satisfies \(|\widehat v-v|<2\cdot10^6/S\). Thus every actual candidate lies in
\[
\boxed{\left|s-\mathcal I_\tau(\kappa)\right|<50},
\qquad
\mathcal I_\tau(\kappa)=S h\!\left(J^{-1}(625\kappa S/g)\right).
\]

On the expanded interval one has \(|h'|<2\cdot10^{-5}\), \(|h''|<2\cdot10^{-6}\), and \(|J''|<10\). Differentiating the inverse formula gives \(|\mathcal I_\tau''(\kappa)|<S^3/g^2\). Its endpoints can be enclosed by rational bisection. Comparisons with \(J(v)\) reduce to sign tests and squaring against the rational radicand \(\Delta+v^2\).

### Exact floor-sum filter and its scope

At critical-disk precision \(b=\lfloor\nu/10\rfloor+1\), write the full-cancellation affine reduction as
\[
\kappa\equiv u+c_1(s-s_0)\pmod{5^{3b}},
\qquad s\equiv s_0\pmod{5^b}.
\]
The coefficient \(c_1\) is a unit modulo \(5\) on both phases. Therefore \(\kappa\) must lie in one class modulo \(5^b\), and \(s\) is an affine residue in \(\kappa\) modulo \(5^{3b}\). Join this with the **same** physical pair cell modulo \(M\). On the resulting \(\kappa\)-progression, the slope residue is affine in the progression index modulo \(P=M5^{3b}\).

Use secants of \(\mathcal I_\tau\) over \(\kappa\)-segments of length at most
\[
\sqrt{\frac{Pg^2}{100S^3}}.
\]
The curvature error is at most \(P/800\); rational endpoint enclosures within \(P/100\), together with the width \(50\), keep the half-width below \(P/32\). The cover uses at most \(2+5040\sqrt{S/P}\) segments per sign and physical cell. Each \(\kappa\) has **at most one** slope in its ribbon and residue class. By comparison, the uncoupled signed slope interval contains at least \(\lfloor9S/(1400P)\rfloor\) representatives per residue. This is a proved reduction in candidate multiplicity, without an assumption on how often the remaining residue hits.

The affine lower and upper edges give two Euclidean floor sums, exactly as in #912 with the coordinates exchanged. A zero rejects the whole segment. At a hit, the full lift, actual quotient, marks, height, and rotation must still be checked. Use this inverse chart for \(|V|<10g\) and the #912 chart for \(|V|\ge10g\), including equality in the latter. The coverage statement concerns the complementary critical-disk candidates, not the whole native chart.

### Exact finite comparison

I independently checked the #904 actual \(3,5\) fixture in inverse coordinates, restricting to \(|V|<125000\). The comparison uses rational secants of \(s=(p+V-Y)/(625\kappa)\), with the exact height bound on \(|Y|\). It exercises a nonconstant inverse residue and retains the paired non-\(5\) guard cell. The exact checker then applies all six fixture marks and the Gaussian rotation.

| Signed slope interval | Rectangular residue pairs | Inverse-ribbon leaves | Exact marked result |
|---|---:|---:|---|
| \([-12000,-32]\) | 10 | 1 | \(s=-32,\ k=-142500,\ n=302288487620\) |
| \([32,12000]\) | 10 | 0 | Empty |

The positive has \(V=-2983508/25\) and passes the strict turning cut. The exhaustive oracle agrees. These finite reductions do not predict a native hit rate.

