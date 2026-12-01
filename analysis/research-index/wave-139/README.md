# A303656 independent audit · Wave 139

## #1669 · Rational reduced Mumford degree four excluded

The sign of the specified class is \(s_*=[-F_0/d]\), \(F_0=F(0)\), on the literal genus-16 curve \(y^2=-dF(d)\). The odd-degree coordinate is \(-F_0/d\). For degree four, dividing the descent evaluation by \(s_*\) gives the square test \(-F_0\theta q(\theta)/E\) at each branch root \(\theta\), where \(q=Ad^4+Bd^3+Ld^2+Md+E\) is the primitive coordinate polynomial and \(E=q(0)\). The branch point at \(d=0\) is the reduced-divisor basepoint. The two old points at infinity can appear in a rational divisor only together and are a hyperelliptic pair. All other branch coordinates have rational degrees 6 or 27. These points therefore require no special descent evaluation for a rational reduced divisor of degree four.

### Independent enumeration

The frozen \(J\) agrees with #1666. The independent code uses inverse binary Frobenius and the Artin–Schreier trace test in the two unramified components of residue degrees 8 and 19. A primitive quartic gives a unit in both components. Since \(v_2(F_0)=2\), \(c=v_2(E)\) is even. Write \(E=2^c z\), \(z\) odd, and divide all coefficients by \(z\) for the mod-8 test. Hensel lifts a unit square root from mod 8. The independently enumerated full coefficient lists appear in the receipt.

| \(c\) | Near types, \(M/z=3\bmod8\), \(B/z\) even | Remote types, \(B/z\) odd |
|---|---:|---:|
| 0 | 0 | 0 |
| 2 | 4 | 8 |
| even \(\ge4\) | 4 | 8 |

The remote types have \(B/z=3\) or 7, \(4\mid A\), and \(2\mid L\). The two classes cover all survivors. Independent bit lifting and synthetic division recover \(\rho_0=4937452\bmod2^{25}\), \(\rho_\infty=r_\infty/16\) with \(r_\infty=11080815\bmod2^{25}\), and \(2^{20}J(r/16)/(r-r_\infty)\equiv r^5\bmod8\).

### Near and remote roots

