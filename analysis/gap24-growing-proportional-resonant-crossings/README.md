# Growing nonresonant and resonant normalized crossing families

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Builds on [#3664 fixed proportional crossing](https://github.com/Samsen879/a303656/blob/56141a06297afe5b83fae31b63227df837270f7e/analysis/gap24-signed-proportional-native-crossings/README.md) and the [#3661 absolute crossing comparison](https://github.com/Samsen879/a303656/blob/dfb83b9b3512e77bf84b1c21252cd0271922e328/analysis/gap24-endpoint-paired-absolute-gram-crossings/README.md). Scope: original geometric endpoint-paired **principal row modes** in the stated fixed-13 native angular block. The result does not sum the remaining modes or the full weighted Brun pool.

The signed multiplier argument extends to a growing, disjoint family of primitive ratios, including resonant ratios. At \(B=X^{2/5}\), take \(P=X^{1/20}\), \(a\asymp P\), \(4/3\le b/a\le3/2\), and \((a,b)=1\). After summing the family, the signed crossing sum saves **\(X^{-7/60}\) on the nonresonant ratios and \(X^{-1/15}\) on the resonant ratios**, relative to the entrywise-absolute sum on the same modes. The construction works up to \(P\le c\sqrt X/B\) with a sufficiently small fixed \(c\).

### Native family and resonance classification

Use \(u=(2,3)\), \(v=(1,1)\), and
\[
 r=wu+5v,\qquad r'=w'u+7v,\qquad
 w\equiv6\pmod{5M},\quad w'\equiv8\pmod{7M},
 \qquad M=216\cdot13^2.
\]
Write \(Q=\|r\|^2\), \(R=\|r'\|^2\), and \(\nu=(b/a)^2\). Take \(B/\sqrt{13}\le w\le6B/(5\sqrt{13})\), and impose
\[
 \frac4{11}\nu(\nu-1)\frac{Q^2}{X}
 \le R-\nu Q\le
 \frac4{9}\nu(\nu-1)\frac{Q^2}{X}.
\]
The exact derivative crossing lies in \(X/2<m_*<3X/4\). There are \(\asymp B^4/X\) row pairs per ratio. The ratio spacing is \(\gg P^{-2}\), whereas the selector width in \(R/Q\) is \(O(B^2/X)\). This gives disjoint physical row-pair families for \(P\le c\sqrt X/B\).

For a row \(wu+tv\), \(w\equiv1\bmod t\), the exact determinant-\(24\) solutions give
\[
 \frac{D_Q}{Q}\equiv \frac{24}{t}
 -\frac{24\langle u,r\rangle}{tQ}\pmod1.
\]
Consequently the four rational parts in the inverse-dot combinations are
\[
 \sigma\frac{24a}{5}+\tau\frac{24b}{7},
 \qquad \sigma,\tau\in\{-1,1\}.
\]
**All four resonate exactly when \(5\mid a\) and \(7\mid b\).** Otherwise each is at distance at least \(1/35\) from an integer. Both classes contain \(\asymp P^2\) primitive ratios, by Möbius inversion in fixed residue classes.

### Signed summation with the literal endpoint pair

Set \(Y=\sqrt X\), \(F_0=BY/H\), and \(\Lambda=F_0B/Y\). Use \(h=Ma\ell,\ h'=Mb\ell\) on a full multiplier dyad \(L\le\ell\le2L\), with \(L\asymp F_0/(MP)\). The harmonics remain below the original cutoff \(K=\lfloor X^{1/4}\rfloor\). Write
\[
 f_Q(m)=Q^{-1/2}\sqrt{4m+48-Q-576/Q}.
\]
Expanding the product of the two literal endpoint differences, each difference-phase term has multiplier phase
\[
 \sigma aD_Q/Q+\tau bD_R/R+a f_Q(m_1)-b f_R(m_2).
\]
Here \(m_1,m_2\) are the actual physical levels on the smoothing rays, at either end of the window. The archimedean difference is positive and \(\asymp PB/Y\) throughout the original start interval. The inverse-dot corrections are \(O(P/B)\), and the endpoint and smoothing shifts cost \(O(PH/(BY))\). Both are smaller than \(PB/Y\).

Thus the exact multiplier phase has a fixed gap in the nonresonant class and a gap \(\asymp PB/Y\) in the resonant class. Geometric summation and Abel summation with the actual sawtooth coefficients give, per row pair,
\[
 \begin{array}{c|c}
 \text{class} & \text{signed multiplier sum}\\ \hline
 \text{nonresonant} & O(F_0^{-2})\\
 \text{resonant} & O(F_0^{-2}Y/(PB)).
 \end{array}
\]
The sum-phase terms are smaller by the first-derivative integral test on the hard start interval. The difference-phase estimate is made before that integral and keeps both physical endpoints and the four-disk average.

The absolute comparison on the same family is \(\gg L F_0^{-2}\Lambda^{-1/2}\) per row pair. On \(\ell\equiv0\bmod35\) both inverse-dot cosines tend to one, and the real stationary factor is bounded away from zero for a positive proportion of multipliers: its step is \(\asymp PB/Y\) and its span is \(\asymp\Lambda\). Summing the disjoint family therefore gives relative savings \(O(PX^{-1/6})\) and \(O(X^{-1/15})\), respectively.

### Where this method stops

Above \(P\asymp Y/B\), a positive-density family of \(P^2\) ratios cannot have disjoint full-width crossing selectors: their total relative length is \(\asymp P^2B^2/X\). Independently, even for a single pair, the exact archimedean difference has range \(\asymp PB/Y\) across the starts. When this tends to infinity it crosses an integer after any fixed inverse-dot shift. The smoothing shifts do not remove that range. Thus a uniform geometric-sum gap cannot pay that regime.

For the generic prime-norm crossings of #3661, a concrete next signed operator is completion across the **thin transverse harmonic strip**, before stationary phase. For fixed norms, its hard endpoints are \(\lceil\rho_-j\rceil,\lfloor\rho_+j\rfloor\), where \(\rho_\pm\) are the exact crossing slopes at the start cutoffs. Abel summation in \(j'\) gives the two literal Dirichlet numerator terms at those endpoints. Keeping them signed leaves a joint estimate in the native phases \(\xi_R\) and \(\xi_Q+\rho_\pm\xi_R\), including the fractional endpoint factors. This specifies the correlation a two-frequency large sieve would need to bound. The single-multiplier saving does not give that estimate.



### Checks and uniform details

For `m1=m2=m` with `m` in the original range, put `U=4m+48` and `delta=R-nu*Q`. The exact difference of squares is
```text
(a f_Q(m))^2 - (b f_R(m))^2
 = a^2 [ U*delta/(Q*R) + (nu-1) + 576*(nu/R^2 - 1/Q^2) ].
```
The first two terms are positive and comparable to one, and the last tends to zero. Divide by the sum of the two positive phases, of size `P Y/B`. Shifting the levels to their actual smoothing-ray and endpoint locations introduces the smaller stated error. This supplies the resonant exact gap and the sign without invoking an estimate on mixed-sign inverse-dot coefficients. In the upper-limit disjointness result the norm selector's length is measured at each compatible first row. For the lower comparison at the upper size cap, take the fixed cap constant small enough that the stationary phase step even on every 35th multiplier is uniformly small. Then the total span guarantees a positive fraction away from cosine zeros. The remainder estimates and small, fixed radial endpoint amplitudes follow the pinned proportional proof. Both classes have a positive density of primitive ordered pairs: for the resonant class use `a=0,b=1 mod 5`, and `a=1,b=0 mod 7`; for a nonresonant class take both coordinates 1 mod 35. In each admissible fixed class, sum the Möbius congruence counts on the expanding planar wedge, with error `O(P log P)`, and the product over primes not dividing 35 is positive.

Run `python3 -I -B replay.py | cmp - replay.out`. The finite replay checks two large rational ratios by exact ranges, roots, congruences, geometric separations, sixteen phase/branch atoms and exponent arithmetic. It does not evaluate the full Gram integral.
