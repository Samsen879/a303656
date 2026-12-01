# A direct Boolean lower bound for moving native shifts

**The P1 theorem holds for fixed \(M\), with a correction to the sieve cutoff.** The level \(D=x^{0.505}\) cannot support Ambrose’s lower sieve at \(z=x+1\), where \(s=\log D/\log z<1\). Use \(z=\sqrt{x}+1\). Since \(m-h\equiv1\bmod4\), the absence of inert primes below \(z\) excludes **all** inert primes from \(m-h\). This gives \(\gg H/\log x\) distinct targets and applies in both specified native odd slices.

### Analytic audit

Fix \(C,c_0,\rho,M\) as in the request, with \(0<\rho<1/2\) and \(M\) independent of \(x\). Write \(f(n)=1\) if every prime factor of \(n\) is \(1\bmod4\) and at most \(x^\eta\), and \(f(n)=0\) otherwise. Choose \(\eta>0\) small enough that \(1/2-2\eta>\rho\) and that \(2\eta\) is permitted in GS Theorem 1.9 for some fixed \(\delta>0\) with \(0.505<20/39-\delta\).

**Input mass.** On every stipulated \(I_0\), \(\sum_{m\in I_0}f(m)\gg H/\sqrt{\log x}\). Here are explicit choices for the factor construction. Take \(k>2/\eta\), put \(\beta=1/k\) and \(\tau=1/(20k^2)\), and choose \(k-1\) split primes in \([x^{\beta-\tau},x^\beta]\). Choose \(v\le x^{\beta/10}\) squarefree with only split prime factors at most \(x^\gamma\), for a sufficiently small fixed \(\gamma<\beta/10\). Their reciprocal mass is \(\gg\sqrt{\log x}\). Indeed, the Euler product before the size restriction has that order, and under its normalized weights the mean of \(\log v\) is \(O(\gamma\log x)\), so the size restriction retains at least half. For each such choice, put the last split prime in \(I_0/(v p_1\cdots p_{k-1})\). Its endpoints are between \(c_0x^{0.9\beta}\) and \(x^{1.05\beta}\), and its relative length is \(\gg(\log x)^{-C}\). Prime Siegel–Walfisz gives \(\gg H/(v p_1\cdots p_{k-1}\log x)\) choices. Each prime band has reciprocal mass bounded below by a positive constant. Unique factorization recovers \(v\) as the entire \(x^\gamma\)-smooth part, so each \(m\) is counted at most \(k!\) times.

