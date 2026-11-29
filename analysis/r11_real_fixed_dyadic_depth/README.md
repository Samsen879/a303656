# Fixed dyadic depth for real unweighted two-square label counts

For either base pair (A,B)=(3,5) or (7,13), T_X(n) is the genuine two-square indicator sum over nonnegative exponent labels A^c+B^d. Coincident label values remain distinct exponent pairs. Let P_q be conditional expectation with actual fibre sizes under uniform X<n<=2X, and L=log X. Put M_j=prod_{p<=j,p=3 mod4}p^j. Then for every fixed j>=3,
```
L^-3 * ( ||(I-P_{8 M_j})T_X||² - ||(I-P_{2^j M_j})T_X||² ) -> 0.
```
The norms are over actual integers, not a Haar surrogate. This also holds in every fixed residue slice mod 216 and uniformly when the indicator is replaced by any of the truncations of [#215](https://github.com/Samsen879/a303656/pull/215). Taking X first and j second in the true residual variance problem therefore needs only mod 8 on the two-primary axis. The residual odd-modulus variance problem remains open.

## Explicit real-window bridge

Let g=g_X be any nonnegative function dominated by the two-square indicator, and form T_g with the same labels. For any odd M let M* be its largest divisor coprime to B, D=ord_{M*}(B) (order 1 at modulus 1), and t be the preperiod length of B-powers mod M. Set kappa=2+v2(D), q0=2^kappa M, q=2^h M and Dq=lcm(D,2^(h-2)). For h>=kappa, q<=X/2 and at least t initial indices present, the supremum over actual fibres of the normalized projection difference is
```
||(P_q-P_q0)T_g||_infinity / L^(3/2)
  <<_{A,B} (1+t)/sqrt(L) + sqrt(L)*q/X + q0*Dq/L .
```

For proof write lambda_q(r)=q/X times the sum of g over X<u<=2X in residue r. Truncate each exponent at powers <=2X and shift the window for each label s; the endpoints move by at most 2s/q+2 positions in a fibre. The sum of those label heights is O(XL) by geometric series, with O(L²) labels. Actual fibre sizes X/q+O(1) add O(L²q/X). Hence the actual P_q sum differs from sum lambda_q(r-s) by O(L+L²q/X), uniformly. Deleting the first t B-powers adds O(tL); this applies at the coarser modulus too.

Since v2(B-1)=2 for both specified second bases, the order of B modulo 2^h is 2^(h-2), and its powers exhaust 1 mod 4 units. Among the eventual B-powers, fixing B^d mod M fixes d mod D. As d ranges over a full period Dq, the remaining dyadic unit lifts are uniformly distributed above each fixed class mod q0. Thus convolution by the full second-axis period law nu_q of B^d takes lambda_q exactly to the lift of nu_q0*lambda_q0; the latter equality follows by averaging lambda_q on its dyadic lifts. This does not replace the first-axis label sequence, which remains exact.

Replacing the finite second-axis progression by its period mean changes each class multiplicity by at most one. By nonnegativity the absolute difference per first-axis label is bounded by Dq times the supremum of nu_q*lambda_q: the sum over a whole period is Dq times that convolution. The one-point Landau bound for the actual two-square indicator gives the latter supremum at most O(q0/sqrt(L)). Add the O(L) first-axis labels and the previous endpoint errors, then divide by L^(3/2).

For inert-only M, both second bases are units, t=0, and v2(D)<=1 since each inert p−1 has only one factor of 2. Thus q0 divides 8M. Nested orthogonal projection gives the claimed variance identity; the sup-norm difference on any fixed slice also tends to zero for fixed j. For slicing, 216 divides 8M_j for j>=3 so both projections are the actual conditional projections restricted to the slice. The same error shows a moving sufficient range 2^h M²=o(log X) for inert M.

## Real cross-base control, not just equal dyadic marginals

With K the Landau–Ramanujan constant normalize V_{A,B}=sqrt(L)*T_X/(K L²/(log A log B)), and write Delta=V_{3,5}-V_{7,13}. For h>=1 with 2^h=o(L), the pure dyadic projection of Delta tends to zero in supremum. Indeed the bridge with M=1 reduces to mod 4 (and projects down when h=1). Complete A-parity gives equal label mass on the two even residues mod 4 for both base pairs; the real relation b(2u)=b(u) and the Landau asymptotic give equal normalized mass on even and odd fibres.

But the projection onto mod 3*2^h has limiting lower L² norm at least 1/sqrt(6). Define beta_r = 3 sqrt(L)/(K X) times the count of actual two-square u in X<u<=2X of residue r mod 3. Since b(u)=1_{9|u} b(u/9) when 3|u, beta_0->1/3 and sum beta_r->3. Up to O(L) transient labels, the 3/5 label is equally often 1 or 2 mod 3; the 7/13 label is always 2 mod 3. The real shift-window estimate at q=3 therefore gives (P_3 Delta)(2)-(P_3 Delta)(1)=(beta_1+beta_2)/2-beta_0+o(1)->1. Test against 1_{n=2 mod3}-1_{n=1 mod3}, whose squared norm tends to 2/3 and inner product to 1/3. Projection nesting and Cauchy–Schwarz give the lower bound. This check rules out a real cross-base shortcut; it does not assert actual unweighted pair-correlation cancellation.

Run `python3 verify.py` with assertions enabled. It checks complete-order lifts, an example failure of one fewer dyadic bit, and actual integer indicator counts modulo 3. The asymptotic uses the classical one-point Landau–Ramanujan theorem, not a simulated fit.
