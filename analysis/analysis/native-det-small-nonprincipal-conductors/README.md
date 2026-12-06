# Small moving determinant conductors in native mixed packets

The moving determinant phase admits a growing nonprincipal range with a power saving. For the original two split-prime packet bands, the contribution from reduced determinant conductors \(2\le f\le F\) is
\[
O_\epsilon\!\left(X^{171/200+\epsilon}F^{3/2}\right).
\]
Thus \(F=X^\beta\) is admissible for every fixed \(\beta<29/300\). This bounds a signed part of the mixed packet representation count. The larger conductors and the Boolean pair lower bound remain open.

### Reduce the moving phase before completing in \(b\)

Use the original branch \(a,b\asymp \sqrt X\), \(au+bv=J=(t-s)/196\), \((a,J)=1\), and \(J=o(\sqrt X)\). Write \(v\equiv v_*\pmod M\) for the fixed low-residue class and \(A=aM\), with \((a,M)=1\). The determinant gives a single progression \(v\equiv z_b\pmod A\) when \((b,a)=1\), with
\[
z_b=v_*+M\tau_b,\qquad
\tau_b\equiv\overline M(J\bar b-v_*)\pmod a.
\]
For \(g=(k,a)\), \(f=a/g\), and \(k_0=k/g\), the exact phase is
\[
e(kz_b/A)
=e(kv_*/A)\,
 e_f\!\left(k_0\overline M(J\bar b-v_*)\right).
\]
The \(b\)-dependent inverse coefficient is a unit modulo \(f\). The fixed low phase \(e(kv_*/A)\) stays in the sum. [Native determinant construction, #1819](https://github.com/Samsen879/a303656/pull/1819).

Let \(D=pq\) with \(p\in(X^{.27},X^{.28}]\), \(q\in(X^{.28},X^{.29}]\), and retain \((D,AJ)=1\). For mixed indices \(0<i<p\), \(0<j<q\), the \(b\)-dependent phase in the retained strip is, up to constants independent of \(b\),
\[
e_f(k_0\overline M J\bar b)\,
e_p(-iJ\overline{b+a\omega_p})\,
e_q(-jJ\overline{b+a\omega_q}).
\]
Each inverse is taken on its actual unit domain. In particular, the two shifted exclusions survive the reduction.

Complete in \(b\) modulo **\(fD\)**. Every complete additive twist factors into three Kloosterman sums with unit inverse coefficients. The bound is \(O_\epsilon((fD)^{1/2}X^\epsilon)\), including prime powers of \(f\). To impose the rest of \((b,a)=1\), use Möbius inversion over divisors of the part of \(\operatorname{rad}(a)\) coprime to \(f\). Those divisors and the fixed low step \(M\) are coprime to \(fD\). The progression completion incurs only divisor and logarithmic losses. [Composite Weil bound, Lemma 3.3](https://link.springer.com/article/10.1007/s00039-026-00746-0).

### Sum over the retained strip

Keep the previous nonnegative smoothing inside the literal endpoint pullback under
\[
m(v)=S+2J+J^2/S+(S/a^2)(v-Jb/S)^2,\qquad S=a^2+b^2.
\]
Its width is \(H\asymp aY/X\), uniformly for \(Y\ge X/(\log X)^C\). Set \(H_0=\inf_b H\) and \(N=\lceil20\log(2X)\rceil\). Use the common strip \(|k/A-i/p-j/q|\le64N/H_0\), so the cutoff is independent of \(b\). The Fourier tail is \(O(X^{-10})\) after summation, as follows from the \(N\)-fold interval convolution. On the retained strip, the supremum and total variation of the \(b\)-weight \(\widehat W_b\) are \(O_\epsilon(H_0X^\epsilon)\). Indeed, the pulled-back center has derivative \(O(1)\) and the width has derivative \(O(H_0/\sqrt X)\), so translation contributes \(O(H_0+N\sqrt X)\), which is \(O_\epsilon(H_0X^\epsilon)\) in these windows.

For fixed \(a,f,D\), the strip permits \(O_M(\varphi(f))\) possible \(k\) with \(a/(a,k)=f\). For each \(k\), the distinct fractions \(i/p+j/q\) lie on the \(1/D\) grid, giving \(O(1+ND/H_0)\) pairs. Including the Poisson normalization \(1/(AD)\), the contribution per \(a,f,D\) is therefore
\[
\ll_\epsilon X^\epsilon\varphi(f)\sqrt f
\left(\frac{H_0}{A\sqrt D}+\frac{\sqrt D}{A}\right)
\ll_\epsilon X^\epsilon\frac{\varphi(f)\sqrt f\sqrt D}{\sqrt X}.
\]
The last inequality uses \(D>X^{.55}\) and \(A\asymp\sqrt X\). There are \(O(\sqrt X/f)\) admissible multiples \(a\) of \(f\) for \(f\le F\le\sqrt X\). Finally, \(\sum_D\sqrt D\ll X^{171/200}\) by \(D\le X^{.57}\) and unique packet grouping, and \(\sum_{2\le f\le F}\varphi(f)/\sqrt f\ll F^{3/2}\). The proof allows bounded packet weights independent of \(b\). It does not include the growing split-direction sieve weights.


### Replay and status

Run `python3 -I -B replay.py` to reconstruct four native arithmetic controls. The analytic bounds are proposed for independent audit; the replay does not itself prove the analytic smoothing, variation, or complete-sum estimates. Compare #1977 and #1980. Inputs and quantifiers are the original two bands, not their Boolean count.
