# Turn H91 spacing into exact collision capacities and arithmetic exclusions

**Every frozen H91 kernel is distinct through the first index at which the spacing bound permits a collision.** That index is
\[
B=117156700871473517452795211091161512795706914785525914220814074994961148557013219421309782173703115240.
\]
Spacing leaves only the pair \((0,B)\) in \([0,B+1)\). The original evaluator gives \(W_0\equiv231\) and \(W_B\equiv246\bmod677\), with quadratic characters \(-1,+1\), so that pair is also excluded.

More generally, the spacing theorem gives an exact finite upper certificate for the number of pairs, triples, and higher collisions. The resulting powers of the window size are sharp for partitions constrained only by spacing.

### Collision hypergraph

For a frozen index \(t\), define
\[
 n_t=E+St,\qquad
 R(n)=\left\lfloor\frac{\lfloor\sqrt{n/800}\rfloor-5}{6}\right\rfloor,\qquad
 F(t)=t+1+\left\lfloor\frac{n_tR(n_t)}S\right\rfloor.
\]
A later occurrence of the same kernel has index at least \(F(t)\). The map \(F\) is strictly increasing.

On the window \(0\le t<H\), let \(A_j(H)\) be the number of indices with \(F^j(t)\le H-1\). These are exact **capacities**, computed by repeatedly binary-searching the predecessor under \(F\), starting at \(H-1\). They give:

- At least \(H-A_1(H)\) distinct kernels. Only those \(A_1(H)\) indices can have a later occurrence in the window.
- Maximum multiplicity at most \(1+\max(\{j:A_j(H)>0\}\cup\{0\})\).
- For every \(k\ge2\), the number \(C_k(H)\) of unordered \(k\)-subsets with one common kernel satisfies
  \[
  C_k(H)\le
  \sum_{j\ge k-1}\binom{j-1}{k-2}A_j(H).
  \]
  For a fixed first vertex, if the last vertex is its \(j\)-th later occurrence, there are at most \(\binom{j-1}{k-2}\) ways to choose the interior vertices.

For example, let \(C=F(B)\), the first terminal index at which spacing permits a triple. At \(H=C+1\), the capacities are exactly \((B+1,1)\). The only permitted triple is \((0,B,C)\), and the same modulo-677 control excludes it. Thus **every kernel has multiplicity at most two even through that 270-digit terminal index**.

### Asymptotic count and its limitation

With \(c=\sqrt S/(6\sqrt{800})\) and \(\alpha_j=(2/3)^j\), the map satisfies \(F(t)\sim c\,t^{3/2}\). Iterating its inverse gives
\[
 A_j(H)\sim c^{-2(1-\alpha_j)}H^{\alpha_j}
 \qquad(j\text{ fixed}).
\]
The maximum multiplicity is \(O(\log\log H)\). One direct bound uses \(n_{t'}/40000>(n_t/40000)^{3/2}\) at each repeat, which follows from \(R(n)+1>\sqrt n/170-1\ge\sqrt n/200\) on this orbit. Consequently, for fixed \(k\ge2\),
\[
 C_k(H)\le A_{k-1}(H)+O_k\!\left(H^{(2/3)^k}\right).
\]
Here the first term in the finite sum gives \(A_{k-1}\). The next gives \(O_k(H^{(2/3)^k})\), and all subsequent terms have a strictly smaller power of \(H\), even after allowing the \(\log\log H\) multiplicity bound.

The leading term is sharp **for spacing alone**. For any fixed \(\varepsilon>0\), take \(M=\lfloor(1-\varepsilon)A_{k-1}(H)\rfloor\), and form \(k\) blocks of \(M\) vertices starting at \(b_0=0\), \(b_{i+1}=F(b_i+M-1)\). Put the same offset in each block into one class. This gives \(M\) classes of size \(k\) obeying the spacing rule. For fixed \(k\), the last block fits for sufficiently large \(H\), since its endpoint is asymptotic to \(F^{k-1}(M)\), which is strictly below \(H\) by a fixed relative margin. Letting \(\varepsilon\) decrease shows that the maximal spacing-only count is asymptotic to \(A_{k-1}(H)\). This construction is an abstract partition. The actual H91 counts could be much smaller.

### Cutoff audit and replay

I independently checked the bidisk estimates with rational arithmetic. The two denominator bounds give \(|r|<1.22\), \(|1/r|<1.18\), and the square-root denominator gives \(|s^2|<1.03\), yielding \(|F_{\rm Taylor}|<4\). For the total-degree tail, writing \(z=1000q^{-n}\), the sum after degree \(L\) is bounded using
\[
 \sum_{d>L}(d+1)z^d
 =z^{L+1}\left(\frac{L+2}{1-z}+\frac{z}{(1-z)^2}\right)
 <2(L+2)z^{L+1}.
\]

On an exceptional line, the weighted disk exponents satisfy \(rB_{\rm disk},pB_{\rm disk}\le9L\). This gives \(|G-I|<q^{31L}\) in both embeddings. The nonzero norm of a first surviving coefficient gives the reciprocal conjugate bound \(q^{-31L-B_{\rm disk}j}\). At the stated line cutoff the later Taylor terms, relative to this lower bound, are at most \(2q^{-3}\). Translating back to \(n\) costs at most \(772L^2+17L<800L^2\). I found no correction needed to the cutoff constants.


### Replay

Run `python3 -I -B replay.py protected.py`. Conditional on the quadratic spacing cutoff in #2022, computes finite pair and higher collision capacities, asymptotic spacing-only exponents, and exact modulo-677 exclusion of the first permitted collision pair. Root exact replay and downstream cutoff constants pass. Independent analytic audit pending; no tenth witness.
