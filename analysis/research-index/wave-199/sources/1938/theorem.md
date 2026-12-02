The all-inert limiting projection has **strictly positive mixed covariance** on the divided \(v_7=2\) cell. Its normalized coefficient exceeds \(0.04785\). It also exceeds \(0.03255\) in every fixed \(19^a\)-cell when projecting over all the *other* inert primes. In the \(n\equiv11\bmod19\) cell, the lower bound is \(0.03369\), even though the smaller \(163,271\) projection there is negative.

The sign certificate comes from an exact positive divisor expansion. It accounts for every omitted inert prime and prime-power digit. It concerns the limiting projection of the true Boolean counts. The full centered covariance and the zero-event bound remain open.

## A positive divisor expansion

Keep the original short windows and slices \(71,179\bmod216\), and the divided cell \(n\equiv341\bmod343\). The selected labels are
\[
 s=3^{1176i}+5^{d_0+10584j},\qquad d_0\in\{8,3536\},
\]
in the two native height rectangles. Use the actual Boolean test \(b_2((n-s)/49)\). For each fixed refinement, the conditional means are obtained from the true norm count at both shifted quotient endpoints. Fixed-modulus Selberg–Delange, expanded to order greater than the short-window exponent plus two, justifies the limiting first-moment profiles. The exponent phases in those profiles come from their actual shared periods. [Native rectangle definitions](https://github.com/Samsen879/a303656/pull/1819/files) · [Selberg–Delange expansion](https://arxiv.org/abs/2010.12929)

Write \(h=s-t\) for a cross-label difference. At an eligible inert prime \(p\ge11\), the fixed-depth pair kernel for the two projected means is
\[
 K_{p,k}(h)=1+\sum_{j=1}^{k}p^{-2j}c_{p^j}(h).
\]
Here \(c_{p^j}(h)=p^j1_{p^j\mid h}-p^{j-1}1_{p^{j-1}\mid h}\), by subtracting the imprimitive additive characters from all characters modulo \(p^j\). Telescoping gives
\[
 \frac{K_{p,k}(h)}{1-p^{-2}}
 =1+\sum_{j=1}^{k-1}\frac{1_{p^j\mid h}}{p^j}
   +\frac{1_{p^k\mid h}}{p^k(1-p^{-2})}.
\]
In the full tower this becomes \(\sum_{j\ge0}p^{-j}1_{p^j\mid h}\).

Thus if \(G_\infty\) is the limiting mixed projection coefficient, normalized by the product of the two means,
\[
 \boxed{\quad
 1+G_\infty
   =\left(\prod_{\substack{p\ge11\\p\equiv3\bmod4}}(1-p^{-2})\right)
     \sum_{\substack{d\ge1\\p\mid d\Rightarrow p\ge11,\ p\equiv3\bmod4}}
       \frac{\Pr(d\mid s-t)}d .
 \quad} \tag{1}
\]
The probability is over the two native label phase laws, using the **complete common periods for that divisor**. The same identity holds conditional on a fixed physical \(19^a\)-cell, with \(19\) omitted from the product and series and the label laws tilted by the true \(19^a\) first-moment multipliers.

Every term of the divisor sum is nonnegative. This yields a certificate that avoids estimating the omitted collisions from above. Keep a finite collection of positive terms and bound the entire prefactor from below. The argument also gives the same lower bound on every finite prime-power panel containing the certified primes, since its terminal coefficient is at least the one in the full tower.

## Exact native certificate

I kept all squarefree divisors supported by these period components:
\[
 (19,127,163),\ (11,31,71,271),\ (23,67),\
 (43),\ (47),\ (59),\ (79),\ (83),\ (103),\ (107).
\]
The component lcm periods are pairwise coprime on each exponent axis. Within a component, I counted collisions with the common exponent indices. In particular, the \(19,127,163\) component has exact divisor sum \(97519820/95576517\). The \(43\)-component contributes \(44/43\), since both label families have the same fixed residue modulo \(43\).

For the prefactor, let \(B_-\) be its exact finite product through \(4000\), multiplied by \(15999/16000\). This is a lower bound. The omitted prime square reciprocals are bounded by the square reciprocals of the integers \(4003,4007,\ldots\). By convexity, each such reciprocal is at most the average of \(t^{-2}\) on its centered interval of length four. The resulting tail is at most \(1/16004<1/16000\), and \(\prod(1-x_i)\ge1-\sum x_i\).

In a fixed \(19^a\)-cell, the \(19\)-read weights reduce to \(1\) at the root and \(20\) elsewhere after averaging the higher lift digits. The reason is that the \(19\)-lift on the \(3\)-axis has valuation one at the first period, and none of the other retained periods has a factor \(19\). The \(127,163\) component still uses the same \(i\bmod3\) coordinate as the \(19\)-read. Its exact tilted divisor sum is

| \(n\bmod19\) | Tilted \(127,163\) sum |
|---|---:|
| Outside \(5,11,15\) | \(15131020/15091029\) |
| \(5\) or \(15\) | \(2829349004/2818668861\) |
| \(11\) | \(943083224/939556287\) |

Multiplying the exact component sums and \(B_-\) gives the following one-sided enclosures. In the conditional calculation the prefactor is divided by \(1-19^{-2}\).

| Physical conditioning | Certified lower bound for \(G_\infty\) |
|---|---:|
| Original divided cell | \(>0.04785\) |
| Every fixed \(19^a\)-cell, projecting over primes other than \(19\) | \(>0.03255\) |
| Such cells with \(n\equiv11\bmod19\) | \(>0.03369\) |

This is a sign reversal from the small negative panel to the all-inert projection on the same \(19\)-cell. It is also a restriction on conductor selection: a negative fixed-panel coefficient can give the wrong sign for the full projection even with exact shared phases and correct integer first moments.

## Explicit tail for two-sided enclosures

Equation (1) also gives a computable upper remainder. For a dyadic \(M\ge1\), set
\[
 Q_M=2^{16}M^2,\qquad E_M=64(1+\log Q_M).
\]
On the shell \(\operatorname{ord}_d(3^{1176})\in[M,2M)\), all supporting primes divide \(\prod_{m\le2M}(3^{1176m}-1)\), whose logarithm is less than \(3900M^2\). The full geometric Euler product over the possible shell primes is at most \(E_M\). One elementary verification splits at \(Q_M\): the logarithm of the part above \(Q_M\) is at most \(7800M^2/(Q_M\log Q_M)<1\). Below \(Q_M\), comparison with \(\zeta(1+1/\log Q_M)\) gives \(e^2(1+\log Q_M)\). For this comparison, \(\sum_{p\le Q}\log p/p\le\log Q+3\) follows from the prime factors of \(\lfloor Q\rfloor!\) and the dyadic binomial-coefficient bound \(\vartheta(Q)\le3Q\).

Fixing three exponent indices gives \(\Pr(d\mid s-t)\le1/\operatorname{ord}_d(3^{1176})\). Marking one possible prime above \(Z\) in the shell Euler product therefore bounds the part of the divisor series involving any prime above \(Z\) by
\[
 \sum_{M=1,2,4,\ldots}
 \frac{E_M}{M}\min\!\left(1,\frac{3900M^2}{Z\log Z}\right).
\]
For depth cutoffs, the same argument marks probability \(p^{-k-1}\) under the geometric Euler weights for an omitted power above \(p^k\). In a fixed \(19^a\)-cell, multiply these bounds by \(9/4\). Each normalized one-axis tilt is at most \(3/2\), since two thirds of its labels are nonroots modulo \(19\). These bounds prove convergence and supply an explicit upper remainder for a complete finite truncation. They are too loose at the small panel above to give a narrow numerical interval, so the numerical certificate uses the sharper one-sided product floor.

All limits here take the physical-window limit for each fixed panel first. There is no moving-modulus estimate or control of the true orthogonal covariance.

## Exact replay

The script recomputes the coupled divisor sums and verifies the three rational inequalities. It also constructs actual \(43^2\) norm hits and a companion target where both native labels have odd \(43\)-valuation, while preserving the low physical cell. The finite norm witnesses check arithmetic support independently of the asymptotic height ranges.

Run `python3 -I -B check.py`. Exact rational coefficients and literal norm/veto controls passed. Independent analytic review pending. This concerns iterated limiting projected covariance, not full covariance.
