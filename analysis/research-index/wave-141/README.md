# A303656 independent audit · Wave 141

## #1678 · Sextic exclusion verified with a near-norm sign correction

The exclusion of all rational reduced sextics survives. The pinned proof omits a minus sign in the cubic near norm. Correcting it makes the near norm alone exclude every surviving two-cluster type. The far norm computations still apply, and the supplied false positive fails **both** corrected norm gates.

### Full branch support

The two old infinities form a conjugate hyperelliptic pair, and the branch point at \(d=0\) is the reduced-divisor basepoint. The remaining branch factors have rational degrees 6 and 27, verified in the pinned factorization control. Thus the only sextic with any branch point is the full factor \(J\), which gives the known rational two-torsion class. Its descent value on the \(g\) component is \(J(d)/J(0)\), whereas the specified target is \(-F_0/d\), equivalent there to \(-F_0 d\). On the mod-11 cubic \(d^3+2d+2\) both are units. Independent enumeration of all squares in the 1331-element field gives a square for the former and a nonsquare for the target. This branch case uses the legitimate \(g\)-component evaluation of the torsion class.

### Nonbranch support and simple roots

The literal target condition for even degree uses \(K(d)=-F_0d q(d)/q(0)\). Primitive degree-six \(q\) is a unit in both unramified \(g\)-components of residue degrees 8 and 19. Hence \(c=v_2(q(0))\) is even. Divide \(q\) by the odd part of \(q(0)\), so \(q(0)=2^c\). The complete mod-8 enumeration uses inverse Frobenius and the Artin–Schreier trace test. It gives no candidates for \(c=0\). For each of \(c=2\) and even \(c\ge4\), it gives 112 candidates, of which 96 have a simple-root obstruction and 16 reduce to \(d^3\).

For the lowest odd term of degree one, \(M=3,7\bmod8\). At \(c=2\), \(q(\rho_0)\equiv8\bmod16\) at \(\rho_0=12\bmod32\), so the Kummer valuation is odd. At \(c\ge4\) the simple root \(d_*=2^c r\) has \(r=-1/M=1,5\bmod8\). The curve condition instead requires \(r=7\) at \(c=4\) and \(r=3\) at \(c\ge6\), from respective units \(1,5\) for \(F(d_*)/4\).

For the highest odd term of degree five, \(B=3,7\bmod8\) and \(A=2^s h\) with \(h\) odd and \(s\ge2\). The reciprocal root construction gives exactly one simple coordinate of valuation \(-s\), with \(r=2^s d_*=-B/h\bmod8\). The degree-four coefficient is even, so all lower corrections vanish modulo 8 in this equation. This coordinate must have an actual \(\mathbb Q_2\) ordinate. At \(s=2\), the curve forces \(r=7\) while the Kummer test at the far branch forces \(h=1\). At \(s=3\) the curve value has odd valuation. At \(s=4\) the quotient by the actual root difference gives Kummer-to-curve square class \(-3B\), either 3 or 7 mod 8. Equality of the root coordinates would contradict nonbranch support. At \(s=5\) the far Kummer unit \(3(B-2h)\) is 3 mod 4. At 6 and at least 7 the normalized curve units are 3 and 7 respectively.

### Two cubic groups and the missing sign

For the remaining types the coefficients at degrees \(1,2,4,5,6\) are multiples of 4. Both \(q(d)\) and \(Q(w)=w^6q(1/w)\) have an integral Hensel factorization \(UH\), with \(U\bmod2=x^3\) a monic cubic and \(H\bmod2=1\). The two cubic factors describe the near and far groups. Norms are products over roots with multiplicities, so actual ordinates force these products to be squares even for nonsplit groups.

