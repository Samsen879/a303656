# Effective totient summation in the pinned mod-60 determinant proof

The separate totient averaging stage admits an explicit \(Z\log Z\) error with the original chart weights. The formula works for every residue class, including classes divisible by a pin prime, and for any fixed factor in the totient argument. The mod-\(4\) refinement follows directly from the formula. The prior rectangle and geometric covering bounds stay fixed.

## Uniform progression inequality

For positive integers \(F,M\) and an integer class \(a\bmod M\), put
\[
 S_{F,M,a}(Z)=\sum_{\substack{1\le n\le Z\\ n\equiv a\ (M)}}\varphi(Fn)
 \qquad (Z\ge0\ \text{real}).
\]
Its linear-density coefficient is
\[
 \alpha_{F,M,a}=\frac{\varphi(F)}{M}
 \prod_{\substack{p\nmid F\\p\nmid M}}(1-p^{-2})
 \prod_{\substack{p\mid M\\p\nmid F}}
             (1-\mathbf1_{p\mid a}/p).
\]
In particular \(0\le\alpha_{F,M,a}\le\varphi(F)/M\). With \(H_j=\sum_{d\le j}1/d\) and \(H_0=0\), there is the uniform absolute bound
\[
 \boxed{\quad
 \left| S_{F,M,a}(Z)-\tfrac12\alpha_{F,M,a} Z^2\right|
 \le B_F(Z),\qquad
 B_F(Z)=\varphi(F)Z(2 H_{\lfloor Z\rfloor}+1).
 \quad}
\]
Both the error and the leading coefficient have the upper endpoint \(Z\) as given. The finite count includes its atom when \(Z\) is an eligible integer. In a rational calculator one can use \(H_n\le1+\lceil\log_2 n\rceil\) for \(n\ge1\), with zero for \(n=0\), by grouping consecutive dyadic blocks.

To prove this, prime powers give
\[
 \varphi(Fn)=\varphi(F)n
     \prod_{\substack{p\mid n\\p\nmid F}}(1-1/p)
 =\varphi(F)n\sum_{\substack{d\mid n\\(d,F)=1}}\frac{\mu(d)}d .
\]
Write \(n=dk\). If \(r=(d,M)\) divides \(a\), then \(k\) lies in one class modulo \(M/r\), obtained by inverting \(d/r\) there. Otherwise the progression is empty. For any modulus \(q\) and class \(b\bmod q\), the count of positive \(k\le Y\) in that class differs from \(Y/q\) by at most \(1\) for every real \(Y\ge0\). This follows by taking its representative in \([1,q]\) and applying the floor formula. Partial summation then gives
\[
 \left|\sum_{\substack{1\le k\le Y\\ k\equiv b\ (q)}}k-\frac{Y^2}{2q}\right|
 \le 2Y.
\]
The bound is independent of the class and any sharing of primes in the original pin.

Summing these errors over \(d\le Z\) costs at most \(2\varphi(F)Z H_{\lfloor Z\rfloor}\). The main coefficient before extension is the truncated sum of \(\mu(d)(d,M)/(M d^2)\) over \((d,F)=1\) and \((d,M)\mid a\), multiplied by \(\varphi(F)\). The omitted reciprocal-square tail is at most \(1/\lfloor Z\rfloor\) for \(Z\ge1\), since \((d,M)/M\le1\). In the main term this costs at most \(\varphi(F) Z\), using \(\lfloor Z\rfloor\ge Z/2\). For \(Z<1\) the count vanishes and the displayed bound follows from \(\alpha\le\varphi(F)/M\). Finally the extended coefficient factors as displayed, because each \(\mu(d)\ne0\) is squarefree. A prime dividing \(F\) is omitted, one dividing \(M\) but not \(F\) contributes \(1-\mathbf1_{p\mid a}/p\), and the other primes contribute \(1-1/p^2\).

A nonunit pivot pin also has an exact arithmetic reduction. The condition \(g n\equiv b\bmod M\) is empty unless \(D_0=(g,M)\mid b\). Otherwise reduce to one class
\[
 n\equiv(g/D_0)^{-1}(b/D_0)\pmod{M/D_0}
\]
with the obvious interpretation at modulus one. Intersect other pins by the ordinary generalized CRT. The boxed estimate applies after this reduction, uniformly in the common fixed part. The application below keeps the original reduced classes, so it never merges classes selected by the determinant and norm conditions.

## Original even and odd chart weights

