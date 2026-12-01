# Two-axis congruence collision bound and effective onset 169

**A two-axis collision bound lowers the sufficient onset to \(2^{2^{169}}\).** For every real \(X\ge 2^{2^{169}}\), the actual exception proportion in \(X<n\le2X\) is strictly below **224.202337766905 ppm**. The new bound replaces the coefficient **24 by 16** on the complete packed mixed-conductor tail. It retains the reference modulus, joint 43/127 head, physical head slope, and endpoint bounds. The previous gate at \(s=170\) gave 224.202354464165 ppm. [#2057](https://github.com/Samsen879/a303656/pull/2057)

### The new collision bound

Use the actual inner rectangle of labels \(3^c+5^d\), with lengths \(L_3,L_5\). Let \(\rho(M)\) be the probability that two independently drawn labels from that **finite multiset** agree modulo \(M=2^v3^e r\), where \((r,6)=1\). Write \(k=\operatorname{ord}_{r}(3)\), with \(k=1\) for \(r=1\), and define
\[
\lambda(v,e)=
\begin{cases}
1/(2\cdot3^{e-1}),& e\ge1,\\
1/2,& e=0,\ v\ge3,\\
1,& e=0,\ v\le2.
\end{cases}
\]
Then
\[
\boxed{\displaystyle
\rho(M)\le\frac{\lambda(v,e)}k+\frac{1+2e}{L_3}+\frac1{L_5}.}
\tag{1}
\]

Fix the other label \((c',d')\). For \(e\ge1\), discard \(c<e\) or \(c'<e\) at total cost at most \(2e/L_3\). On the remaining pairs, equality mod \(3^e\) requires \(5^d=5^{d'}\bmod3^e\). This puts \(d\) in one class modulo \(2\cdot3^{e-1}\), since \(v_3(5^2-1)=1\). For \(e=0,\ v\ge3\), the four parity pairs \((c\bmod2,d\bmod2)\) give the four distinct label residues \(2,6,4,0\bmod8\). Equality forces \(d\equiv d'\bmod2\), irrespective of \(c\). After choosing \(d\), equality mod \(r\) puts \(c\) in at most one class modulo \(k\). The good-pair bound is therefore
\[
\min(1,\lambda+L_5^{-1})\min(1,k^{-1}+L_3^{-1}),
\]
which gives (1). This counts the same actual labels under both congruences.

The shifted-correlation divisor weights are \(w_0=4,\ w_1=0,\ w_v=24\) for \(v\ge2\), before dividing by \(\pi^2\). When \(r\nmid q_z\), summing the leading term in (1) over **all** binary and ternary powers gives
\[
\sum_{v,e\ge0}\frac{w_v}{2^v3^e}\lambda(v,e)
=
\underbrace{4+6+3}_{e=0}
+\underbrace{16\sum_{e\ge1}\frac{3^{-e}}{2\cdot3^{e-1}}}_{e\ge1}
=16.
\]
The old sum was \(24\). The packed bound \(\mathcal B(z)\) for the entire odd cofactor tail still applies, including mixed odd conductors and deep prime powers. The separate overflow budgets for \(2^v\nmid q_z\) or \(3^e\nmid q_z\) remain valid because \(\lambda\le1\). [Packed mixed-tail proof](https://github.com/Samsen879/a303656/pull/2057/files)

The finite-prefix error is explicitly paid. Let \(C=\log X\). On \(C^2\)-smooth divisors, the reciprocal-weighted mean of \(e=v_3(M)\) is \(1/2\). Using the existing reciprocal-mass bound \(13(1+2\log C)\), the bounds \(L_3\ge9C/10,\ L_5\ge3C/5\), and the existing rough-divisor allowance gives
\[
\frac8{3}
\left[13\left(\frac{20}{9}+\frac53\right)+26\right]
\frac{1+2\log C}{C}
=\frac{5512}{27}\frac{1+2\log C}{C}
<205\frac{1+2\log C}{C}.
\]
Here the rough estimate is still applied only to nonzero actual shifts. Equal-valued label pairs retain the original \(512/C\) diagonal budget. Thus the replacement for the full \(R\) input in #2057 is
\[
R_{\rm new}(z,C)=
\frac{16\mathcal B(z)+3936/(25z)}{\pi^2}
+\frac{205(1+2\log C)+512}{C}.
\]
The squared period error \(\Phi\), the signed mixed term and the physical window endpoints are untouched. [Finite-window proof](https://github.com/Samsen879/a303656/pull/2057/files)

### Exact gate and scope

At \(s=169\), take \(z=21\cdot2^{163}\), \(t=45/2^{31}\), and \(C_{\rm sp}\le23/2\). The exact rational gate charges **844,488,445** ticks at probability scale \(10^{-18}\), against the allowed **876,159,341**. With the joint head and the two window-normalization ticks, the cap is `224202337766905`. This leaves `31670896` ticks to spare against #2057’s original whole-window cap.

At \(s=168\), the conservative family with the new coefficient 16 still fails. Its relaxed sixth power of required-to-allowed payment is greater than **1.544151502**, even after dropping the positive finite-box, signed-test and endpoint costs. This is a restriction of the stated tail, Euler and modulus-size budgets. The next bit needs a further change to one of those inputs. [Independent joint-head replay](https://github.com/Samsen879/a303656/pull/2057/files)


### Independently rebuilt replay

Run `python3 -I -B verify.py`. It uses the exact probability grid and independent finite rectangle histograms, without executing any downloaded source. The order-one convention for r=1 makes the structural bound valid there as well. The original rough estimate is for nonzero actual shifts only and is not applied to the diagonal.
