# Joint inverse-class coloring of native squarefree rows

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Builds on the [pointwise selected-class count #3691](https://github.com/Samsen879/a303656/blob/ac10da21b2b3e9f546ccefbb259654cec41a612a/analysis/gap24-squarefree-residue-conductor-classes/README.md) and the [positive cumulative shell envelope #3683](https://github.com/Samsen879/a303656/blob/6524857b9a69ac336f031cb02d6ed7af19c6b774/analysis/gap24-positive-cumulative-shell-envelope/README.md). The bound is for individual certified colors, not the unrestricted sum or its complement.

A joint coloring pays a denser squarefree class family pointwise. The coloring is shared by **all long moduli assigned to the same prime \(p\)**, and is keyed to the actual prime-\(p\) inverse phase. At \(B=X^{2/5}\) and \(P=X^{7/125}\), there is a certified coloring into \(L=\lceil X^{1/25}\rceil\) colors such that every color retains
\[
 \asymp p/L\asymp X^{2/125}
\]
classes for each prime \(p\asymp P\). Each color contributes \(O(a_v H X^{-1/300+\xi})\) in **every** original window, separately for both phases and with the original smoothing. The previous separate-class estimate for this density has cost \(X^{169/250+\xi}>H\).

The coloring is an exact finite construction, chosen once for the given \(X\). It is not a claim that an arbitrary prescribed set of the same density has the saving.

### Joint inverse-residue average

For squarefree \(q=pv\), assign \(q\) to its least prime factor in the chosen dyad. Color a unit class \(a=c\bmod p\) by the label
\[
 x(p,a;q)=p^2+\vartheta,\qquad
 \vartheta=\overline{va}\pmod p,\quad 1\le\vartheta<p.
\]
The exact local Fourier factor at \(p\) is \(e_p(-hk\vartheta)\). Thus different long moduli assigned to \(p\) use the same color when their **actual inverse coordinates** agree. For any color mask \(\chi\) of mean \(\theta\), centring replaces \(\chi\) by \(\theta+(\chi-\theta)\) in the sum with this factor still present.

For a physical interval \(J\) of length at most \(2H+2\), let \(w_{p,\vartheta}\) be the native positive count in this entire bucket, including all its assigned long moduli and the chosen original phase. The previous reduced-conductor bound per class and the \(O(B/P)\) moduli in a bucket give
\[
 w_{p,\vartheta}\ll_\xi X^{151/250+\xi}.
\]
The unrestricted positive bound gives \(\sum w_{p,\vartheta}\ll_\xi X^{7/10+\xi}\). The same two upper bounds hold, with an arbitrarily small additional \(X^\xi\) allowance, for the absolute values of the bucket sums of the **original signed Brun coefficients divided by \(a_v\)**. Thus the certificate can check the signed and positive counts separately.

Choose a prime \(\ell>X^2\) and a polynomial of degree at most \(127\) over \(\mathbb F_\ell\). Its value at the label, represented in \([0,\ell)\) and reduced modulo \(L\), gives the color. Uniform random coefficients yield \(128\)-wise independence at distinct labels. Each color has exact mean \(\theta_j=1/L+O(1/\ell)\).

For coefficients bounded by \(W\), write \(\mu=\theta_j\sum|w_i|\). Expanding the \(128\)-th centred moment gives
\[
 \mathbb E\left|\sum_iw_i(1_{\{\mathrm{color}(i)=j\}}-\theta_j)\right|^{128}
 \ll (W\mu)^{64}+W^{128}.
\]
Every index surviving the expansion occurs at least twice. A pattern with \(b\) distinct indices costs at most \(O(W^{128-b}\mu^b)\), which proves the bound for signed weights as well.

Here \(W\le X^{0.606}\) and \(\mu\le X^{0.662}\) for sufficiently large \(X\). At threshold \(X^{199/300}\), the failure probability for a window and color is \(O(X^{-3.6})\). There are \(O(X^2 L)\) tests, including both phases and both the positive and signed counts. Indeed, physical levels in each phase are integers, so it suffices to test contiguous integer level sets in the physical range with width at most \(2H+2\). A literal interval \((u,v]\) is represented exactly by \([\lfloor u\rfloor+1,\lfloor v\rfloor]\), including equality atoms. This also tests the levels on every ray of the original smoothing average.

The same moment bound with unit coefficients certifies the class sizes for every prime and color, since their means are \(\asymp X^{2/125}\). Take the lexicographically first polynomial passing these finite tests. This supplies one fixed coloring for all real starts. The expectation \(O(X^{33/50+\xi})\) and the certified centred error \(O(X^{199/300})\) give the asserted pointwise bound. The signed tests use the literal original Brun weights, without replacing them by the color mean.



### Exact controls and finite construction scope

The direct previous bound per class has exponent 13/50 at these scales, and there are at most O(B/P) assigned moduli for a bucket; hence the bucket exponent is 151/250. The failure probability estimate has an explicit margin: 128(199/300 − (0.606+0.662)/2) > 3.6; also the count of color/window tests is O(X^(2+1/25)). In the separate unit-weight class-balance checks a half-mean threshold gives probability O((p/L)^(-64)), sufficient for O(P L) pairs. These bounds hold for all sufficiently large X, taking a small fixed exponent margin in the previous divisor-envelope estimates.

The certified coloring construction is a finite-existence algorithm with a potentially prohibitive enumeration; it is not a claim that a full certificate search runs fast, nor that the two-color finite sample certifies any other rows or windows. Modulo p the true phase e_p(−hk theta) remains in the definition of its buckets. The proof of the large coloring uses exact weighted interval counts as tests rather than assuming Fourier cancellation from size balancing. In fact the parity coloring's even classes at 2hk=1 modulo p give a geometric progression of length (p−1)/2 and magnitude cos(pi/(2p))/sin(pi/p), despite the full nonzero-residue sum being −1. The replay checks this phase reduction for its actual moduli. The original absolute coefficient envelope is used for the moment estimates; both signed weights and positive weights can appear as separate tests, including literal endpoints and the ray-average smoothing. The arithmetic mean of the literal orbit, if separately subtracted in the geometric convention, costs O(H a_v X^xi B/Y) before color restriction, already smaller than the claimed bound.

Run `python3 -I -B replay.py | cmp - replay.out`. The independent fixture verifies two squarefree long coordinates, 32 actual atom controls, identical inverse labels across different residue addresses, the balanced parity sample maximum, and the explicit exponent margins.