The pinned pair proof fixes \(g\mid J_0\), a canonical sector and a reduced class for \((A,B;c,d)\), with \(a_{\rm pivot}=gA\). Write \(A_0\) for its first coordinate. For its odd-prime part set \(D=\gcd(A_0,15)\), \(E=15/D\), and \(\mathcal D_{15}=24\cdot120=2880\). The rectangle density, per unit normalized area, is
\[
 P_g\,\varphi(q),\qquad
 P_g=\frac{g\gamma\theta}{E^2D\varphi(D)}.
\]
The pinned factors are \(\gamma=1\) in chart \(E\) and \(1/4\) in chart \(O\). The factor \(\theta=1\) for the reduced class mod \(15\), and \(1/4\) for the added mod-\(4\) refinement of the odd chart when \(v_2(h)=1\). These are the original rectangle factors. The arithmetic average below does not alter those densities.

In chart \(E\), the actual weight is \(\varphi(q)=\varphi(A)\), so take \(F=1\). In chart \(O\), \(q=A\) for odd \(A\) and \(q=2A\) for even \(A\). Hence the actual weight is \(\varphi(2A)\) on every \(A\), since \(\varphi(2A)=\varphi(A)\) when \(A\) is odd. Here take \(F=2\). Thus both are instances of the boxed inequality. In particular the odd chart has the correct factor of two on each even-pivot weight.

For \(M=15\) and \(F=1,2\), the leading density is \(\zeta(2)^{-1}\) times the factor \(1\) or \(4/3\), times
\[
 \prod_{p\mid D}\frac1{p+1}\prod_{p\mid E}\frac{p}{p^2-1}.
\]
The classes \(p\mid A_0\) retain the nonunit factor \(1/(p+1)\). Division by \(E^2D\varphi(D)\) leaves \(1/\mathcal D_{15}\) as the product of the two odd-prime factors. This reproduces the pinned coefficients \(1/(2\zeta(2)),2/(3\zeta(2))\) after the integration of \(A\,dA\) in the full class.

In chart \(O\), the prime \(2\) already divides \(F\). Thus changing \(M=15\) to \(M=60\) divides \(\alpha\) by four for each of the four lifts of \(A_0\), since the new modulus contributes a factor \(1/4\) and the omitted prime \(2\) gives no further class distinction. This proves effective quartering across all four mod-\(4\) residues with the boxed error at \(F=2\). It avoids splitting into \(2\)-valuation strata. Along with the original rectangle factor \(\theta=1/4\), this gives the old \(1/16\) contribution for each homogeneous refined class. The error applies to every class, including simultaneous singular classes at \(3\) or \(5\).

## Weighted discrepancy with exact endpoint conventions

Let \(d\nu=\sum_{n\equiv a\ (M)}\varphi(Fn)\delta_n-\alpha_{F,M,a}x\,dx\) on the positive axis. Its prefix discrepancy on \((0,Z]\) is bounded by \(B_F(Z)\); for a left limit of the prefix use the same bound by monotonicity of \(B_F\). For a real interval with endpoints \(0\le l\le u\), any endpoint conventions, and pointwise bounded-variation \(f\), the following holds:
\[
 \left|\int_I f\,d\nu\right|
 \le B_F(u)\left(|f(l)|+|f(u)|+\operatorname{Var}_{[l,u]}(f)\right).
\]
On a prefix starting at zero the term \(|f(l)|\) can be removed, since there is no mass at zero. For a closed singleton the displayed bound uses the difference between the left and right prefixes.

One proof subdivides the interval with all of its integer atoms as partition points. For \((t_{j-1},t_j]\) use the step value \(f(t_j)\), assigning the exact value at every counted atom. Include the singleton of the left endpoint separately if that endpoint is closed. For an excluded right endpoint use the left-limit prefix value there. Abel summation on this finite sequence leaves the two endpoint terms and the variation of the successive step values. The initial step term and its variation can be bounded by \(|f(l)|+\operatorname{Var}(f)\). Refinement converges for the absolutely continuous integral by bounded-variation Riemann integrability. Thus this argument keeps exact point values, including jump and singleton values for the discrete counts. It also applies to signed \(f\).

## Pricing the chart averaging on the two physical cuts

For real \(X\), the original integer cuts are \((L,U]=(0,\lfloor X\rfloor]\) and \((\lfloor X\rfloor,\lfloor2X\rfloor]\). Let \(f_C(a_{\rm pivot})\) be the normalized canonical region area for the initial norm cutoff \(n\le C\) at pivot \(a_{\rm pivot}\) in one reduced class and sector. Use the geometric bounds from the pinned cover:
\[
 0\le f_C\le4,\qquad \operatorname{Var}(f_C)\le8 .
\]
For an initial window use \(f_I=f_U\), with its zero lower count. For a subtracted cut use \(f_I=f_U-f_L\), so \(0\le f_I\le4\) and \(\operatorname{Var}(f_I)\le16\). This uses monotonicity in the norm cutoff. Exact reductions use the corresponding initial or subtracted area at the transformed norm cutoffs with their inherited endpoint conventions. The pivot upper bound \(T\) is chosen to cover both cutoffs, and \(Z=T/g\). The function \(f_I(gx)\) has the same bounds in the reduced pivot coordinate \(x\).

