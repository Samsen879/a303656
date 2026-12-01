# Transfer soft Gaussian orientation mass to true Boolean pairs

A packet-compatible **soft orientation weight** gives an exact representation-to-Boolean transfer. It certifies a constant amount of weighted representation mass per physical target, even when both small Gaussian orientations are allowed. The analytic input it needs is one weighted first-moment lower bound on the actual packet rows.

### Weighted multiplicity certificate

Keep the original determinant rows \(au+bv=J\), low phases, and literal physical window. Write
\[
Z_+=(u+a)+i(v+b),\qquad Z_-=(u-a)+i(v-b),
\quad m=N(Z_+),\quad m'=N(Z_-).
\]
On each qualifying packet choose the Gaussian prime factors prescribed by its two roots, and put \(Q_+=Z_+/(\pi_p\pi_q)\), \(Q_-=Z_-\). Then \(N(Q_+)=m/(pq)\). For each split prime \(\ell\), take the disfavored Gaussian direction \(\bar\pi_\ell\) from a fixed orientation choice. For a cutoff \(z\), assign the row the weight
\[
w_z=\prod_{\substack{\ell\le z\\\ell\equiv1\ (4)}}
 \ell^{-2v_{\bar\pi_\ell}(Q_+)}
 \ell^{-2v_{\bar\pi_\ell}(Q_-)}.
\]
This can multiply any original nonnegative direction or endpoint weight bounded by one.

For a fixed packet and fixed target, a split-prime exponent \(j\) in a quotient norm has \(j+1\) possible Gaussian allocations. Their total local weight for \(\ell\le z\) is
\[
1+\ell^{-2}+\cdots+\ell^{-2j}\le(1-\ell^{-2})^{-1}.
\]
An inert prime or the ramified prime adds no choices. The four units on each axis cost \(16\), and the two ordered Gaussian integers uniquely recover the determinant row. There are at most two eligible packets for large \(X\): at most three distinct primes above \(X^{.27}\) divide \(m\ll X\), and the bands are disjoint.

Consequently, the total weighted mass at one target is at most
\[
50\,2^{\,\lfloor\log(m/(pq))/\log z\rfloor+
          \lfloor\log m'/\log z\rfloor},
\]
using the largest value over its eligible packets. The constant follows from \(32(\prod_{n\ge5}(1-n^{-2})^{-1})^2=50\). If the soft weight is imposed at every split prime, the cap is simply \(50\). With \(z=X^\delta\), \(0<\delta<.27\), it is still an absolute constant for fixed \(\delta\), because \(m/(pq)\ll X^{.45}\) and \(m'\ll X\).

Thus **a soft weighted mass \(\gg Y/\log X\) gives \(\gg_\delta Y/\log X\) distinct true unmarked Boolean pairs**, with the same label and endpoint conditions. The left norm is unmarked because both packet factors are below the square-root mark and its remaining cofactor is \(O(X^{.45})\). Compared with the hard orientation sieve, this certificate permits every allocation with a positive weight and charges the left large-prime multiplicity on the packet quotient. [Hard orientation construction, #1819](https://github.com/Samsen879/a303656/pull/1819/files).

### Finite-depth criterion for the analytic input

Let \(W_0\) be the total unpenalized mass on the actual packet rows. Let \(W_{z,K}\) be the soft mass with every disfavored exponent \(j\) replaced by \(\min(j,K)\). The exact local expansion is
\[
\ell^{-2\min(j,K)}
=1-\sum_{k=1}^K(1-\ell^{-2})\ell^{-2(k-1)}
        \mathbf1_{\bar\pi_\ell^k\mid Q}.
\]
Thus each local factor reads only the first \(K\) Gaussian divisibility conditions, with total absolute nonconstant coefficient at most one. A telescoping product gives the rigorous one-sided error
\[
0\le W_{z,K}-W_z\le 12\,5^{-2K}W_0.
\]
Indeed, the per-axis tail is bounded by \(\sum_{n\ge5}n^{-2K}\le6\,5^{-2K}\). A finite-depth calculation can therefore certify a Boolean lower bound by proving that \(W_{z,K}-12\,5^{-2K}W_0\) is positive at the desired scale. For example, under \(W_0\ll Y(\log X)^B\), depth \(K\ge (B+2)\log\log X/(2\log5)\) makes the correction \(o(Y/\log X)\).

The current restricted-conductor estimate does not establish this first moment. In particular, the finite-depth expansion adds Gaussian divisibility conditions that must be included in the signed analytic estimate.


### Replay

Run `python3 -I -B replay.py`. An exact multiplicity cap converts a sufficient weighted first moment on actual packet rows into a Boolean pair lower bound. The native exponent-792 orientation control and all low gates replayed. The weighted first moment is not established; no unconditional Boolean improvement.
