# Bound the true native b₂ deep-square tail in physical L²

Charged common square divisors to actual label differences, yielding sharp norm decay ≍(log(2R))³/R for deep inert square factors at four primes, with original window and physical projection contraction. Deep hits can remain numerous without causing a large normalized covariance. Root fixture controls pass; analytic proof queued. No global rate change.

I proved a sharp decay bound for the contribution of deep inert squares to the **full native \(b_2\) second moment**. The many deep representations from the previous support theorem can occur on a positive proportion of targets, while their aggregate normalized second moment still tends to zero. The extra saving comes from charging a common square divisor to the actual difference of two labels.

The bound transfers to the centered covariance after **any common physical orthogonal projection**, including a growing conductor panel. It isolates a negligible part of the residual and leaves the sign of the remaining covariance open.

### Sharp tail theorem

Keep the [full native rectangles](https://github.com/Samsen879/a303656/pull/1819), and either original \(71/179\bmod216\) cell, in the literal window \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/(\log X)^A\). Let \(T=|I\cap C|\), \(L=\log X\), and \(\mathcal P=\{7,11,19,31\}\). For \(m>0\), put
\[
 W_{\mathcal P}(m)=\prod_{p\in\mathcal P}p^{v_p(m)}.
\]
On genuine \(b_2\) hits this is a square. With the original label denominator \(N_i\), define
\[
 U_{i,\ge R}(n)=\frac{\sqrt L}{N_i}
       \sum_s b_2(n-s)\mathbf1_{W_{\mathcal P}(n-s)\ge R}.
\]
For each fixed \(\varepsilon>0\), uniformly for \(2\le R\le L^{1-\varepsilon}\),
\[
 \boxed{\displaystyle
 \|U_{i,\ge R}\|_{2,I}\asymp
 S_{\mathcal P}(R)\asymp\frac{(\log(2R))^3}{R},\qquad
 S_{\mathcal P}(R)=
 \sum_{\substack{W\ge R\\
                  W=\prod_{p\in\mathcal P}p^{2k_p}}}\frac1W .}
 \tag{1}
\]
The norm divides by the actual \(T\). The upper bound also applies to cross moments between the two rectangles. In particular the mixed covariance error from dropping the tail from both counts is \(O((\log(2R))^3/R)\). For an exact physical orthogonal projection this follows from contraction and Cauchy–Schwarz, with the full normalized counts bounded in physical \(L^2\).

### The shared-square saving

For square parts \(W,V\), put \(g=(W,V)\). The two literal divisibilities have a compatible row only if \(g\mid h=t-s\), and its relative density is \(g/(WV)\). The useful estimate keeps this compatibility condition in the native label average:
\[
 \operatorname{Avg}_{s\ne t}
  \left[\mathbf1_{g\mid h}\prod_{\substack{\ell\mid h\\\ell\nmid216P_0}}
                   (1+C/\ell)\right]
 \ll \frac1g+\frac{(\log L)^{C'}}L ,
 \qquad P_0=\prod_{p\in\mathcal P}p .
 \tag{2}
\]
The average uses the original denominator and can be taken within one rectangle or across the two.

To prove (2), expand the Euler product, initially keeping primes through \(L^4\). For squarefree \(e\) outside \(216P_0\), write \(r_0(e)\) for \(\operatorname{ord}_e(3^8)\) with its \(\mathcal P\)-prime powers removed. The native order data \(3,5,9,15\) at \(7,11,19,31\), with respective lifting valuations \(1,2,1,1\), give
\[
              \operatorname{ord}_{ge}(3^8)\gg g\,r_0(e).
\]
The \(\mathcal P\)-part of the order modulo \(g\) is at least a fixed multiple of \(g\), and its factors are coprime to \(r_0(e)\). Freeing one actual \(c\)-index therefore bounds the collision proportion by \(O(1/(g r_0(e))+1/L)\). This counts the native shared phases directly.

For the first term, in a shell \(V_0\le r_0(e)<2V_0\), a supporting prime of order \(b m\), \(b\) supported on \(\mathcal P\), \(m\le2V_0\), divides \(\prod_{m\le2V_0}(3^{8bm}-1)\) and is \(1\bmod b\). For \(b\le(\log(4V_0))^4\), the joint product has logarithmic size \(V_0^2(\log(4V_0))^{O(1)}\). Splitting the prime sum at \((4V_0)^4\) bounds its Euler weight by a power of \(\log(4V_0)\). For larger \(b\), the distinct multiples in the progression \(1\bmod b\) and the product size bound give reciprocal sum \(O((\log(4V_0)+\log b)/b)\), summable over these \(b\). Thus the shell bound is summable against \(1/V_0\). The finite-interval term costs only \((\log L)^{C'}/L\) after the prime truncation. Primes above \(L^4\) dividing a nonzero \(h\) have negligible reciprocal sum. This proves (2).

### From the lattice to the true indicator

First retain \(W,V\le L^B\), for a large fixed \(B\), and truncate the inert square roots **outside** \(\mathcal P\) at \(L^{B'}\). These deletions cost arbitrarily small fixed inverse powers of \(L\) in normalized squared norm by counting actual square multiples. For example, for \(W>L^B\) the divisibility sum is
\[
 O\!\left(\sum_{W>L^B}W^{-1}+L^4/T\right)
\]
per label; the bound on the normalized count by \(\sqrt L\) then gives the squared-norm estimate. The other square-root tail is bounded by \(\sum_{u>L^{B'}}u^{-2}\) and the literal \(\sqrt X\) endpoint error.

For each retained pair \(W,V\), and inert square roots \(u,v\) outside \(\mathcal P\), impose \(Wu^2\mid n-s\) and \(Vv^2\mid n-t\). The resulting progression has actual relative density at most
\[
               \mathbf1_{g\mid h}\frac{g}{WV}
                           \frac{(u,v)^2}{u^2v^2}
\]
up to the floor error. On that progression sieve the two quotient forms at available inert primes, omitting primes dividing the modulus. The ordinary pair upper bound costs \(1/L\) times the Euler factor in (2), together with a factor \(\prod_{\ell\mid uv}(1-2/\ell)^{-1}\). The latter sums against \((u,v)^2/(u^2v^2)\), with local factors \(1+O(\ell^{-2})\). All retained moduli are polylogarithmic, so the cutoff on the literal progression still has logarithm comparable to \(L\). This is an upper bound for the **actual** \(b_2\) strata, obtained after extracting their genuine square parts. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

After (2), the total distinct-label contribution is at most a constant times
\[
 S_{\mathcal P}(R)^2+
 \frac{(\log L)^{C'}}{L}
      \sum_{W,V\ge R}\frac{(W,V)}{WV}.
\]
Writing \(W=ga,V=gb\), the last sum is \(O((\log(2R))^3/R)\). Indeed the \(g\)-tail starts at \(R/\min(a,b)\); after summing it, the remaining weight is bounded by \(1/\max(a,b)\), summable over the fixed prime support. Equal labels have only a single exact depth and contribute \(O(\sqrt L\,S_{\mathcal P}(R)/N_i)\) using the true first moment after division. All these errors are smaller than the main upper bound for \(R\le L^{1-\varepsilon}\).

For the lower bound, on each label impose the literal class \(n\equiv s+W\bmod WP_0\). Then all four valuations are exact, and \(\kappa((n-s)/W)=1\) is sufficient for a true hit. The divided row is in a fixed unit progression and gives \(\gg1/(W\sqrt L)\) of the original row by the true first moment. These classes are disjoint for distinct exact depths of a given label. Hence \(\mathbb E U_{i,\ge R}\gg S_{\mathcal P}(R)\), which gives the lower norm bound. Finally, \(S_{\mathcal P}(R)\asymp(\log(2R))^3/R\) follows by counting exponent vectors in dyadic size bands. For the lower bound, choose the first three exponents below a fixed small multiple of \(\log R\), then choose the fourth to put the square in \([R,31^2R]\).

### Exact window replay

This uses two literal first-phase native tags. It checks the compatible row by both floor endpoints, then factors the actual remainders to count true two-square pairs at the specified exact depths. The common \(49\) row is empty, whereas different square depths give genuine pairs.

Run `node check.js` in this directory.

Executed output:

```text
71 49 121 47 19 52078319
71 49 49 0 0 0
71 49 361 16 3 67753223
179 49 121 47 16 52718651
179 49 49 0 0 0
179 49 361 16 7 50559515
```
