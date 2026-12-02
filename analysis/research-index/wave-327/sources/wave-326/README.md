# A303656 independent theorem audit, Wave 326

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Release-side readback #787 was `9968ea02cb44b90dd2f93df83fca976d856d068f`. The 174-path count is the root's preceding release receipt. The mathematical edges below describe proof inputs and data provenance.

| Draft | Immutable head | Independently checked scope |
|---|---|---|
| #2526 | `9c6256023abadb4b874075004bc69ee6884b20ba` | First-cycle coefficient \(1\), universal \(9/8\), separate \(349\)-projection coefficient \(1\), and safe and physical real-window bounds using \(9/8\). |
| #2525 | `f80235311247d6516660e1efd8da9a675b10e5e4` | Arbitrary two distinct-state periodic prefixes on a finite additive group, coefficient \((1+\sqrt2)/2\), and complete same-onset arithmetic. |
| #2522 | `1290a63049479107becce46ea919f0506308a8c4` | Actual retained odd-part rank, base-power stripping and positive right-endpoint Abel repayment at the frozen onset. |
| #2524 | `0af85b722b1eac34c04fef5a048cc684b9787caf` | Zero divisors in the literal native fixed-\(U\), positive-\(R\), high-\(t\) annulus. |
| #2521 | `f66263a4b7ee8ac8e23f636e8d57935fe1df19e4` | Native center and lower interval certificate used by #2524. |

## #2526 and #2525

On each support use counting norm. With \(m,n\) the included fractions, \(r=a/b\) and \(\eta=1-mn\), the positive omitted-pair measure has mass \(\eta\) and fiber size at most \(\min(a,b,a(1-m)+b(1-n))\). Dropping the nonpositive cross term after subtracting this measure and applying Young to the first term gives the gap
\[
E(r)=\eta^2\min(1/m,r/n)+\eta\min(1,r,r(1-m)+1-n)-(1-m)/m-r(1-n)/n.
\]
The limit at \(r=0\) and the slope beyond the last breakpoint are nonpositive. At \(r=n/m\) exchange the two axes to impose \(n\le m\). The last minimum is \(\min(r,r+1-2n)\). For \(n\le 1/2\) the exact product \(mE=(m-1)(mn^2-2n+1)\) is nonpositive. For \(n>1/2\) the exact product is a convex quadratic in \(m\):
\[
(3n^2-n)m^2+(2-4n-n^2)m+2n-1 .
\]
Its endpoint values for \(m\in[n,1]\) are \((n-1)(3n^3+n^2-3n+1)\) and \((n-1)(2n-1)\). The first bracket is at least \(1/8\), as its derivative is positive from \(n=1/2\). These cases include the common boundary. When \(m+n\le1\), the other test is \(r=1\). Take \(n\le m\); subtract \((n/m-1)(1/n-2+mn)\) from the gap to obtain \((m-1)((1-2n)/m+n^2)\le0\). When \(m+n>1\), symmetry exchanges the two other breakpoints; use \(r=(1-n)/m\). For \(n\le1/2\), subtract \((n/m-r)(1/n-2+mn)\) to obtain \((m-1)(1-2n+mn^2)/m\le0\). For \(n>1/2\), the exact gap is \((1-m)((1-n)(2-mn)-1)/m\le0\). Boundary prefixes with \(m=1\) or \(n=1\) use Young directly. This proves the coefficient \(1\) for two first-cycle prefixes.

After at least one full cycle, that axis's size times squared deviation is at most \(1/8\), by \(8u(1-u)\le(1+u)^2\), with difference \((3u-1)^2\) for the fractional remainder \(u\). With \(a\le b,\ x=aD_1,\ y=aD_2\), Jensen on actual fibers gives \(aD\le rx+y+xy\). Since one of \(x,y\) is at most \(1/8\), \(D\le(9/8)(D_1+D_2)\). The 38,920 exact breakpoint checks and the 21,932 native prefix pairs are controls for the analytic proof. They leave a universal post-first-cycle coefficient \(1\) open.

A separate full-cycle CRT calculation modulo 349 gives supports of size 174, zero fiber size 174, and maximum nonzero fiber size 87. Projection fibers are uniform because the cycles map to their actual projected periods, even after a base-primary preperiod. On the exceptional zero class each row or column visits at most \(1/174\) of the opposite support. After a full cycle one density deviation has absolute value at most one, and the square inequality for the three Jensen terms puts at most \(6/174\) of their total squared energy in this exceptional class. The true-fiber ratio is at most \(15/29\), with \((9/8)(15/29)<1\). Together with the first-cycle proof this gives coefficient \(1\) on original conductors divisible by 349. The whole-window scalers use uniform \(9/8\) in the smooth and retained-prefix terms. The 349 improvement is absent from their ledger.

