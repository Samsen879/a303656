# Prove a growing-depth crossover for actual native two-square hits

Uniformly through 7^(2k)≤(log X)^(1−ε), two same-prefix target cells have opposite true b₂ behavior for one exact native label family; κ vanishes in both. Positive proportion of original-window targets exhibit genuine hits at ≫log log X distinct even depths. No global zero-rate or signed covariance claim. Root exact controls passed; independent proof queued.

I proved a **growing-depth crossover for the true two-square indicator** on the native labels. For every \(7^{2k}\le(\log X)^{1-\varepsilon}\), two target cells agreeing modulo \(216\cdot7^{2k}\) have opposite behavior on the same selected label family. The odd cell has no \(b_2\) hits from those labels. In the even cell, a uniformly positive proportion of actual targets have \(\gg(\log X)^{3/2}/7^{2k}\) genuine hits. The primitive indicator \(\kappa\) vanishes on both cells for these labels.

Summing over the refinements shows that a positive proportion of targets in each original \(71/179\bmod216\) window have genuine native representations at \(\gg\log\log X\) **distinct even \(7\)-adic depths**. This is an actual integer result. It does not establish a zero-rate bound for the full label family or a sign for the projected covariance.

### Moving native cells

Use either [original native exponent rectangle](https://github.com/Samsen879/a303656/pull/1819). Write \(L=\log X\), fix \(0<\varepsilon<1\), and take \(k\ge1\) with \(W=7^{2k}\le L^{1-\varepsilon}\). Put \(Q=49W\). For every \(S\bmod Q\) with \(S\bmod7\in\{1,5,6\}\), retain the actual labels \(s=3^c+5^d\) satisfying \(s\equiv S\bmod Q\).

This selection keeps \(\asymp L^2/W\) labels, uniformly in \(S,k\). Indeed \(5^d\equiv4\bmod7\) in both native exponent phases. For each permitted \(d\), the congruence
\[
                    3^c\equiv S-5^d\pmod Q
\]
has exactly one solution for \(c/8\bmod 3\cdot7^{2k+1}\). The order of \(3^8\) modulo \(7\) is \(3\), and \(v_7(3^{24}-1)=1\). Thus its subgroup modulo \(Q\) is the full lift of its three residues modulo \(7\). The \(d\)-axis remains free, and each \(d\)-fiber contains \(\asymp L/W\) actual \(c\)'s.

In the same original window \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\), fix \(n\equiv r\bmod216\), \(r=71\) or \(179\). Compare
\[
 C_{\rm even}:\ n\equiv S+W\pmod Q,\qquad
 C_{\rm odd}:\ n\equiv S+7W\pmod Q .
\]
Every retained remainder has valuation \(2k\) or \(2k+1\), respectively. The odd cell therefore has no true \(b_2\) hit from the retained labels. On the even cell count
\[
                     K(n)=\sum_s\kappa((n-s)/W).
\]
Each counted quotient gives a true \(b_2(n-s)=1\), since \(W\) is an even power of an inert prime.

### Why the second moment is uniform in depth

For each retained \(s\), the divided endpoints are \((x-s)/W,(x+Y-s)/W\). The quotient lies in a fixed progression modulo \(216\cdot49\), is a unit there, and is \(1\bmod4\). The fixed-modulus true \(\kappa\) first moment gives \(\mathbb E K\asymp N/\sqrt L\), where \(N\asymp L^2/W\) is the retained label count. This is uniform because \(\log(X/W)\sim L\), the divided window still has relative length at least \(L^{-A}\), and there are only finitely many quotient classes. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

For distinct \(s,t\), the pair upper sieve on the literal quotient progression gives
\[
 \mathbb E\!\left[\kappa((n-s)/W)\kappa((n-t)/W)\right]
 \ll \frac1L\prod_{\ell\mid (t-s)/W}(1+C/\ell).
 \tag{1}
\]
At the available inert primes, the two roots collide exactly when \(\ell\mid(t-s)/W\). The sieve cutoff can be taken as the square root of the actual row length divided by \(L^5\). The denominator lower bound follows from the fixed dimension-one denominator by omitting the collision primes: their omission costs at most the product in (1). The row error uses the two actual endpoints.

The new point is that the average of the product in (1) stays bounded while the \(c\)-stride grows. Here is the order estimate used to prove it.

Let \(a=3^{24}\). For squarefree \(e\) coprime to \(21\), let \(r_0(e)\) be \(\operatorname{ord}_e(a)\) with its \(7\)-power removed. The \(c\)-stride in each retained fiber has base \(a^{7^{2k+1}}\), whose order remains a multiple of \(r_0(e)\). Fix all indices except one \(c\) in that fiber. The proportion with \(e\mid(t-s)/W\) is at most
\[
                         \frac1{r_0(e)}+O(W/L).
 \tag{2}
\]
This retains the dependence of the lifted \(c\)-phase on \(d\).

For completeness, the Euler weight of primes whose stripped order is at most \(2V\) is polynomial in \(\log(4V)\), uniformly in the removed \(7\)-powers. If
\(\operatorname{ord}_\ell(a)=7^b m\), \(m\le2V\), then
\[
 \ell\mid\prod_{m\le2V}(a^{m7^b}-1),\qquad
 \ell\equiv1\bmod7^b .
\]
The logarithm of the product is \(O(V^2 7^b)\). For \(7^b\le 7\log(4V)\), combine the products, split the prime sum at \((4V)^4\), and use Mertens below the split. For higher \(b\), there are \(O(V^2 7^b)\) possible prime divisors, and the distinct multiples in \(\ell=1+j7^b\) give reciprocal sum \(O((\log(4V)+b)/7^b)\). The latter bounds sum to \(O(1)\). Therefore the total divisor weight \(\prod_{\ell\mid e}C/\ell\) in a stripped-order shell \(V\le r_0(e)<2V\) is at most a power of \(\log(4V)\). The \(1/V\) part of (2) sums over the dyadic shells.

For the finite-fiber error in (2), first truncate the Euler expansion at primes \(\ell\le L^4\). It costs only \(O((W/L)(\log L)^{O(1)})=o(1)\). For nonzero differences, the omitted reciprocal sum is \(O(L^{-3})\). This proves the uniform averaged bound in (1). Equal numerical labels use the genuine first moment and contribute \(O(N/\sqrt L)\). Hence
\[
              \mathbb E K^2\ll N^2/L+N/\sqrt L.
\]
Since \(N/\sqrt L\to\infty\) uniformly in the stated range, Paley–Zygmund gives a fixed positive proportion of the **actual even cell** with \(K(n)\gg N/\sqrt L\).

For each fixed depth, the even cells over \(S\) are disjoint and cover the three target residues \(1,5,6\bmod7\) within the base cell. Each therefore contributes to a uniform positive proportion of the base window. Summing the hit indicators over the upper half of the allowed depths shows that a positive proportion of the base targets hit a positive fraction of those depths. Hits at different depths use different numerical labels because a given remainder has a unique \(7\)-adic valuation. The odd-cell assertion is only for its selected labels; other native labels can still represent those targets.

### Exact native replay

This verifies the two exponent-phase lifts and constructs genuine even and odd witnesses in the same physical windows. The primitive cofactor in the even witness is a coprime sum of squares, so it has no inert prime factor. The finite check verifies the exact arithmetic gates; the positive-proportion statement is proved above.

Run `node check.js` in this directory.

Executed output:

```text
1 2311 125 851
2 28722 125 38924
3 264020 125 896081
```
