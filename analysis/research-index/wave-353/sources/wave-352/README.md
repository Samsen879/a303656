# A303656 independent theorem index, Wave 352

| Draft | Immutable head | Verified scope |
| --- | --- | --- |
| #2800 | `27c937566034284bffa652f5e557b0f19eab4a38` | Exact signed common-base norm lookup and its deterministic work bound |
| #2801 | `c12cc329815f1f8e89dd8158813fb521c175497e` | Lean rank-two bijection with full parity, negative determinant and exact physical cuts |
| #2802 | `e4c61bab55977dc17265de6605c2e5bc82a7168a` | Canonical diagonal asymptotic and upper bound for exactly two equal numerical shifts |

Frozen main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The #787 predecessor has head `cacb5109dd1793f35f957f5b64000adbde0c5704`, root tree `d7c0c6aaf5082d70eb9e922a355e99fcb1a9e2fd` and 78-path Wave 351 subtree `fc9b00913ea8554871be55c0b4f045d806a47e89`. Six predecessor files were read back by exact Git blob. Priority chains #367, #356, #693 and #765–774 and the explicit-onset frontier are preserved. #2803–05 are outside this delta. [Source pins](indices/immutable-pins.json) · [Dependency graph](index/followup-dependencies-352.json) · [Explicit-onset frontier](index/best-onsets.md)

## #2800. Project the common base first

Use the sorted, distinct numerical shifts \(s<u<t\), keeping the original input order and labels as separate occurrences. With \(D_1=gw\), primitive signed \(w\), and \(\det(w,q)=1\), put \(A=\|w\|^2\) and \(C=w\cdot q\). The map \(Z\mapsto(X,Y)=(w\cdot Z,\det(w,Z))\) gives \(X^2+Y^2=A\|Z\|^2\). Its image class is \(X\equiv CY\bmod A\), with inverse \(((X-CY)/A)w+Yq\). The first norm gap fixes \(u_0=w\cdot V\). Since \(C^2\equiv-1\bmod A\), the base ordinate is \(\rho=\det(w,V)\equiv-Cu_0\bmod A\), trivial when \(A=1\). The integer base bounds are \(K_-=\max(0,\lfloor L\rfloor-t+1)\) and \(K_+=\lfloor U\rfloor-t\), so signed integer square roots of \(AK_\pm-u_0^2\) give the exact progression cut, including the possible zero atom.

At an admitted base, the third norm is \(k+h_2\), \(k=\|V\|^2\), \(h_2=t-s\). The projected third vector is on the circle of norm \(A(k+h_2)\) in the same fixed lattice. Looking up canonical norm rows enumerates precisely the allowed lattice points after the third wedge. Recover \(b=Y-\rho\) and \(a=(X-u_0-Cb)/A\). The two lattice conditions make \(a\) integral and give the full old parity identity \(h_2-\|D_2\|^2-2au_0=2b(V\cdot q)\) for either sign. Replacing \(q\) by \(q+\ell w\) changes \(C\) by \(\ell A\) and \(a\) by \(-\ell b\), preserving the physical tuple and \(b\). The lookup proof uses the supplied complete canonical norm row, as provided by either built-in replay path.

For \(T^2=\lfloor U\rfloor-s\) and \(\|w\|\asymp T\), progression spacing \(A\) leaves \(O(1+T/\|w\|)=O(1)\) bases per pivot. There are \(O(T^2)\) primitive pivots and \(O(1)\) eligible \(g\) per pivot from \(\|gw\|\le2T\). Each third-norm row has \(O_\epsilon(T^\epsilon)\) candidates by the two-square divisor bound. This gives \(O_\epsilon(T^{2+\epsilon})\) deterministic work with the \(O(T^2)\)-entry direct-address table, or \(O_\epsilon(T^{1+\epsilon})\) work for one table-free large-pivot query. These are enumeration bounds. A bulk asymptotic and short-interval discrepancy remain open.

The independent check compared 60 signed-sector panels. At \(n=102\), the shifts \(2,28,86\) yield one base ordinate and two third-norm candidates in the specified pivot. Of the 24 signed points of norm 3400, exactly 12 belong to the fixed pivot lattice. The point \((30,-50)\) fails its congruence. Both labels of shift 28 and the exact endpoints passed the published replay. [Proof and interfaces](sources/2800/PROOF.md) · [Immutable native output](sources/2800/ROOT_REPLAY.txt)

## #2801. Full parity in the Lean pivot chart