For the regular pivots \(A>1\), the main-term sum to be averaged is
\[
 P_g\sum_{\substack{1<A\le Z\\ A\equiv A_0\ (M)}}
                        \varphi(FA)f_I(gA)
\]
with \(M=15\) or \(60\) and the actual chart \(F,\theta\) as above. The smooth leading term is
\[
 \frac{P_g\alpha_{F,M,A_0}}{g^2}
                    \int_0^T a_{\rm pivot}\,f_I(a_{\rm pivot})\,da_{\rm pivot}.
\]
For the full arithmetic prefix including \(A=1\), the absolute error is at most \(12P_g B_F(Z)\) on the initial cut, or \(20P_g B_F(Z)\) on the subtracted cut, by the one-endpoint form of Abel summation. To compare the regular arithmetic sum to the displayed full integral, subtract the arithmetic \(A=1\) summand \(P_g\varphi(F) f_I(g)\) exactly when \(Z\ge1,A_0\equiv1\bmod M\). Its magnitude is at most \(4P_g\varphi(F)\). The actual exceptional chart count at \(A=1\) stays a separate estimate. Equivalently one can compare the regular arithmetic sum to the integral over \(g<a_{\rm pivot}\le T\) by the general two-endpoint bound and isolate the smooth contribution below \(g\).

There is also a crude explicit total for this stage, if desired. In the original charts \(\varphi(F)=1\), \(P_g\le g\), and \(g B_F(T/g)\le T(2H_{\lfloor T\rfloor}+1)\). Across \(g\mid J_0\) one may bound the error of this stage by
\[
 8\,C_{\rm cls}\,c_I\,T(2H_{\lfloor T\rfloor}+1)\tau(J_0)
\]
per chart, with \(c_I=16\) or \(24\) for initial or subtracted cuts including the arithmetic deletion. Here \(8\) is the inherited number of sectors, \(C_{\rm cls}=\mathcal D_{15}\) for the mod-\(15\) stage and \(16\mathcal D_{15}\) for the refined odd case, using the pinned class counts. The per-class bound is preferable when actual residue and geometric data are available. When norm halving or odd-gap doubling produces a signed combination, add the bounds for the chart terms actually used. No factor depending on a choice of unit part or the sign of a cutoff is implicit in the progression errors.

At the signed-score level, keep the original \(W=U-L\) and \(N=\#\{(c,d):3^c+5^d\le U\}\). Summing a per-pair totient-stage error uses the multiplier \(|S_{xy}|/(WN^2)\) for each unequal numerical shift pair of labels with original tags \(x,y\). Each appearance of a label of shift \(28\) is retained with its own tag. The exact norm halving maps counts at both integer cuts before it maps the area functions. The denominator \(W\) stays physical in both windows. [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

## Native controls and scope

The replay checks the arithmetic by direct gcd counting, including fixed multipliers sharing primes with the modulus. It checks all reduced mod-\(15\) local factors and the four mod-\(4\) lifts. A signed bounded-variation example has a singleton spike and verifies all four endpoint conventions.

Native class-\(8\bmod60\) vectors produce an even chart at shifts \(2,10\) and \(n=308\), and the two odd-chart pivot parities at shifts \(4,14\) with \(n=248\) and \(2,652\) with \(n=2828\). A further pair at shifts \(2,652\) and \(n=3548\) has actual pivot \(80\), fixed part \(g=5\), and reduced pivot \(A=16\). The congruence \(5A\equiv20\bmod60\) gives \(A\equiv4\bmod12\), and joining the actual reduced mod-\(15\) pin gives \(A\equiv16\bmod60\). Dividing while retaining modulus \(60\) would exclude this native pivot. These atoms are tested both at an exact first upper or dyadic lower cut and an exact dyadic upper cut, with the corresponding physical window widths.

The other native negative control uses \(A=20\) in the odd chart, where the totient weight is \(16\) and its modulo-\(5\) pin is nonunit. In its mod-\(60\) class the multiplier of \(1/\zeta(2)\) in the linear density is \(1/48\). Treating that \(5\)-part as a unit gives \(5/192\). The smaller discrepancy above cannot absorb that change in the quadratic leading term as \(Z\) grows.

This prices the totient progression and its weighted partial summation. The prior completed sums and geometric cover are reused, and the exact determinant-slab factors are inherited. Global pivot ties and the exceptional charts still need their separate counts and constants before a full pair-error constant or a finite onset can be claimed.

## Offline replay

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
