I found an **arithmetic ceiling for the fixed Gaussian branch** used in the divided-quotient lower sieve. With full orientation vetoes, that branch can supply less than \(1/85000\) of the projected pair benchmark. The ceiling is uniform in the native shift and both physical endpoints. It identifies a concrete loss in the lower-bound method: the fixed low Gaussian address and geometric box carry too little mass, even before any lower-sieve or deduplication loss.

I also obtained an exact signed Gaussian-prime decomposition for the full pair count. It specifies a coefficient estimate that would settle a strict comparison. I did not prove that estimate or improve the full \(\pi/2\) upper constant.

## A ceiling for one genuine Gaussian branch

Keep the selected native cross-label pairs and the retained physical cell \(C^\times\), with
\[
 n\equiv r\bmod216,\qquad n\equiv341\bmod343,\qquad
 n\not\equiv14\bmod43.
\]
Write \(T=|C^\times|\), \(L=\log X\), \(m=(n-s)/49\), \(4J=(t-s)/49\), \(M=1512\), and \(R=\sqrt{X/49}\). Use the actual quotient endpoints \((x-s)/49,(x+Y-s)/49\).

The branch in question is
\[
 au+bv=J,\quad
 m=(u+a)^2+(v+b)^2,\quad
 m-4J=(u-a)^2+(v-b)^2,
\]
with \(a,b\in[R/16,R/8]\), \((a,J)=1\), the increasing \(v\)-branch, and the one prescribed set of low residue reads for \(a,b,v\bmod M\). For each split prime choose one forbidden Gaussian direction, the same on both axes. Let \(D_{\rm box}\) count all ordered lattice representations in this branch surviving the direction veto through \(X^{1/100}\). Then
\[
 \boxed{\qquad
 D_{\rm box}\le
 \left(\frac{5375}{96018048}+o(1)\right)\frac{T}{L}.
 \qquad} \tag{1}
\]
The bound counts representations with multiplicity. It therefore also bounds the number of distinct targets this branch can certify after any further veto. [Native Gaussian branch and shared-modulus completion in #1819](https://github.com/Samsen879/a303656/pull/1819/files)

**Geometry.** With \(S=a^2+b^2\), the increasing branch has
\[
 m=S+2J+J^2/S+(S/a^2)(v-Jb/S)^2.
\]
Its derivative in \(v\) exceeds \(R\) throughout the window for large \(X\), since \(J=o(R^2)\), \(S\le R^2/32\), and the lower quotient endpoint is \(R^2/2-o(R^2)\) or higher. The interval length in \(v\) is therefore at most \((Y/49)/R\). Both \(v\)-endpoints have uniformly bounded derivatives in \(b\). Partitioning the \(b\)-axis into sufficiently short intervals of length comparable to \((Y/49)/R\) gives an outer rectangular cover of total area at most \(Y/(49\cdot8)\). This cover uses both literal endpoints.

**Uniform upper sieve, including shared primes.** At a split prime \(p\), the forbidden proportions in the three cases \(p\nmid aJ\), \(p\mid J\), and \(p\mid a\) are
\[
 \frac{2(p-1)}{p^2},\qquad \frac{3p-2}{p^2},\qquad \frac2p.
\]
The last denominator comes from \(b\ne0,\ v=J/b,\ u\) free. Each proportion is at least the first one. Consequently the *reference* upper-sieve denominator works uniformly, including for shifts with many split prime factors.

For squarefree sieve modulus \(d\), put \(g=(a,d)\). Completing the two progression intervals at modulus \(ag\) gives the zero-frequency factor \(\varphi(a)g/(a^2\varphi(g))\) per compatible address. Summing addresses gives exactly the local proportions above. The Weil bound and geometric progression transforms give \(O_\epsilon(R^{1/2+\epsilon}d^4)\) after the address sum, including \(p\mid g\). With square-weight support \(X^{1/100}\), the lcm is at most \(X^{2/100}\). Summing the errors over \(a,d\) and the outer rectangles gives \(O_\epsilon(X^{0.85+\epsilon}X/Y)=o(Y/L)\) for sufficiently small \(\epsilon\). The bound retains the hard progression floors. [Shared-modulus calculation, #1819](https://github.com/Samsen879/a303656/pull/1819/files) · [Selberg upper-sieve weights](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

The reference denominator at support \(D\) is \((C_g+o(1))\log D\), where
\[
 C_g=\frac{\pi}{8}\prod_{p\equiv3(4)}(1-p^{-2})
              \prod_{p\equiv1(4)}
                 \frac{(1-p^{-1})^2}{1-2/p+2/p^2}
 >\frac1{10}.
\]
The Euler product comes from factoring off \(\zeta(1+s)L(1+s,\chi_4)\) in the nonnegative denominator series, then applying the scalar Karamata theorem. For the inequality, the inert product is at least \(5/9\) by summing over all integers \(\ge3\). The split product is at least \(13/25\) using \(1/(p^2-2p+2)\le2/p^2\) and summing over integers \(\ge5\). [Scalar Karamata theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955396/)

Finally,
\(\sum_{a\text{ in the fixed class}}\varphi(a)/a^2\le M^{-1}+o(1)\).
Combining the area bound, the two fixed reads for \(b,v\), and the sieve denominator gives an upper bound \((1000+o(1))Y/(49\cdot8M^3L)\). Since \(T\sim (42/43)Y/(49M)\), this is (1).

The actual projected benchmark per pair is \(\beta_\times^2\mathcal K(h)T/L\), where \(h=(t-s)/49\) and \(\mathcal K\) is the full inert pair kernel with \(43\) omitted. Uniformly in the shift, \(\beta_\times^2\ge16/3\) and \(\mathcal K(h)\ge9/10\). Thus the benchmark coefficient is at least \(24/5\), over 85,000 times the ceiling in (1). If the partial direction sieve stops at \(X^\delta\), the same calculation replaces \(1000\) by \(10/\min(\delta,1/100)\). Even at \(\delta=10^{-6}\), the branch ceiling is below \(0.560T/L\).

## A precise remaining arithmetic estimate

There is an exact way to express the full Boolean count in terms of four Gaussian sums. Set \(z=\sqrt{X/49}\) and count **unit orbits** of Gaussian representations on both axes that pass the direction veto at split primes \(\le z\). Across the native pairs and physical targets, let \(A_0\) count all such orbit pairs. Let \(A_S,A_T\) mark those whose respective norm contains a split prime \(>z\), and let \(A_{ST}\) mark both.

Each norm contains at most one split prime \(>z\), with exponent one. Flipping its Gaussian prime factor to the conjugate preserves the literal target, all smaller direction vetoes, and the other axis. An unmarked norm has one orbit, and a marked norm has two. Hence the actual Boolean pair total is exactly
\[
 \boxed{\qquad
 A_0-\tfrac12(A_S+A_T)+\tfrac14A_{ST}.
 \qquad} \tag{2}
\]
Inert prime powers have a unique allocation in a Gaussian representation, so (2) includes the true inert squares.

For the original height parameter restricted to \(0<\theta<3/4\), the double mark in (2) has **distinct** large split primes. In fact \(|h|<z\) for large \(X\), so a common prime \(>z\) cannot divide both norms. The double mark lives on
\[
 p u-q v=h,\qquad p,q>z,\quad p\ne q,\quad u,v<z,
\]
with actual Gaussian factorizations of the two cofactors, their small-direction vetoes, and both physical endpoints.

A sufficient arithmetic proposition is now explicit. For some fixed \(\epsilon>0\), prove a lower estimate for \(A_0\) and a **signed upper estimate for \(A_S+A_T-\tfrac12A_{ST}\)** whose difference in (2) exceeds
\[
 (1+\epsilon)\frac{\beta_\times^2T}{L}
       \sum_{s,t}\mathcal K((t-s)/49).
\]
This would give a strict actual lower comparison. A corresponding upper estimate below the \(\pi/2\) benchmark would improve the current upper constant. The fixed-box ceiling shows that a proof by lower counting must recover mass elsewhere in the Gaussian addresses or geometry. The signed cofactor estimate at the square-root cutoff remains unproved. Ordinary correlations of \(r_2\) count the orbits with multiplicity and do not provide (2)’s marked combination. [Chamizo’s representation-weighted correlation](https://doi.org/10.2969/jmsj/05110237)

## Exact controls

The replay checks the coefficient ceiling, actual nonroot native norm pairs with their direction reads, and the four-term identity on a finite two-large-prime example. The native witnesses check arithmetic compatibility separately from the asymptotic size restriction on \(a,b\).

Run `python3 -I -B check.py`. Finite native readings, exact coefficient arithmetic and signed identity control passed. The fixed-box analytic bound awaits independent review; see #1929 and #1947.
