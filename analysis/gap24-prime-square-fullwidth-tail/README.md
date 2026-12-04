# Prime-square completion pays a full-width native long-coordinate tail

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This sharpens the pointwise positive count only on a squareful long-coordinate tail for the original fixed-13 geometry. It extends the rational short-lag completion of [#3629](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-paired-shell/README.md) and complements the cumulative count [#3683](https://github.com/Samsen879/a303656/blob/6524857b9a69ac336f031cb02d6ed7af19c6b774/analysis/gap24-positive-cumulative-shell-envelope/README.md).

There is a pointwise improvement on a native modulus tail, with **no restriction to a short angular wedge**. At \(B=X^{2/5}\), write the primitive longer coordinate as
\[
 q=q_0r^2d,
\]
where \(q_0,r\) are squarefree, the factors are pairwise coprime, and every prime exponent in \(d\) is at least three. Bounded contributions from \(2^2,3^2\) can be absorbed in the constants. For every original real interval of length \(H\), the positive lattice count on this tail satisfies
\[
 \begin{array}{ll}
 d=1,\ r\ge X^{1/30+\eta}:&
 O_\xi(HX^{-\eta+\xi}),\\[2mm]
 r^2d\ge X^{2/25+\eta}:&
 O_\xi(HX^{-5\eta/12+\xi}).
 \end{array}
\]
The estimates keep equality atoms and apply separately to both literal phases. The original signed Brun contribution on these rows is bounded by the corresponding estimate times \(a_vX^\xi\). The original smoothed kernel is covered because the count bound also holds for the two real levels on each smoothing ray, whose width is \(O(H)\).

For example, an exact squared prime \(p^2\) with \(p\ge X^{1/26}\) gives a pointwise saving of \(X^{-1/195+\xi}\). The previous absolute squareful-modulus budget required \(p>X^{1/15}\) for a saving on the corresponding tail.

### Why the square factors cost less

In the once-differenced row sum, the local phase at a prime square is
\[
 f(c)=\frac{hks}{c(c+s)}+\ell c\pmod{p^2},
 \qquad c,c+s\text{ units},\qquad k=24/d_{\rm row}.
\]
Write \(c=a+pt\). The sum over \(t\) vanishes unless
\[
 \ell\,[a(a+s)]^2-hks(2a+s)\equiv0\pmod p.
\]
If \(p\nmid hks\), this is a nonzero polynomial of degree at most four. The complete sum is therefore bounded by \(4p\), uniformly in the integer completion frequency \(\ell\), including multiple critical roots. If \(p\mid hs\), use the full trivial bound \(p^2\). The modulus is \(p^2\) in both cases.

CRT combines this with the prime-field Weil bound on \(q_0\) and the trivial full-modulus bound on \(d\). The extra square-prime charge is \(\prod_{p\mid r}(1+p\,1_{p\mid hs})\). In the lag average, expanding the factors associated with \(p\mid s\) pays each factor \(p\) by the corresponding divisibility frequency \(1/p\). After the van der Corput square root, the factors associated with \(p\mid h\) cost at most \(\prod_{p\mid r}(1+\sqrt p\,1_{p\mid h})\); their harmonic sum with weights \(1/h\) is \(O_\xi(X^\xi)\).

With the literal quadratic endpoints, take \(K=X^{1/10}\) and lag cutoff \(S=X^{1/5}\). The differenced real curvature has normalized size \(O(hYs/B^4)\), so the tangent completion costs a bounded number of blocks on these cutoffs. Including the positive endpoint guard and its equality-atom allowance gives the per-modulus bound
\[
 O_\xi\!\left(X^\xi\left(
 \frac HY+\frac BK+\frac B{\sqrt S}+B^{3/4}d^{1/4}
 \right)\right)
 =O_\xi(X^{3/10+\xi}d^{1/4}).
\]
The original phase gates may be retained in the count and dropped only for this nonnegative upper bound. No replacement of the signed Brun weights is used.

For \(d=1\), summing over \(r\ge P\) costs \(O(B/P)\) moduli. In general, for \(r^2d\ge V\), the weighted modulus count is
\[
 \ll B\sum_{r^2d\ge V}\frac{d^{-3/4}}{r^2}
 \ll B V^{-5/12}.
\]
For the last bound, split at \(d=V\) and use \(O(U^{1/3})\) integers up to \(U\) with all prime exponents at least three, obtained by writing them as \(a^3b^4c^5\). These counts give the two pointwise savings above. The prime-square dyad alone contains \(\gg B/(P\log P)\) moduli for a fixed dyad with \(P^2\) polynomially below \(B\), even in a fixed compatible unit class modulo \(216\cdot13^2\), and this argument allows the full angular range for each of them.



### Technical scope and exact replay

The prime-square calculation needs no nondegenerate stationary root: at modulus p² it only counts residues modulo p for which the linear Taylor term vanishes. With p away from the bounded prime support of the determinant numerator, a nonzero derivative polynomial has at most four roots, giving at most four blocks of p. The bounded square factors at 2 and 3 can instead be charged trivially. In the simultaneous lag-average charges from q0 and r the primes are disjoint, and the gcd-weight divisor bound still applies. For the non-square part d, the q count uses the convergent tail over cubefull integers after weighting d^(-3/4), including equality endpoints in each literal count. Multiplication by the original fixed-13 absolute coefficient envelope and the orbital mean bound as in #3683 preserves the scoped signed geometric conclusion (deterministic mean is no larger than the positive geometric budget). No claim is made for squarefree or light-square long coordinates outside the tail.

Run `python3 -I -B replay.py | cmp - replay.out`. Independent replay checks the prime-square stationary residue and zero-phase adverse case, a genuine prime-square row with p^26≥X, and exact counts 0,1,1,0 at the four integer edge controls in each phase and each branch. The replay uses the actual top-row CRT progression, with no additional Brun word hypothesis.
