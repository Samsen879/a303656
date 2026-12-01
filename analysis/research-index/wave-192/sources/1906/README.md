# Prove simultaneous four-prime valuation support for true native representations

On literal original short windows, exact shared exponent lifts at 7,11,19,31 (including the frozen 11 digit) give genuine b₂ support at ≫(log log X)^4 distinct joint even valuation vectors for a positive fraction of targets. Matched odd cells forbid these same selected labels. Root finite controls passed; analytic proof audit queued. No global zero-rate improvement.

I proved a **four-prime true support theorem** for the native \(b_2\) counts. In every original \(71/179\bmod216\) window, a positive proportion of actual targets have native representations at \(\gg(\log\log X)^4\) distinct joint valuation vectors. All four valuations, at \(7,11,19,31\), are even and grow with \(X\). On the matched odd cells the same selected labels give no true two-square hits.

The joint lift retains the shared exponent phases. In particular, \(11\) has an extra frozen digit on the \(3\)-axis. The \(5\)-axis supplies that digit by a literal congruence, without an independence assumption.

### Statement and native selection

Use either of the [original native exponent rectangles](https://github.com/Samsen879/a303656/pull/1819), in the physical window \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/(\log X)^A\), and fix \(r=71\) or \(179\bmod216\). Write \(L=\log X\), and set
\[
 \mathcal P=\{7,11,19,31\},\qquad P_0=\prod_{p\in\mathcal P}p=45353.
\]
For integers \(k_p\ge1\), take
\[
 W=\prod_{p\in\mathcal P}p^{2k_p}\le L^{1-\varepsilon},
 \qquad Q=P_0^2 W .
\]
Let \(S\bmod Q\) be any lift of one of the \(45\) simultaneous base patterns
\[
       S\equiv3^{8i_0}+5^8\bmod p\quad(p\in\mathcal P),
       \qquad i_0\bmod45.
\]
Select the actual labels \(s=3^c+5^d\) in the rectangle that satisfy \(s\equiv S\bmod Q\). Uniformly in the allowed depths and phases, there are \(N\asymp L^2/W\) such labels.

The orders of \(3^8\bmod p\) are \(3,5,9,15\), and the valuations of \(3^{8\operatorname{ord}_p(3^8)}-1\) are \(1,2,1,1\), respectively. At \(7,19,31\), both original \(d\)-phases give \(5^d\equiv5^8\bmod p\). At \(11\), choose the additional condition
\[
                    5^d\equiv S-3^{8i_0}\pmod{121}.
\]
This is one class modulo \(55\): \(5\) has order \(55\bmod121\) and reaches every lift of its residue modulo \(11\) in this coset. Since \((55,216)=1\), it is compatible with either original \(d\)-phase and retains \(\asymp L\) choices of \(d\). For each such \(d\), lift \(c/8\) separately at all four primes. The base-order constraints share factors but already agree at \(i_0\bmod45\). The extra prime-power periods are pairwise coprime and coprime to \(45\). CRT therefore gives one class for \(c/8\) of period
\[
              45\prod_{p\in\mathcal P}p^{\,2k_p+2-\nu_p}
               \asymp W,\qquad (\nu_p)=(1,2,1,1).
\]
That proves the claimed count of labels without enumerating a growing product period.

In the **even cell** \(n\equiv S+W\bmod Q\), all selected remainders have the exact joint valuation vector \((2k_p)_p\). In the matched cell \(n\equiv S+11W\bmod Q\), the \(11\)-valuation is \(2k_{11}+1\), so all these \(b_2\) hits are impossible. In the even cell the following stronger count is available:
\[
                  K(n)=\sum_{s\ {\rm selected}}\kappa((n-s)/W).
\]
Each counted quotient certifies a genuine two-square hit for \(n-s\), and \(\kappa(n-s)\) itself is zero for these selected labels.

### Uniform bound on the true pair moment

On the even row, for each \(s\) the quotient has literal endpoints \((x-s)/W,(x+Y-s)/W\). It lies in a unit progression modulo \(216P_0^2\), is \(1\bmod4\), and is \(1\bmod P_0^2\). The modulus is fixed. The true \(\kappa\) first moment in these progressions therefore gives \(\mathbb E K\asymp N/\sqrt L\), uniformly in the specified depths and windows. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

For distinct selected labels \(s,t\), the actual quotient pair has two sieve roots except at primes dividing \((t-s)/W\). The pair upper sieve on the literal row gives
\[
 \mathbb E\!\left[\kappa((n-s)/W)\kappa((n-t)/W)\right]
       \ll L^{-1}\prod_{\ell\mid(t-s)/W,\ \ell\nmid216P_0}(1+C/\ell).
 \tag{1}
\]
One can use the square root of the actual row length divided by \(L^5\) as divisor cutoff. Omitting collision primes in the fixed dimension-one denominator costs at most the displayed product. Each residue count uses the two endpoint floors.

Here is the uniform arithmetic estimate that keeps the average of (1) bounded. Put \(a=3^{360}\). For squarefree \(e\) coprime to \(216P_0\), let \(r_0(e)\) be \(\operatorname{ord}_e(a)\) with all \(\mathcal P\)-prime powers removed. Fix \(d\) and the other label. The remaining \(c\)-fiber is a progression whose step multiplies \(360\) by a \(\mathcal P\)-supported integer. Its multiplicative order modulo \(e\) is still divisible by \(r_0(e)\). Thus the native collision proportion is at most
\[
                        \frac1{r_0(e)}+O(W/L).
 \tag{2}
\]
This uses the actual \(d\)-dependent lift of \(c\).

To sum the first term in (2), group by dyadic \(V\le r_0(e)<2V\). For a prime \(\ell\) in such a denominator, write \(\operatorname{ord}_\ell(a)=bm\) with \(b\) supported on \(\mathcal P\) and \(m\le2V\). Then \(\ell\equiv1\bmod b\) and \(\ell\mid\prod_{m\le2V}(a^{bm}-1)\), whose logarithm is \(O(V^2b)\).

- For \(b\le(\log(4V))^4\), combine these products. Their logarithmic size is \(V^2(\log(4V))^{O(1)}\), so splitting the primes at \((4V)^4\) and using Mertens bounds the corresponding Euler weight by a power of \(\log(4V)\).
- For larger \(b\), there are \(O(V^2b)\) possible prime divisors. Distinct multiples in \(\ell=1+jb\) give reciprocal weight \(O((\log(4V)+\log b)/b)\). These weights sum to \(O(1)\), since \(\sum_{b\ {\cal P}\text{-supported}}b^{-1/2}<\infty\).

Thus the Euler weight in a shell is polynomial in \(\log(4V)\), summable against \(1/V\). For the finite-fiber term, truncate primes at \(L^4\). Its cost is \(O((W/L)(\log L)^{O(1)})=o(1)\). Larger primes dividing a nonzero difference have negligible reciprocal sum. This proves the required uniform average in (1).

Equal numerical labels contribute only \(O(N/\sqrt L)\); the native height separation makes each rectangle injective. Consequently
\[
             \mathbb E K^2\ll N^2/L+N/\sqrt L .
\]
Paley–Zygmund gives a uniform positive proportion of the **actual even row** with \(K(n)\gg L^{3/2}/W\).

### Many depths on the same actual targets

For each fixed vector, the even cells over \(S\) are disjoint. They cover \(45/P_0\) of the base row asymptotically, since \(S\mapsto S+W\) permutes the allowed base patterns and all their lifts. Therefore each permitted depth vector gives genuine hits on a uniformly positive proportion of the original base window.

Choose all four \(k_p\) in \([J,2J]\), where
\[
             J=\left\lfloor\frac{(1-\varepsilon)\log L}
                                  {4\sum_{p\in\mathcal P}\log p}\right\rfloor.
\]
There are \(\asymp(\log L)^4\) choices and all satisfy the height restriction. Summing their actual hit indicators shows that a positive proportion of targets hit a positive fraction of those vectors. A numerical label cannot account for two different vectors at the same target. This proves the simultaneous support claim without a joint-independence assumption. The odd-cell zero assertion remains specific to the selected labels.

### Exact replay

This standard-library JavaScript checks the lift at both native \(d\)-phases, including the extra \(11\)-digit, and constructs actual even and odd witnesses at both physical residues. The even witness has a primitive sum-of-two-squares cofactor. The replay checks the arithmetic gates; the positive-proportion claim comes from the moment proof above.

Run `node check.js` in this directory.

Executed output:

```text
2056894609 3045426146006187795
100787835841 193432120610003017440
```
