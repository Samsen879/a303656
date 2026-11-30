# Exclude infinite exact H91 squares on any fixed algebraic chart

**No fixed algebraic cover of the Pell parameter can produce infinitely many exact H91 square values.** This holds in every degree, including even covers and covers whose auxiliary coordinates live in larger fields. The finiteness is ineffective in general. It leaves isolated protected witnesses and height-dependent constructions open.

More precisely, let \(x_m=U_m+\sqrt{250}V_m=\beta^m\) be the actual Pell parameter, and put \(Z_m=2U_mV_m\). For any fixed nonzero polynomial \(\Phi(x,D)\) with algebraic coefficients, only finitely many \(m\) admit integers \(D,C\) satisfying
\[
\Phi(x_m,D)=0,\qquad
C^2=D(200Z_m^2+36+11D)-16.
\]
The result already holds before imposing Gaussian support or \(D\equiv2\pmod{40}\), so it applies with those restrictions and on every protected suborbit.

### Why even power covers still fail

Work over \(K=\mathbb Q(\sqrt{10})\). On the Pell curve, \(Z=(x^2-x^{-2})/(2\sqrt{250})\). An exact square identity would imply
\[
(11D+100Z^2+18+\sqrt{11}C)
(11D+100Z^2+18-\sqrt{11}C)
=\frac{f(x)}{100x^8},
\]
where \(f(x)=x^{16}+356x^{12}+49286x^8+356x^4+1\).

At \(p=5483\), \(10\) is square and \(11\) is nonsquare. The polynomial \(f\) has a simple root \(4535\bmod p\), which is \(4358^2\bmod p\). Hence in the split embedding \(K\hookrightarrow\mathbb Q_p\) it lifts to a simple root \(\alpha\) that is a square unit.

Consider **any** power cover \(x=c\,y^d\) over \(K\) with at least one actual orbit lift \(c\,y_0^d=\beta^{m_0}\). Rescale \(y=y_0w\). Then \(\alpha/\beta^{m_0}\) is a square unit, since \(\beta=(4443+1405\sqrt{10})^2\). Write \(d=2^e d_{\rm odd}\). The square subgroup of \(\mathbb F_p^\times\) has odd order \(2741\), so Hensel lifting gives a \(2^e\)-th root of this ratio in \(\mathbb Q_p\). The remaining odd-degree root polynomial has an irreducible factor of odd degree. Thus \(f(\beta^{m_0}w^d)\) has a simple root over an **odd-degree** extension of \(\mathbb Q_p\). This also works when \(p\mid d\), since the derivative at the lifted root is nonzero in characteristic zero.

In that odd-degree extension, \(11\) remains nonsquare. At the simple root, the order of any rational-function norm from adjoining \(\sqrt{11}\) is even. The displayed right side has order one. Therefore no such power cover supports an exact square identity.

### Why this covers arbitrary fixed algebraic charts

Suppose infinitely many actual square values satisfy \(\Phi\). Replace \(\Phi\) by a product of its coefficient-field conjugates to work over \(K\). The triples \((x_m,D,C)\) lie on a fixed algebraic curve after vertical components are discarded. A geometric component containing infinitely many of these \(K\)-points is defined over \(K\), since distinct conjugate components have only finitely many intersections. Away from finitely many singularities, the points lift to its smooth projective normalization \(X\).

Remove the fibers over \(x=0,\infty\). On the resulting affine curve, the coordinate ring is finite over \(K[x,x^{-1}]\). Choose integral generators and clear their fixed coefficient denominators outside a finite set \(S\). At each of our points \(x_m=\beta^m\) is a unit, so the monic equations for the generators make their values \(S\)-integral. Siegel’s theorem forces genus zero and at most two geometric points removed. Each of the two fibers is nonempty, so there is exactly one point in each, and both are \(K\)-rational. Taking those points as zero and infinity identifies \(X\) with \(\mathbb P^1_K\) and puts the map in the form \(x=c\,y^d\). The local argument rules out the square identity on that cover. [Corvaja and Zannier’s proof of Siegel’s theorem](https://comptes-rendus.academie-sciences.fr/mathematique/articles/10.1016/S1631-073X%2802%2902240-9/)

This argument uses the integer outputs \(D,C\) themselves to form the curve. It does not require the hidden lift coordinates to lie in a fixed field.

### Protected arithmetic control

I reproduced the simple root at the **protected** index \(k=K+2695T\). It has \(v_{5483}(100Z^4+36Z^2+5)=1\), and the \(e73\) congruence holds. The separate verifier passed all nine positive identities and 47 negative blocks. The replay also includes an isolated exact square at \(x=1\), outside the protected range. [Frozen orbit verifier](https://github.com/Samsen879/a303656/blob/76ae17fcfac7ba2e1adc0f885d75855e63bb118/analysis/h91-frozen-first48-trace-simultaneous/verify.py) · [Nine-positive and 47-negative verifier](https://github.com/Samsen879/a303656/blob/2d08e48a3a2934c05ec7d4d463ecd9a494d95916/analysis/r10_pell_nine_h91/verify_nine.py)

Run `python3 -I -B verify.py` with the bundled frozen verifier.

An infinite successful construction would have to escape every fixed algebraic relation between the Pell parameter and \(D\). The argument gives no height cutoff for isolated exceptions and establishes no tenth protected positive.