For \(D_2=aw+bq\), the two coordinates are \(\det(D_2,q)\) and \(\det(w,D_2)\). Hence the determinant of the two differences is \(gb\). The first gap guards \(g\mid h_1\) and even \(h_1/g-gA\), fixing \(u_0\). The second right-hand numerator is
\[
N=h_2-Aa^2-(2u_0+2bC)a-b^2\|q\|^2 .
\]
An integral base exists uniquely exactly when \(2|b|\mid N\) at \(b\ne0\). Unimodularity then recovers the base from dot coordinates \(u_0,N/(2b)\), preserving the sign of the denominator. The encoder and decoder apply the three wedges and the integer offsets of the rational half-open cut. The reduced modulus \(|b|\) is a necessary first filter.

The signed native control has \(b=-2\). The parameter \(a=1\) gives \(N=4\) and quotient \(-1\), while the reduced root \(a=0\) gives \(N=2\) and fails modulus four. Both shift-28 labels give the endpoint atom, which disappears at the open cut. Cold Lean 4.28.0 passed all 53 declaration checks. Separate direct-box arithmetic checked 6,720 signed panels. The three files named in the upstream `REUSED-2794.sha256` are the #2794 mathematical antecedent as packaged in #2798. Their exact bytes were checked against the #2798 pin. [Lean replay](receipts/2801-lean.txt) · [Reused module pins](indices/reused-2798.json)

## #2802. Repeat-shift contributions

For \(I=(L,U]\) on the integers, \(W=U-L\), and \(N\) eligible exponent labels, the two contributions are
\[
 E_3\sim \kappa_3 WN(\log U)^3,\qquad
 E_{21}\ll WN^2\log(2U),\qquad
 \kappa_3=(\pi/4)^4\mathcal H(1)/48 .
\]
Both are \(O(1/\log U)\) relative to \(WN^3\) in the two ordinary windows. Multiplicity here is by numerical shift with every exponent label retained. The factor 3 counts placements of the singleton, with the two choices of repeated side treated separately. The proof leaves the all-distinct third-moment contribution open.

For \(k>0\), \(f=1*\chi_4\) gives \(2r(k)=f(k)+1_{\{k\text{ a square or twice a square}\}}\), using the eight generic signed images and the four axis or diagonal images. Those positive boundary sets are disjoint and contribute \(O_\epsilon(Y^{1/2+\epsilon})\) in the cubic substitution. The separate \(k=0\) atom remains. Pointwise cubing \(f\) gives the local series \(1/(1-x)\) at 2, \((1+4x+x^2)/(1-x)^4\) at split primes and \(1/(1-x^2)\) at inert primes. Factoring out \(\zeta^4L(\chi_4)^4\) leaves the absolutely convergent positive-at-one product from the pinned proof. Partitioning the signed fourfold divisor sum by its largest factor bounds it by \(O(z^{3/4}\log^2(2z))\). The other three factors have product at most \(z^{3/4}\) and the largest variable has bounded character partial sums. Convolution with the absolutely weighted coefficients of \(\mathcal H\) preserves that bound. Splitting \(f^3=d_4*((\chi_4d_4)*H)\) at \(Z=(\log Y)^{16}\) gives the leading \(Y(\log Y)^3/6\) times \(L(1,\chi_4)^4\mathcal H(1)\) and a lower-order error. The orbit factor \(1/8\) accounts for the denominator \(48\).

