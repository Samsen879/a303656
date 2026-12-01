# Reduce native soft orientation to a finite hard-orientation menu

The soft-weight first moment reduces to a **finite set of hard-orientation lower bounds**, with an unconditional tail at the natural \(Y/\log X\) scale. In particular, rows with increasingly large disfavored orientation factors cannot supply a main-order soft lower bound. I did not prove the remaining hard packet lower bound.

### Unconditional orientation tail

Keep the actual native labels, the \(71/179\bmod216\) physical window, the fixed low direction classes, and the comparable direction box. Write \(L=\log X\), \(Y\ge X/L^C\), and \(z=X^\delta\), with \(\delta>0\) fixed and sufficiently small. For a genuine packet row set
\[
A_z=\prod_{\substack{\ell\le z\\\ell\equiv1\ (4)}}
 \ell^{v_{\bar\pi_\ell}(Q_+)+v_{\bar\pi_\ell}(Q_-)},
\]
where \(Q_+=Z_+/(\pi_p\pi_q)\), \(Q_-=Z_-\), and the disfavored directions are the fixed ones on the two axes. Take \(\delta<.27\), so these valuations can equally be read on \(Z_+,Z_-\). Let \(w_0\in[0,1]\) be the original nonnegative row weight. I obtain
\[
\boxed{\qquad
\sum_{\text{actual packet rows}:\ A_z>K} w_0 A_z^{-2}
 \ll_\delta \frac{Y}{K L}.
\qquad}
\]
This also holds with \(A_z\) replaced by the orientation product over every split prime.

The bound follows from an upper sieve for the **tilted** mass \(\sum w_0A_z^{-1}\). For an upper bound, drop the packet gate after charging its multiplicity. There are at most two unordered eligible packets with the two bands distinguished, because four distinct primes above \(X^{.27}\) cannot divide \(m\ll X\). Fixed roots give one read per packet. If all assignments of the two Gaussian roots are counted as separate records, allow a factor of four in that upper bound.

For a split prime \(\ell\le z\), let \(E_\ell\) mean that either disfavored Gaussian direction divides its axis. Pointwise,
\[
A_z^{-1}\le\prod_{\ell\le z,\ \ell\equiv1(4)}
 \left(1-(1-\ell^{-1})\mathbf1_{E_\ell}\right).
\]
Realize the product on an auxiliary probability space by activating the bad gate at \(\ell\) with probability \(1-\ell^{-1}\). These flags are independent. The actual Gaussian reads are still the joint reads on the same determinant row.

For fixed \(a\), the joint bad density \(g_a(\ell)\) is \(2(\ell-1)/\ell^2\) if \(\ell\nmid aJ\), \((3\ell-2)/\ell^2\) if \(\ell\mid J\), and \(2/\ell\) if \(\ell\mid a\). In the last case \((a,J)=1\) ensures \(b\ne0\bmod\ell\) and the two forbidden \(u\)-values are distinct. The upper sieve therefore uses \(g'_a(\ell)=(1-\ell^{-1})g_a(\ell)\), with product \(O(1/\log z)\) uniformly. Indeed, \(g'_a(\ell)\ge 2/\ell-O(\ell^{-2})\) on the split primes, and \(g'_a(\ell)\le3/\ell\) suffices for the fundamental lemma’s interval product condition. [Native joint densities and shared-modulus count, #1819](https://github.com/Samsen879/a303656/pull/1819/files). [Sieve fundamental lemma, Lemma 2.5](https://www.cambridge.org/core/journals/compositio-mathematica/article/on-gaussian-primes-in-sparse-sets/A0778B21557539003BAFE5D2908444E6).

The upper sieve counts the literal endpoint window. Partition the \(b\)-interval into pieces of width \(O(Y/\sqrt X)\) and take outer \(v\)-rectangles. Their total area is \(O(Y)\), since the pulled-back endpoints have bounded \(b\)-derivatives and are separated by \(O(Y/\sqrt X)\). The shared-modulus address estimate for squarefree sieve divisor \(d\) gives a row error \(O_\epsilon(a^{1/2+\epsilon}d^4)\) per rectangle, including the \(\ell\mid a\) case. Its progressions retain the fixed low modulus \(M\). Averaging the flags multiplies the \(d\)-term by \(\prod_{\ell\mid d}(1-\ell^{-1})\), which increases no remainder. With level \(X^{1/100}\) and \(\delta\) sufficiently small, the total error is
\[
O_\epsilon\!\left(X^{3/4+\epsilon}X^{5/100}X/Y\right)=o(Y/L).
\]
This proves \(\sum w_0A_z^{-1}\ll_\delta Y/L\). On \(A_z>K\), use \(A_z^{-2}\le K^{-1}A_z^{-1}\). For the all-prime product, its inverse is bounded by the same truncated tilt.

### What would suffice for a Boolean lower bound

If the soft mass is \(\ge cY/L\), a sufficiently large **constant** \(K\) leaves at least \(cY/(2L)\) on \(A_z\le K\). This is a finite union of exact valuation profiles. Each profile specifies the disfavored exponents on the two axes at primes dividing \(A_z\) and forbids the disfavored direction at every other split prime up to \(z\). Conversely, a lower bound \(\gg Y/L\) for that finite union of **actual packet rows** gives the soft lower bound, since its weights are at least \(K^{-2}\). The uniform union can suffice without a single profile winning in every window.

This identifies the missing input: a nonnegative hard-orientation lower bound for the original two-band packet, allowing a fixed finite menu of exceptions. The existing lower sieve without the packet does not supply it. The signed estimate through determinant conductor \(X^{.27-\eta}\) also leaves the higher conductors of these simultaneous gates uncontrolled.

For any such lower bound, the mark and Boolean transfer are exact. The forced \(p,q< X^{.29}\) leave \(m/(pq)\ll X^{.45}\), so every prime of \(m\) lies below the square-root mark for sufficiently large \(X\). Passing from \(m\) to \(n-s=49m\) adds only \(7\). Both norms are positive on the physical window. The weighted multiplicity certificate then gives \(\gg_\delta Y/L\) distinct true pairs with unmarked left norm.


### Replay

Run `python3 -I -B replay.py`. See #2013. Proposed unconditional tilted-sieve tail O(Y/(K log X)) reduces the soft first moment to a finite menu of actual hard-orientation packet lower bounds. Exact native orientation and local density controls replayed. No lower first moment or Boolean count established. The unmarked conclusion concerns the left norm.