At the near branch write \(\ell(d)=F(d)/(d-\rho_0)\). With a monic cubic \(U\), the curve norm is
\[
\operatorname{Nm}_{U}(-dF)=-U(0)U(\rho_0)\operatorname{Nm}_{U}(\ell).
\]
The sign follows from the three factors \(-\xi(\xi-\rho_0)\). The two polynomial product signs cancel each other, leaving the product of the three minus signs from the equation. Since \(-F_0\rho_0=\rho_0^2\ell(0)\), dividing by \(K(\rho_0)\) gives square class
\[
-\ell(0)\operatorname{Nm}_{U}(\ell)H(0)/H(\rho_0).
\]
The pinned text and its checker omit this leading minus. At \(c=2\), the direct branch test \(1+3M=1\bmod8\) must also hold.

For the far coordinate use \(w=1/d,\ Y=yw^{17}\). Then \(Y^2=-w^{33}F(1/w)=-(w-\alpha)\ell_\infty(w)\) with \(\alpha=1/\rho_\infty\). The target is equivalent to \(-F_0 w Q(w)/2^c\) because its ratio with the transformed original target is the square \(w^8\). Here the cubic curve norm has sign **plus** after multiplying the three factors \(-(w-\alpha)\). Since \((-F_0\alpha)/64=5\bmod8\) and \(H(\alpha)=H(0)\bmod8\), the squared-class test is \(5\operatorname{Nm}_{U}(\ell_\infty)/H(0)\bmod8\). The independent tests lift the two branch roots to 25 bits and verify the reciprocal normalization.

| \(c\) | Candidates after the simple-root tests | After the direct \(c=2\) near branch test, if applicable | Corrected (near, far) norm-unit counts | Survive corrected near norm |
|---:|---:|---:|---|---:|
| 0 | 0 | 0 | none | 0 |
| 2 | 16 | 8 | \((3,3)\) appears 4 times, \((7,7)\) appears 4 times | 0 |
| even \(\ge4\) | 16 | 16 | \((3,3)\) appears 8 times, \((7,7)\) appears 8 times | 0 |

The independent program uses exhaustive Hensel factor corrections mod 8 and computes cubic norms as determinants of multiplication. The cited polynomial \(1024+3d^3+80d^6\) still passes both \(g\)-component tests and both direct branch evaluations. Its corrected norm units are \((7,7)\), so it fails the near norm already. It illustrates the need for genuine divisor support. It cannot illustrate passing the corrected near norm and failing only the far norm.

With #1675, rational trace degrees 0–6 are excluded and 7–16 remain if a trace exists. The unrestricted local preimage separately replayed from #1655 with residual depths \(11,16,26,\ge40\) and the matching divisor checksum. Global realization, Selmer membership and literal \(C\) remain open. [Pinned #1678 proof](https://github.com/Samsen879/a303656/blob/55658e0e597a25e28495985e889e1747033a86e2/analysis/analysis/genus16-sextic-kummer-exclusion/README.md)

## #1676 · Unweighted new-order tail and almost-sure infinite readership

Fix an active step and a witness \((A,\ell,k)\) whose exact \(\ell^k\) divides the new order while the old own-axis moduli read at most \(\ell^{k-1}\). Given the other axis and the old own-axis addresses and the new order modulo division by \(\ell\), the \(\ell\) lifts retain equal weights. Fixing the other axis makes the entire old posterior density insensitive to that digit. Their exponentiated residues are distinct, yielding the posterior atom bound \(1/\ell\). At least \(1-1/\ell\) of the labels are in different target residues, giving the positive ratio bound even when higher digits can matter. This argument does not pay a factor depending on the previous mass.

The first-digit term is at most a constant times \(1/(p\ell)\). Each witness can be used at most once per axis, because this active step itself adds it to old orders. Since the orders are odd, \(p\ge2\ell^k+1\). For \(\ell^k\le Y\), the tail bound follows by summing at most \(\log Y/\log\ell\) copies of \(1/(\ell Y)\) and using \(\sum_\ell1/(\ell\log\ell)<\infty\) over primes. For each \(\ell\le Y\), the powers above \(Y\) give a geometric tail \(O(1/(\ell Y))\). The \(\ell>Y\) terms cost \(O(1/Y)\). This verifies the uniform pathwise unweighted \(O(\log(2Y)/Y)\) bound. Summable deep variance from #1674 and the predictable selection of new-order steps give square-summable realized increments and convergence of the selected martingale differences. Each selected ratio on a live history is positive, so the Taylor remainder of the log is summable. This remains a subseries result.

