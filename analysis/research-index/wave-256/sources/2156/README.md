**No test confined to the outer-prime shell \(Z<p\le4Z/3\) can supply the tested \(s=75\) refund.** This holds even if the test reads the entire retained target modulo \(q=\operatorname{lcm}(1,\ldots,Z)\), adapts to each retained cell, and uses all contrasts on occupied labels. With free endpoint transfer, the whole shell has weighted energy below **\(4.61\times10^{-16}\)**. With the actual physical endpoints and the fixed multiplier cutoff specified below, the maximum refund is below **\(4.62\times10^{-16}\)**, against \(4.704\times10^{-16}\) required.

### The restriction and the weighted bound

Keep \(Z=21\cdot2^{69}\), the literal N1 exponent rectangle, and the actual adaptive weight \(b=1-t^2/T^2\). Put
\[
\mathcal P=\{p:Z<p\le4Z/3\}.
\]
For \(d>1\) with all prime factors in \(\mathcal P\), let \(U_d^q\) select the target frequencies whose conductor has least common multiple \(qd\) with \(q\). Thus the layer allows every retained cofactor and requires primitive depth \(v_p(d)\) at each active prime. Write \(F_d=U_d^qJ_{qd}\). The layers are orthogonal under \(b\) because \(b\) is measurable modulo \(q\). Within any layer, an arbitrary test can use the full \(q\)-cell and the actual occupied-label histogram.

The full energy bounds every such test. To bound it, use \(0\le b\le1\) **after** retaining the actual weight in the projection. In the unweighted pair expansion, the exact outer kernel is \(A_{p,j}(h)=c_{p^j}(h)/p^{2j}\). At each \(p\),
\[
\sum_{j\ge1}|A_{p,j}(h)|
\le \frac{{\bf1}_{p\mid h}}p+\frac{{\bf1}_{p\nmid h}}{p^2}
\le \frac1p .
\]
These inequalities include \(h=0\). The retained kernel is bounded by \(B_q=\|\nu_q\|_2^2\). Let \(P\) bound \(\sum_{p\in\mathcal P}1/p\), and let \(\rho_X(p)\) be the collision probability of the *literal* label multiset. Expanding the product over the shell and using \(e^u-1\le u/(1-P)\) for \(0\le u\le P\) gives
\[
\sum_d\langle bF_d^2\rangle
\le \frac{B_q}{1-P}
      \left(\sum_{p\in\mathcal P}\frac{\rho_X(p)}p+\frac1Z\right).
\]
The sum can include every power and every mixed product in the shell. Equal numerical labels and prefix multiplicities are included in \(\rho_X\).

### What the shell restriction saves

Write \(L=\log Z\). Partial summation with the explicit upper and lower bounds for \(\theta\) gives
\[
\sum_{p\in\mathcal P}\frac1p
\le \frac{(51/50)\log(4/3)+2/50}{L}.
\]
Combining this ceiling with the N1 reciprocal order-packing bound gives, for either base \(a=3,5\),
\[
\sum_{\substack{p\in\mathcal P\\ \operatorname{ord}_p(a)\le u}}\frac1p
\le\frac{\lambda(51/50)}L
\min\!\left\{\log(1+D_a u^2),\,\frac{328}{1000}\right\},
\]
where \(\lambda=1000001/1000000\), \(D_3=5/(14Z)\), and \(D_5=53/(98Z)\). Integrate against \((3/2)u^{-5/2}\). Up to \(u=(4/5)^2/\sqrt{D_a}\), use \(\log(1+x)\le x-x^2/2+x^3/3\), and above it use the shell ceiling. The resulting rational coefficient, after factoring out \(D_a^{3/4}\), is less than \(2.958\). This is the gain over integrating the unrestricted prime tail. [N1 two-base collision and order-packing estimates](https://github.com/Samsen879/a303656/pull/2138) (`agent_tail/ENERGY_COMPLETE_TAIL.md` in the attached replay archive)

Apply the N1 two-base collision inequality and the literal prefix estimate \(\rho_X(p)\le1.01\rho(p)+101\cdot50/(9\log X)\). For the retained kernel, its exact prime-power factors give
\[
B_q\le 2\prod_{3\le p\le Z}(1+1/p)
\le \frac43\frac{891}{500}
 \left(L+\frac1{2L}\right)
 \prod_{p=3,5,\ldots,43}(1-p^{-2}),
\]
where the last product is over odd primes through 43. Keeping the cancellation of \(L\) between this bound and the order estimate gives the stated periodic ceiling. [N1 Mertens and finite-prefix bounds](https://github.com/Samsen879/a303656/pull/2138) (`PREFIX_L2_REFINEMENT.md` in the attached replay archive)

### Physical endpoint charge

Take any real test \(G=\sum_d G_d\) in those layers, with \(d\le 2^K\) and \(K=2^{64}\). Write \(\|G\|_b^2=\langle bG^2\rangle\) and \(E=Y_X-H_q\). Its raw-square refund is
\[
2A_X(bEG)-A_X(bG^2),\qquad
A_X f=X^{-1}\sum_{X<n\le2X}f(n).
\]
At \(X\ge2^{2^{75}}\), the frozen bound on \(\log_2q\) gives \(q/\sqrt X<2^{-10K}\). The shaped lattice estimate at each \(qd\), together with the periodic \(H_qG_d\) endpoint bound, charges less than \(2^{-300}\|G\|_b\) in total to the linear term before its factor of two. Indeed, \(\|J_{qd}\|_2\le2\sqrt{1+\log(qd)}<2^{40}\), there are at most \(2^K\) layers, and the error per layer is at most \(2^{44-9K}\|G_d\|_b\). For the quadratic term, use period \(q[d,e]\) for each pair. The relative error is at most \(q\,2^{3K}/X<2^{-300}\). These are physical half-open-window estimates for arbitrary tests in the stated subspace. [Shaped lattice estimate](https://github.com/Samsen879/a303656/pull/2138) (`frozen/pr2057/SHAPED_LATTICE_PROOF.md` in the attached replay archive)

Maximizing the resulting quadratic in \(\|G\|_b\) gives the physical ceiling
\[
\frac{\bigl(\sqrt{4.61\times10^{-16}}+2^{-300}\bigr)^2}{1-2^{-300}}
<4.62\times10^{-16}.
\]



The restriction leaves open tests using primes above \(4Z/3\), omitted depths at retained primes, or interactions with those sectors. It rules out closing this allocation by increasing the rank of an occupied-label test inside the shell. No new onset is certified.

Run `python3 verify.py` for the exact rational checks. The fixed allocation and tested threshold are defined in #2138 and #2139.