**Progressions and exceptional characters.** For squarefree moduli \(q\) made of inert primes coprime to \(Mh\), apply GS to \(f\chi\), where \(\chi\bmod M\). This is \(1\)-bounded and completely multiplicative, hence in the GS class \(\mathcal C\). At each endpoint \(T\asymp x\), use allowed smoothness \(T^{2\eta}\) while retaining the same literal cutoff \(x^\eta\) in \(f\). Use Theorem 1.6 on dyadic blocks up to \(Q\le x^{1/2-2\eta}\), and Theorem 1.9 above that through \(D\). The latter sees the single residue \(h\bmod q\) with \(h\le x^\rho\ll Q\). Orthogonality imposes \(a\bmod M\) outside the GS estimate. [Granville–Shao v2, Proposition 1.5, Theorems 1.6 and 1.9](https://arxiv.org/pdf/1703.06865v2)

The two exceptional-character points check out as follows.

- A primitive exceptional character of conductor \(r>(\log x)^L\) contributes in aggregate over its inducing moduli at most \(O(x\log x/\varphi(r))\). This uses \(\varphi(rj)\ge\varphi(r)\varphi(j)\). The exceptional sets have polylogarithmic size, so \(L\) can be chosen to absorb them into any required log saving, including the dyadic summation.
- For \(r\le(\log x)^L\), an inducing character modulo \(q\) agrees with its primitive character on the support of \(f\), since \((n,q)=1\) there. For the combined twist modulo \(Mr\), discard \(P^+(n)\le \exp(\sqrt{\log x})\) by Rankin’s bound, with error \(O_A(x/\log^A x)\) for every fixed \(A\). Write each remaining \(n=vP\) using its uniquely determined largest prime **value** \(P\); the range starts at \(P\ge P^+(v)\), which handles ties. On this interval the twist summed over split primes has zero mean unless the combined primitive character is \(1\) or \(\chi_4\). Prime Siegel–Walfisz gives arbitrary log saving uniformly, and summing over \(v\) costs at most \(O(\log x)\). Because \((M,q)=1\), a nontrivial component from \(q\) cannot cancel at the primes of its conductor against a character from \(M\). Thus only the principal character from \(q\) survives, for the two \(M\)-characters induced by \(1,\chi_4\).

There is one detail about the exceptional sets worth making explicit. One cannot insert the principal character into an arbitrary set furnished by the bare theorem statement. Use the sets from Proposition 1.5 as in the proofs in §§6.2 and 7.1. The estimate at modulus \(1\) forces that set to include the principal character for each of the two surviving twists, since their prefix sums are \(\gg T/\sqrt{\log x}\) by the input-mass argument. Both outer coefficients are \(1\) because \(a\equiv1\bmod4\). After differencing the endpoints, the resulting sieve mass and densities are
\[
\mathcal X=\frac{2}{\varphi(M)}\sum_{m\in I_0}f(m),
\qquad
g(p)=\frac1{p-1}\quad(p\equiv3\bmod4,\ p\nmid Mh).
\]
Primes dividing \(M\) cannot divide \(m-h\) by the chosen class. Those dividing \(h\) cannot divide it because they would then divide \(m\). The total absolute remainder for \(q<D\) is \(O_A(x/\log^A x)\).

**Sieve cutoff.** Apply Ambrose’s Theorem 2 to the positive integers \(m-h\) with \(m\in I_0\), \(m\equiv a\bmod M\) and \(f(m)=1\). The dimension condition follows from Mertens in the class \(3\bmod4\), since \(g(p)=1/p+O(p^{-2})\). Omitting primes dividing \(Mh\) only decreases the inverse product in the dimension condition and increases the sifting product, so the lower estimate is uniform in \(h\). With \(z=\sqrt{x}+1\), the sieve parameter tends to \(1.01\), where the lower function is positive. A survivor has \(0<m-h<x\) and \(m-h\equiv1\bmod4\). Any inert factors would occur an even number of times **counted with multiplicity**. Two factors at least \(z\), including two copies of the same prime, would exceed \(x\). The sieve therefore gives \(\gg \mathcal X/\sqrt{\log x}\gg H/\log x\) literal split-only pairs. [Ambrose, Theorem 2 and the square-root cutoff following it](https://math.colgate.edu/~integers/n55/n55.pdf)

### Native transfer and replay

Let \(s=3^c+5^d\), \(s'=3^{c'}+5^{d'}\) with positive \(c,c'\equiv0\bmod1176\), \(d\equiv8\bmod10584\), \(d'\equiv3536\bmod10584\). Both labels are in phase \((0,8)\bmod(2,18)\). For \(M=216\cdot7\cdot43=65016\), both shifts are \(1924522\bmod49M\). In particular \(h=(s'-s)/49\) is a multiple of \(M\). The exact classes are

| \(n\bmod216\) | \(n\bmod 49M\) | \(m=(n-s)/49\bmod M\) |
|---:|---:|---:|
| 71 | 685655 | 39733 |
| 179 | 2278547 | 7225 |

Both target classes give \(n\equiv341\bmod343\) and \(n\equiv20\bmod43\). Both \(m\)-classes are \(1\bmod4\) and units modulo \(M\).

For a literal interval \(X<n\le X+Y\) with \(X/\log^C X\le Y\le X\), choose fixed \(0<b<d_*<\rho\). Rounding each exponent down in its prescribed progression gives \(3^c,3^{c'},5^d\asymp X^b\) and \(5^{d'}\asymp X^{d_*}\). Thus \(0<h\asymp X^{d_*}\le x^\rho\) for \(x=(X+Y-s)/49\). The \(m\)-interval has length \(Y/49\), lies in \([x/3,x]\) for large \(X\), and satisfies the analytic length condition with \(C+1\). Every surviving \(m\) gives the same integer \(n=s+49m\) for both hits, with remainders \(49m\) and \(49(m-h)\). Split-prime factorization yields actual Gaussian integer representations, and multiplication by \(7\) scales both coordinates. The map to \(n\) is injective.

Run `python3 -I -B verify_crt.py` for the exact native congruences and controls.

The last control shows why stopping at a smaller cutoff can fail even with \(m\) split-only and \(4\mid h\). This result gives moving-label Boolean pairs on the two specified odd progressions at the near-linear interval scale. This argument does not identify the selector’s terminal residual or change its exception bound.
### Quantified moving-label rectangles

For \(0<\theta<3/4\), keep the complete exponent rectangle
\[
\log_X 3^c\in[\theta/4,\theta/3],\quad
\log_X 3^{c'}\in[\theta/2,2\theta/3],\quad
\log_X 5^d,\log_X5^{d'}\in[\theta/12,\theta/6].
\]
Impose the fixed per-coordinate congruences in the native transfer. These make up an asymptotic \(1/(147^2 49^2)=1/51{,}883{,}209\) fraction of the original phases \(c,c'\equiv0\bmod8\), \(d\equiv8\) and \(d'\equiv80\bmod216\). For any fixed \(0<\theta<1\), the same conclusion holds in the narrower rectangle obtained by replacing the upper endpoint \(2\theta/3\) for \(c'\) by \(\min(2\theta/3,(1+\theta)/4)\), which retains a fixed positive fraction. In either case, the leading \(3^{c'}\) dominates the other terms in the shift gap uniformly, which gives \(h>0\). The upper exponent for the gap stays below \(1/2\), so choose a strictly intermediate \(\rho<1/2\). Normalize any physical near-linear short window by 49, using a fixed smaller \(c_0\) and increasing \(C\) by 1 to absorb constant rescaling. It follows that the theorem is uniform for **every** retained exponent pair and each actual window of length at least \(X/(\log X)^C\) in either stated range. The left physical remainder has only split primes and a fixed factor \(7^2\), and its largest prime factor is at most \(X^\eta\) for sufficiently large \(X\). Both remainders are counted as Boolean two-square values, without Gaussian multiplicity.

This neither proves the frozen mixed-packet first moment nor bounds the selector's terminal joint zero event. No finite numerical \(X_0\) is claimed.
