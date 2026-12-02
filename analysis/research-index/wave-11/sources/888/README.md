**The complementary ordinary-height chart splits into two sign branches.** For \(r=104\), they leave a forbidden interval
\[
\boxed{-14213\ \le\ kT/g^2\ \le\ -13201}.
\]
On the positive-slope branch, the true quotient gives an exact transition at \(V_0=(\delta-p^2)/(2p)\), with a forbidden interval on both sides of \(V_0\). The complement also has \(m<3C/8\), so the previous depth ceiling now holds throughout the ordinary chart.

### Two branches from the exact norm difference

Take \(p=rg>0\) by simultaneous reflection and use
\[
q=\frac{\delta+Tk+k(k-1)(1+s^2)}p,\quad
V=(q-p)/2,\quad Y=p+V-ks,\quad W_0=X+k.
\]
Write \(R=\sqrt{H/G}\) and \(B_k=g^3/(1000T^2)\). Throughout this result \(H<n\le2H\) and \(|k|>B_k\).

The native constants give \(R<70g\), \(4800g^2<\delta<4900g^2\), \(T>10^{12}g\), \(T/R^2<10^{-5}\), and \(B_k>10^{11}\). The early norm and \(2(X+sY)=T-1-s^2\) imply \(|s|>T/(4R)\). Indeed, for \(|s|\le T/(4R)\), Cauchy–Schwarz would give
\[
T\le 1+\frac{T^2}{16R^2}+3R+\frac{3T}{4}<T.
\]
Since \(|ks|=|p+V-Y|<274g\), these bounds give
\[
|s|/g<10^{-8},\qquad |k|/g<10^{-7}.
\]

The exact difference
\[
Y^2-V^2=\delta+2kW_0-k^2
\]
now gives \(69<|Y|/g<100\). In \(T=s(2Y+s)+1+2X\) the term \(s(2Y+s)\) is positive, so \(\operatorname{sgn}s=\operatorname{sgn}Y\). It also follows that \(|s|<T/(100g)\).

For \(y=Y/g,\ v=V/g,\ j=kT/g^2\), the same identities give
\[
\left|j-2y(r+v-y)\right|<10^{-4}.
\]
The error is at most \(|ks/g|\,|s/g|+(|k|/g)|1+2X|/g\). Also
\[
\left|y-\operatorname{sgn}(s)\sqrt{\delta/g^2+v^2}\right|<10^{-6}.
\]
Thus the two explicit functions obtained by substituting the signed square root into \(2y(r+v-y)\) describe the branches to within \(10^{-3}\).

For \(r=104\), \(r+v>34\). If \(s>0\), then \(2y(r+v-y)>-13200\) for \(69<y<100\). If \(s<0\), writing \(z=-y>69\) gives \(2y(r+v-y)<-2\cdot69(34+69)=-14214\). This proves the gap. For any cofactor, the negative-slope branch has \(k<0\). For \(r=2,12,14,22\), the positive-slope branch also has \(k<0\), since \((Y-V)/g>28\).

### Exact quotient transition and physical marks

On the positive-slope branch, subtraction of squares gives the exact identity
\[
k\big[s(p+V+Y)+2W_0-k\big]=2p(V-V_0).
\]
Here \(p+V+Y>(r+28)g\), and \(s>T/(280g)\). The bracket is therefore greater than \(T/10\). In particular,
\[
\operatorname{sgn} k=\operatorname{sgn}(V-V_0),
\qquad
\boxed{|V-V_0|>\frac{g^2}{20000rT}} .
\]
This is a restriction on the actual quotient \(q=p+2V\).

At positive pole depth \(m\), the all-depth cancellation guard gives \(5^m\mid1+s^2\). The new bound on \(s\) yields \(5^m<(T/g)^2<5^{3C/8}\), hence \(\nu-m\ge5\) and \(k\equiv1875\bmod3125\). The three inert zero marks at \(103,131,151\) still force \(V=W_0=0\) in their local rings. Thus, with \(Q=103\cdot131\cdot151\),
\[
V\in \frac{Q}{5^m}\mathbb Z .
\]
On the positive-slope branch this lattice must lie on the correct side of the forbidden interval around \(V_0\). The other three physical reads, the non-\(5\) divisibility guard, and the exact pole cancellation still apply to the same \(s,k,q\). These bounds give exclusions and a branch test, without deciding the remaining native candidates.

### Replay

The two small controls use actual \(3,5\) labels and \(r=104\), one on each sign branch. They verify the exact transition, cancellation, and rotations. The native numerical gap uses the separate certified scale inequalities above.


Run `python -I -S check.py`. The complementary inequalities use the original quotient, with two exact smaller integer controls. Together with [#886](https://github.com/Samsen879/a303656/pull/886) m<3C/8 holds throughout this ordinary chart. It does not decide remaining native branches.