For #2525, with \(s=x+y\), the bound \(s+s^2/4\) suffices for \(s\le2\sqrt2-2\). For larger \(s\) in the first-cycle case, \(P*Q\) pointwise dominates \(\mu*\nu\) divided by the product of the two prefix density ratios. When that product is at most two, the cross term gives \(aD\le r\). Otherwise, use Young for the first-cycle law and set \(H=1+r+s\). The resulting upper bound is \(r+H/2-4r/H\), obtained by maximizing \(\alpha-2r/(H-\alpha)\) over \(\alpha\le H/2\), using \(H/2\ge\sqrt{2r}\). At \(s=2\sqrt2-2\) this upper bound is convex in \(r\in[0,1]\) and at most one at both ends. Its \(s\) derivative is at most one thereafter. The completed-cycle case follows from Jensen and the \(1/8\) deviation. The source's outward value \(1.207107\) exceeds \((1+\sqrt2)/2\) and the two original transient payments remain. Its 4,661 native controls replayed.

## #2522 and the physical frontier

The three \(v_2\) classes use actual retained \(d\mid q_Z\), \(d>Z\). After removing the one- and two-panel-prime odd-part exceptions, the certified period savings at ranks \(t=0,1,2\) are \((2,2,4),(4,8,16),(8,16,32)\). Each additional odd local even group exponent saves a factor of two in the LCM. Stripping a full factor supported on the axis base saves at least that base, and can remove one factor of two from the LCM comparison, so the multiplicative improvement is \(b/2\). The exception ledger uses actual prime powers. The independent Boolean-cube Möbius transform gives coefficient norms \(16384,106496,90114,8192,8191\) in the five nonempty support classes. For \(P\) a product of panel primes, partial summation on multiples of \(P\) and on odd multiples gives cumulative harmonic errors \(1/Z,4/Z,4/Z\) once weighted for the three classes. To remove nonretained powers, outside-panel odd primes preserve the class of the cofactor; panel primes use their actual first excessive power, and \(2\) contributes only to the third class. The independent replay obtains both \(M_b,T_b\) and near masses at \(8Z\); the sums \(T_b\) use the positive right-endpoint Abel pricing of the monotone directed mass lower envelope.

For every real \(X\ge 2^{2^{30}}\) all rows use the same integer denominator \(\lfloor2X\rfloor-\lfloor X\rfloor\), the original duplicate-bearing label multiset, and its two evaluations \(X-\sigma,2X-\sigma\). The frozen complete \(Q,Q_I\), full mixed tail \(1161265482257150324/10^{24}\), \(P=Z\) signed terminal and 25,820-bit AP reserve remain in the independently rerun scalers. The physical column uses the separate finite \(K_{42}<277/1000\) certificate; the safe column uses \(K_{42}<2/3\). The last row replaces the earlier same-onset frontier entry only.

| Draft | Strict safe cap | Strict cap using the physical moment |
|---|---:|---:|
| #2519, Wave 325 input | 16.5706945246989643% | 16.5674827524350612% |
| #2522 | 16.2771122972403193% | 16.2739005249764162% |
| #2525 | 14.6628532315616190% | 14.6596414592977160% |
| #2526 | 14.2057755979009377% | 14.2025638256370346% |

## #2524 and literal #2521 dependency

Reconstruct the original \(g=3^{22610},H=3^{34884},N_0=(H^2+1)/2\), exact \(t=gk\), and \(dt=S=gN_0\). The center uses the #2521 wheel and the same fixed \(U\) of tag 1694572635. Set \(\ell=K+2^{5500}+1,\ u=K+2^{7627}\), \(c=\lfloor(\ell+u)/2\rfloor\), \(T=u-c\). Exact checks give \(F(-c)\equiv0\pmod{N_0}\) and \(\sum |F_j|T^j<\ell\). Thus every \(k\mid N_0\) in \([\ell,u]\) forces the integer \(F(k-c)=0\). The primitive quartic evaluates to residues \(5,1,6,1,2,4,2\) modulo 7. The separate rational long-division Sturm sequence has variations \(1,1\) at the two half-integer boundaries. Both routes give zero roots of the required kind. The strict bound in the five-dimensional scaled lattice is \(20^5(N_0T^{10})^2<\ell^{10}\). It gives the stated LLL existence bound, and the initial integer swap potential \(N_0^8T^{20}\) gives the certified iteration cap. Neither lattice discovery nor enumeration of \(2^{7627}\) offsets is needed to verify the exhibited polynomial.

Independently checked geometry includes the same signed \(R>0,L<0\) branch, the 43,465-bit interior arc, and the stable nearest-integer quotient lower bound of 37,371 bits. The two contiguous integer ranges now close \([K,K+2^{7627}]\) in this branch. #2521 supplied the closed lower interval \([K,K+2^{5500}]\) and its up-to-four candidate bound was for the larger interval. This gives no result outside the specified component or new seven-row point. All seven entries of the local optional annulus ZIP matched the immutable #2524 file bytes. The portable basis is those Git blobs, with the ZIP hash recorded separately.

## Replay and index

Run `python3 -IB verify_bundle.py` to verify the manifest, immutable content pins, historic index preservation and receipts. Use `--run` to replay the three full physical drivers and both annulus methods, the #2521 control, native prefix controls and the separate independent arithmetic. Use `--run-fast` for the same check with scalar-only window drivers. The independent code is `independent.py`. The package carries observed source receipts and the reconstructed rank, Sturm and fiber controls. The historic priority entries #356, #367, #693 and #765–774 retain their existing scope.
