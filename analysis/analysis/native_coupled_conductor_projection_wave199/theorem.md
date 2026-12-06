Adding \(163\) to the native \(19,271\) panel gives a **strictly more negative mixed projection in every \(19\)-cell**. The largest gain is at \(n\equiv11\bmod19\), where the normalized projected covariance changes from \(-1/73441\) to
\[
-\frac{11857747}{240004233267}=-0.0000494064077\ldots .
\]
This is more than 3.6 times the magnitude of the \(271\)-only coefficient. It requires the shared exponent phase between \(19\) and \(163\). Multiplying their marginal profiles would give the wrong answer.

I also obtained a period criterion and a summable tail for arbitrary finite inert-prime panels. These results concern the projection of the actual Boolean counts. The full centered covariance and the global zero bound remain open.

## The coupled \(19,163,271\) calculation

Keep the previous \(v_7=2\) cell, with \(n\equiv r\bmod216\), \(r=71,179\), and \(n\equiv341\bmod343\), on the literal window \((x,x+Y]\). The selected labels in the two native height rectangles are
\[
 s=3^{1176i}+5^{d_0+10584j},\qquad d_0=8,\ 3536.
\]
All are \(292\bmod343\), so the count uses the true two-square indicator at \((n-s)/49\). [Native height rectangles](https://github.com/Samsen879/a303656/pull/1819/files)

For an additional fixed inert prime \(p\), the true first-moment multiplier is \(1+1/p\) in a nonroot cell \(n\not\equiv s\bmod p\), and \(1/p\) in a root cell. The root calculation uses the exact division by \(p^2\) on true hits. Fixed-modulus Selberg–Delange at both quotient endpoints gives these multipliers uniformly on \(Y\ge X/(\log X)^A\). Every fixed refined progression has its physical count \(Y/\text{modulus}+O(1)\). [Selberg–Delange expansion](https://arxiv.org/abs/2010.12929)

At \(19,163,271\), the periods of \(i\) are \(3,27,5\), respectively. The \(j\)-axis has period one at all three primes. At \(19\), both label families read the same three values \(5,11,15\). At \(163\), the **only** cross-label collisions in a complete \(27\times27\) period have index pairs
\[
 (10,14),\quad(13,4),\quad(21,13).
\]
Their two \(19\)-reads are respectively \((11,15),(11,11),(5,11)\).

Now fix \(h=n\bmod19\). Weight each \(i\bmod27\) by \(1\) if its \(19\)-read is \(h\), and by \(20\) otherwise. These are the true first-moment factors with common denominator \(19\). Let \(T_h\) be the weight sum on either family and \(D_h\) the product-weight sum over the three \(163\)-collisions. The normalized \(163\)-projection coefficient within the \(h\)-cell is
\[
 \gamma_h=\frac{D_h}{163T_h^2}-\frac1{163^2}.
\]
The \(271\)-period is coprime to \(27\), and its two label supports are disjoint. Its factor therefore multiplies \(1+\gamma_h\) by \(1-271^{-2}\). This gives the following exact coefficients.

| \(h\bmod19\) | \(T_h\) | \(D_h\) | Joint \(163,271\) coefficient |
|---|---:|---:|---:|
| Outside \(5,11,15\) | 540 | 1200 | \(-456721/17561285361\) |
| \(5\) or \(15\) | 369 | 820 | \(-3433907/240004233267\) |
| \(11\) | 369 | 41 | \(-11857747/240004233267\) |

These coefficients persist at every **fixed** positive depth of the three primes. For \(A=3^{1176}\), each of \(A^3-1,A^{27}-1,A^5-1\) has valuation one at its corresponding prime \(19,163,271\). LTE gives periods \(3\cdot19^{a-1},27\cdot163^{b-1},5\cdot271^{c-1}\) at the higher depths. Conditional on \(i\bmod27\), the remaining lift coordinates are independent by CRT. The translations by \(5^d\) preserve those uniform lifts for each given \(d\). Averaging the one-point multiplier over lifts recovers the root or nonroot multiplier above. Thus the calculation applies on each fixed \(19^a\)-cell, with the two counts normalized by their own means in that cell.

On the unconditioned \(v_7=2\) cell, the exact change in the mixed projection from adding \(163\) to \(19,271\) is
\[
 \left(1-\frac1{271^2}\right)\frac1{19}
 \sum_{h\bmod19}\left(\frac{T_h}{27\cdot19}\right)^2\gamma_h
 =-\frac{239142400}{19018872045963}.
\]
The full projection on that unconditioned cell is still positive because of the common \(19\)-component. In the \(h=11\) cell, the new negative coefficient gives the corresponding sufficient residual test: the full normalized covariance would be negative if the product of the two residual standard deviations were strictly below \(11857747/240004233267\). No such residual bound is established here.

## Reusable conductor selection and tail

For a finite panel of prime powers \(q_p=p^{k_p}\), compute the actual two periods
\[
 T_{p,1}=\operatorname{ord}_{q_p}(3^{1176}),\qquad
 T_{p,2}=\operatorname{ord}_{q_p}(5^{10584}).
\]
A new conductor is independent of the old panel if, on **each axis**, its period is coprime to the lcm of the old periods. For shared periods, fix on axis \(a\) the coordinate modulo
\[
 B_a=\operatorname{lcm}_{p\ne p'}\gcd(T_{p,a},T_{p',a}).
\]
After that conditioning, the remaining periods \(T_{p,a}/\gcd(T_{p,a},B_a)\) are pairwise coprime. At any prime dividing the periods, the exponent in \(B_a\) is their second-largest exponent, so at most one residual period still reads that prime. CRT now gives an exact product of the local sums conditional on the shared coordinates. Averaging those coordinates gives the coupled panel. For a label-pair calculation, retain the shared coordinates of both labels. This is the rule used above with the common \(3\)-coordinate and the independent \(271\)-period.

There is also a quantitative tail for the resulting **limiting projected coefficients**. For a label difference \(h=s-t\), the local pair kernel at depth \(k\) is
\[
 K_{p,k}(h)=1+\sum_{j=1}^k p^{-2j}c_{p^j}(h),
\]
where \(c_{p^j}\) is the Ramanujan sum. Indeed, away from the zero address the one-point multiplier is \((1+1/p)\) on even valuations and zero on odd valuations. Its Fourier coefficient at exact denominator \(p^j\) is
\[
 (1+1/p)\sum_{m\ge j}(-1)^m p^{-m}=(-1)^j p^{-j}.
\]
Projection keeps precisely the denominators through \(p^k\). Averaging the product of the kernels over the true shared label phases gives one plus the panel’s mixed coefficient.

Uniformly in the depths,
\[
 |K_{p,k}(h)-1|\le p^{-2}+p^{-1}1_{p\mid h}.
\]
Expanding this absolute majorant reduces the prime-collision terms to a squarefree divisor series. For each eligible \(e\), fixing the other three exponent indices gives
\[
 \Pr(e\mid s-t)\le 1/\operatorname{ord}_e(3^{1176}).
\]
On the dyadic shell where that order is in \([M,2M)\), the possible primes divide \(\prod_{m\le2M}(3^{1176m}-1)\), whose logarithm is \(O(M^2)\). Splitting at \(M^4\) and applying Mertens bounds the shell Euler product by a fixed power of \(\log(4M)\). The primes above \(Y_0\) in that shell have reciprocal sum \(O(M^2/(Y_0\log Y_0))\). For shells \(M\le\sqrt{Y_0}\), mark one such prime in the product and use the \(1/M\) order weight. For larger shells, sum the whole product with the same \(1/M\) weight. This proves
\[
 \text{tail from primes above }Y_0
   \ll Y_0^{-1/2}(\log(4Y_0))^{O(1)}.
\]
The depth tail at one prime is at most \(p^{-k-1}\) pointwise. Telescoping the products and using the same uniformly summable majorant gives total depth error \(O(\sum_p p^{-k_p-1})\).

This controls the mixed projection through arbitrary fixed panels and their successive limits. It gives no moving-modulus error on the integer window and no bound on the orthogonal covariance.

## Exact native replay

The replay checks the shared phase table and all three exact coefficients. It also constructs actual norm hits and odd-\(163\) vetoes in both directions, on both original slices with \(n\equiv11\bmod19\) and \(n\equiv0\bmod271\). The finite witnesses check arithmetic support, separately from the asymptotic height ranges.

Run `python3 -I -B check.py`. Exact coefficients and integer fixtures passed; independent proof review pending. Builds on #1932. Tail estimates concern successive fixed-paneled limits, not moving moduli.