For the near types at \(c=2\), \(\rho_0\equiv12\bmod32\) gives \(q(\rho_0)\equiv8z\bmod16\). The Kummer valuation is \(2+2+3-2=5\). At \(c\ge4\), substituting \(d=2^c r\) gives a simple root \(r=-z/M\bmod8=5\). Its curve value has even valuation \(c+2\), but nonsquare unit. In fact \(F_0/4=5\bmod8\), \(F'(0)\) is odd, and higher powers of \(d\) disappear modulo 8 after division by 4. Thus \(F(d)/4\) is 1 at \(c=4\) and 5 at \(c\ge6\), giving respective units 3 and 7 for \(-dF(d)\).

For the remote types let \(s=v_2(A)\ge2\), \(h=A/2^s\). Substituting \(d=r/2^s\) makes the normalized quartic reduce to \(r^3(hr+B)\) modulo 2. It has exactly one simple unit root. Its equation after dividing by \(r^3\) is
\[
hr+B+e(r)=0,\qquad e(r)=2^sL/r+2^{2s}M/r^2+2^{3s}E/r^3 .
\]
The correction is zero mod 8 because \(2\mid L\) even at \(s=2\). Thus \(r\equiv-B/h\bmod8\). Both the near and remote simple roots specify a single point of a rational divisor after base change to \(\mathbb Q_2\), so the curve value at either root must be a square.

- At \(s=2\), \(J(d)/d^5\) and \(g(d)/d^{27}\) both have unit 5 mod 8. Hence the curve square condition forces \(r=7\) and \(h/z=B/z\), which is 3 or 7 mod 8. At \(\rho_\infty\), the Kummer condition reduces to unit \(h/z\). In detail the leading \(A\rho_\infty\) has valuation \(-2\), and the first relative correction \(B/(A\rho_\infty)\) is 4 mod 8. This gives the contradiction.
- At \(s=3\), \(J_5d^5\) leads and the curve value has odd valuation \(-99\).
- At \(s=4\), the curve class is \(-r(r-r_\infty)\). The Kummer expression at \(\rho_\infty\), after removing the square fourth power of \(\rho_\infty\), has class \((-F_0/E)(h r_\infty+B+e(r_\infty))\). Subtracting the remote-root equation factors the latter parenthesis as \(h(r_\infty-r)\) times a unit \(1\bmod8\), even when the roots are congruent to high precision. With \(h\equiv-B/r\bmod8\), dividing the Kummer class by the curve class gives unit \(5B/z=-3B/z\bmod8\), either 3 or 7. Exact equality would put a degree-six rational branch root in the quartic and is excluded here.
- At \(s=5\), the Kummer base unit at \(\rho_\infty\) is \(-5B/z=3B/z\) mod 8, either 1 or 5. The relative correction \(A\rho_\infty/B\) has valuation one, so the multiplied correction is 3 or 7 mod 8. The product cannot be a square.
- At \(s=6\), \(J(d)/(J_6 d^6)\equiv5\bmod8\). At \(s\ge7\) it is 1 mod 8. The normalized \(g(d)/d^{27}\) is 1 in both ranges, so the curve units are respectively 3 and 7.

This exhausts quartics at unrestricted coefficient height and denominator. With #1666, the possible rational trace degrees are 5–16 if a trace exists. The degree-six argument is rational over \(\mathbb Q\), so it leaves the genuine dyadic image from #1655 intact. Selmer membership, global realization, and literal \(C\) are open. [Pinned #1669 proof](https://github.com/Samsen879/a303656/blob/bc00c5aded47e2a7a725eb4d3e1e134290fd8f19/analysis/analysis/genus16-quartic-kummer-exclusion/README.md)

## #1671 · Full zero-address conditioning and a one-density posterior bound

At every inert \(p\ge7\), \(s=9^i+25^j\) is nonzero mod \(p\), since a sum of two nonzero squares cannot vanish at an inert prime. Conditional on \(z_p=1_{x_p=0\bmod p}=1\), the factor is the constant \(1+1/p\). If \(z_p=0\), its mean is \(a_p(0)=1-1/[p(p-1)]\) independently of the label. The conditional odd valuation probability in the nonzero target classes is \(q_p=p/(p^2-1)\), by dividing the full odd-valuation mass \(1/(p+1)\) by the mass \((p-1)/p\) of the nonzero classes. The usual fixed-progression Boolean first moment gives the prefactor \(2K/3\): both even-exponent frequencies, the allowed odd mod-8 factor 2, and the mod-3 unit factor \(4/3\). The inner rectangle and actual endpoint errors are the same fixed-modulus argument as #1664. [Prachar, fixed progressions](https://onlinelibrary.wiley.com/doi/10.1002/mana.19530100103)

The full zero-address array has independent coordinates under Haar. Its product of mean factors \(A(z)\) is finite almost surely since \(\mathbb E\sum_p z_p/p=\sum_p p^{-2}\), and the negative factor deficits sum absolutely. Also \(A(z)\ge1-\sum_{n\ge7}1/[n(n-1)]=5/6\). After normalizing each factor by its conditional mean, the positive finite profiles \(V_Y\) have conditional expectation 1 and are a martingale in the full target coordinates as primes are added, for each fixed zero array. Their uniformly bounded second moments give a conditional \(L^2\) limit \(V_\infty\) with mean 1. This identifies \(G=(2K/3)A(z)V_\infty\) almost surely by the finite profiles and their limits. It yields \(\mathbb E[G\mid z]\ge5K/9\) and a uniform positive lower bound for \(\Pr(G>0\mid z)\).

For the second moments, centered shifts of distinct nonzero residues have disjoint odd-valuation events and so correlation \(O(p^{-2})\). Colliding shifts are bounded by Cauchy–Schwarz at \(O(p^{-1})\); the stated constants 4 in both bounds are valid uniformly for \(p\ge7\). At zero targets the centered factor vanishes. Expanding into supports is orthogonal on the target product space, including after conditioning on the complete zero array. For a squarefree collision modulus \(a\), the one-free-exponent estimate gives at most \(1/O(a)\), \(O(a)=\operatorname{ord}_a(9)\).

For \(O(a)\le T\) all prime factors of \(a\) divide \(\prod_{j\le T}(9^j-1)\), whose logarithm is \(O(T^2)\). The mass of the factors with \(p\le T^2\) is bounded by a power of \(\log(2T)\), and the sum of reciprocals of the remaining factors is \(O(1/\log T)\). Thus the cumulative \(4^{\omega(a)}/a\) mass is polylogarithmic, making its sum weighted by \(O(a)^{-\eta}\) convergent for every \(\eta>0\). The background prime tail is \(O(\sum_{p>Y}p^{-2})\). In the collision part use \(a=pe\), \(O(pe)\ge O(p)^\delta O(e)^{1-\delta}\) for \(0<\delta<1\). The \(e\)-sum is finite. Balancing the bound for primes of order at most \(T^\alpha\) with the large-order contribution gives \(\alpha=1/(2+\delta)\) and tail exponent \(\delta/(2+\delta)\). This proves any \(\rho<1/3\), with constants uniform in the zero array.

After small coordinates are read and \(V_Y>0\), the actual posterior density on one index pair is \(W_Y/V_Y\le D_Y/V_Y\), where \(W_Y\) is its small-prime weight. For each fixed second label, applying the density bound only to the first draw gives collision probability at most \(D_Y/(V_Y O(a))\). The second draw is then integrated against its posterior probability measure. This pays the density just once, including the trivial background since \(D_Y/V_Y\ge1\). Restoring the square \(V_Y^2\) proves
\[
\operatorname{Var}(V_\infty\mid\mathcal F_Y)\ll_\rho D_YV_YY^{-\rho}.
\]
At \(V_Y=0\) the nonnegative martingale remains zero almost surely. Conditional Cauchy–Schwarz gives the claimed upper bound on posterior zero probability. On the actual zero event, this probability converges to one, implying \(V_Y=o(D_YY^{-\rho})\). A pointwise infinitely-often lower bound \(Y^{-\beta}\) with \(\beta<\rho<1/3\) would exclude zeros because \(D_Y\) is only polylogarithmic. This lower bound is open. The theorem excludes a positive-measure zero-array-measurable event of certain extinction. It leaves open partial extinction within almost any conditioned fiber, almost-sure positivity of the profile, and the actual integer zero rate and fully projected true variance.

All four 7/19 conditional cell means and relative variances were reproduced by independent integer moment sums. All eight published finite target-count and weighted-Boolean pairs were reproduced by an inert-valuation sieve independent of the sum-of-square enumeration. [Pinned #1671 proof](https://github.com/Samsen879/a303656/blob/6fa8cb03bdbbd2322cd05eeb6b98c115b107eca2/analysis/analysis/native-local-zero-address-relative-energy/README.md)

## #1670 · Optional fixed affine residual check

Independent multiplication in the original parameter reconstructs both frozen nonconstant affine residuals and their unique negative nonintegral roots, plus the concentric constant \(-27796/225\). For general rational affine coordinates, centering and matching the first three coefficients gives the displayed residual. When the center offset vanishes, its constant is \(-4-\alpha(100\sigma-18)^2/(4M)<0\). Otherwise, in the factor controlling the slope, the three 11-adic valuations are zero, even and odd. A possible even tie would require the square residue \(9/50=7\bmod11\), which is nonsquare. The slope is thus nonzero with the claimed minimum valuation formula. In the relaxed real equality case, the linear and constant terms force \(c=d\sigma\) and \(\sigma b^2=4\), which yield \(2500\sigma^2-450\sigma-11=0\). Its positive root has negative quadratic norm, so its square root generates a quartic field with a nonreal embedding. The bundled replay also passes the supplied frozen orbit, nine positive identities, 47 negative blocks and \(e=73\). This is a fixed-chart identity classification. Moving affine coefficients and a tenth protected integer coordinate remain open. [Pinned #1670 proof](https://github.com/Samsen879/a303656/blob/3a3c2c45bce2c56bc06c65767d2a7fe9dfc915ac/analysis/analysis/h91-affine-square-residual-classification/README.md)

## Replay and retained scopes

Run **python3 -I -B check.py --full** in this directory. The bundle verifies nine source blobs and replays four byte-for-byte receipts. The original #367, #356, #693 and #765–774 scopes, #1529 asymptotic record, and #1629 effective records carry forward.