The exact length available to a shift \(s\) is \((U-s+1)_+-(L-s+1)_+\). Replacing \(\log Y\) by \(\log U\) in each cumulative endpoint costs \(O(U(\log U)^2)\) in the main term uniformly, from \(Y\log(U/Y)\ll U\). For collided labels \(c<c'\) one has \(d>d'\). The common equality forces \(c=v_3(5^{d-d'}-1)\) and \(d'=v_5(3^{c'-c}-1)\). The relevant initial valuations are \(v_3(25-1)=v_5(81-1)=1\); odd \(d-d'\) and \(4\nmid c'-c\) give their respective zero cases. With \(J=1+\log\log(3U)\), the valuation bounds put \(c,d'=O(J)\) and there are \(O((\log U)J^2)\) collided ordered label pairs. Hence \(\max M_s=O(J)\) and \(\sum M_s^j=N+O_j((\log U)J^j)\). The geometric sum of the shifts of the eligible labels is \(O(U\log U)\). These relations give \(\sum M_s^3D_I(s)\sim WN\).

### Corrected Henriot input for the mixed bound

Use the upper-bound **New Theorem 5** on page 377 of the 2014 erratum, together with its definitions (0.1)–(0.2). With scale \(x=y=U\) and \(1\le h\le U\), take \(Q_1(z)=z-U\) and \(Q_2(z)=z-U+h\). The individual polynomials are primitive, monic and distinct, \(g=2\), the product has discriminant \(h^2\) and coefficient norm \(O(U^2)\), and the leading coefficient is 1. For fixed \(\alpha=1/2,\delta=1/4\) the two scale inequalities hold uniformly for all sufficiently large \(U\). The nonnegative weights \(F(a,b)=f(a)^2f(b)\) and its swap belong to \(M_2(A,B,\epsilon)\) for every fixed sufficiently small \(\epsilon>0\). When \(\gcd(a_1a_2,b_1b_2)=1\), tuple multiplicativity factors out \(F(b_1,b_2)\). The remaining \(F(a_1,a_2)\) is bounded by \(4^{\Omega(a_1a_2)}\) and by \(B_\epsilon(a_1a_2)^\epsilon\). The corrected argument uses coprimality of the full products. Factors with \(p\le g\) are outside the sieve product, including \(p=2\) when \(h\) is odd and the two linears cover both parity classes. New Theorem 6 would require a strictly positive lower weight on every tuple, which fails at \(f(3)=0\). [Henriot’s primary erratum, pp. 375–377](https://doi.org/10.1017/S0305004114000280) · [Original notation and \(M_2\) definition](https://arxiv.org/abs/1102.1643)

For the local exponents \(i,j\), the corrected density uses modulus \(p^{\max(i,j)+1}\) when \(\max(i,j)>0\), since the denominator uses the radical-enlarged moduli. At \(i>0,j=0\), the condition requires \(p^i\mid k\) and \(p\nmid k+h\); the roles reverse for \(j>0,i=0\). Thus a singleton exponent is allowed exactly when \(p\nmid h\). At \(i,j>0\), compatibility is \(p^{\min(i,j)}\mid h\). In each allowed case the density is \(p^{-\max(i,j)}\), and the constant term is one. These conditions explain why an ordinary divisibility count may be used as an upper bound even at bad primes, while an exact local formula needs the erratum’s cross-coordinate condition.

The nonnegative theorem sum is bounded by its full product over \(p\le U\). At a good odd prime, the local divisor sum is \(1+(f(p)^2+f(p))/p+O(p^{-2})\), and the two-root sieve factor \(1-2/p\) leaves first-order coefficient \(4\) at split primes and \(-2\) at inert primes. Thus the good reference product has logarithm \(\sum_{p\le U,\ p>2}(1+3\chi_4(p))/p+O(1)=\log\log U+O(1)\). At \(p\mid h\), the \(2e+1\) pairs at maximum \(e\) give an upper bound \(1+C_0/p\) from \((e+1)^3p^{-e}\) per pair. Relative to the good reference product, replacing a bad odd prime costs at most \(1+C/p\); the \(p=2\) contribution is uniformly bounded. This proves the upper bound \(U\log(2U)\prod_{p\mid h}(1+C/p)\) for both orientations. In a physical window \(k=n-\max(s,t)\); the \(k=0\) atom contributes \(r(h)\) or \(r(h)^2\) separately. [Pinned analytic proof](sources/2802/PROOF.md)

It remains to average the gap factor over the actual labels. With \(P=\log(3U)\), factors from primes above \(P\) are bounded since their reciprocal sum is at most \(\log U/(P\log P)\). Expand the small-prime part over squarefree \(d\), and put \(q=d/3^{v_3(d)}\). Fixing the second label and the first exponent of 5 leaves at most one first exponent of 3 class modulo \(\operatorname{ord}_q(3)\). Summing \(\#\text{available}/\operatorname{ord}_q(3)+1\) over the fixed choices gives the normalized bound \(1/\operatorname{ord}_q(3)+O(1/\log U)\). Its summed error is \(O((\log\log(3U))^C/\log U)\). For order at most \(V\), the cofactor \(q\) divides \(\prod_{j\le V}(3^j-1)\), of log-size \(O(V^2)\). Splitting its primes at \((V+1)^2\) bounds the weighted reciprocal sum by \(O_C((\log(2V))^C)\). Dyadic division by the actual order makes this envelope summable. Excess collided multiplicities cost \(O_C(N\log U\, J^{C+2})=o(N^2)\) using the uniform gap product \(O_C(J^C)\). This justifies the \(E_{21}\) bound with the exact repeated-side multiplicity and both physical endpoints.

The separate replay checked 400 exact corrected congruence densities, all diagonal Euler-factor types, collision valuations and both original cuts. The native \(n=52\) zero atom contributes 12 and 6 in its two orientations. [Independent controls](receipts/independent.txt) · [Pinned upstream output](sources/2802/ROOT_REPLAY.txt)

## Offline verification

```sh
python3 -IB verify_bundle.py --run
python3 -IB verify_bundle.py --run --lean /path/to/lean-4.28.0/bin/lean
```

The bundle carries the Wave 351 local seal as parent. Only the theorem audit, scope and compact replays are included. GitHub was read only.