For an inert prime \(\ell\ge7\), \(\Phi_\ell(9)\equiv3\bmod4\) has an inert prime divisor \(p_\ell\). It is distinct from \(\ell\), since a self-divisor would require \(9=1\bmod\ell\), and it has order exactly \(\ell\). The other exceptional possibility \(p_\ell\mid9-1\) is impossible for an odd prime. Hence \(p_\ell>\ell\), and distinct \(\ell\) have distinct \(p_\ell\). The directed increasing graph has in- and out-degree at most one, so alternating edges along each path gives two matchings. Within each matching, the events \(z_\ell=1,\ z_{p_\ell}=0\) are independent. At least one matching has divergent probability sum because the inert prime reciprocal sum diverges and \(1-1/p_\ell\) is bounded below. For a successful edge, \(\ell\) itself is inactive, and lifting at any other prime can only introduce that other prime as a new factor. The earliest active \(\ell\)-reader on axis 9 therefore has a fresh digit. A single step accounts for only finitely many such edges. This proves infinitely many structurally fresh active steps almost surely over the zero arrays. If the process previously absorbed at zero, this structural assertion does not revive it. [Dirichlet's prime-progression argument](https://arxiv.org/abs/0808.1408)

The separate small-order tail holds for either fixed axis by the same argument. In \([T,2T]\), order at most a constant times \(\sqrt T/(\log T)^\gamma\) means divisibility into a product with logarithm \(O(T/(\log T)^{2\gamma})\). Each such prime costs \(\gg\log T\) in the product. This gives the stated \(O_\gamma((\log Y)^{-2\gamma})\) bound both for unweighted \(T_p\) and for the probability union bound on first extinction there. The reused-order, large-order region remains uncontrolled. Neither local almost-sure positivity nor true integer zero density follows.

The independent CRT cycles match all four posterior atom and collision controls for 31 and 151. They separately verify that no smaller active-model prime could have read \(5^2\) before 151. Three concrete inert edges are \(7\to547,\ 11\to23,\ 19\to2851\), verified by exact orders. [Pinned #1676 proof](https://github.com/Samsen879/a303656/blob/705f755ab47cde801982397edd530ca7cda11789/analysis/analysis/native-even-profile-new-order-tail/README.md)

## #1677 · Optional near-root denominator check

Clearing denominators gives the asserted \(a\mid4v^2D^4+u^2P^2\) at an integer residual root. The inert veto follows since \(p\nmid2vD\) makes one square nonzero modulo \(p\). At \(|a|\ge8v^2D^4\), divisibility by \(a\) and positivity give \(u^2P^2\ge |a|/2\), proving the stated bound for \(\Delta\) and the fixed-denominator integer-root exponent \(5/2\). The bundled local replay gives the residues \(10,24,11\bmod31\) and passes the inherited nine positive identities, 47 negative blocks and \(e=73\). The brief check covers the denominator mechanism and pinned controls. Newly introduced determinant primes and a tenth protected integer witness remain open. [Pinned #1677 proof](https://github.com/Samsen879/a303656/blob/75274e3892df80d1e2def728f31b014f34fad5df/analysis/analysis/h91-near-root-integrality-denominator/README.md)

## Replay and retained records

Run **python3 -I -B check.py --full** here. The pinned #1678 replay is preserved byte-for-byte as historical source evidence. The independent replay implements the corrected sign. The original #367, #356, #693 and #765–774 scopes, #1529 asymptotic record and #1629 effective caps carry forward.
