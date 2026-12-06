A native target restriction gives a **provably smaller, still positive all-inert projection**. On the original divided cell, discard the single residue \(n\equiv14\bmod43\) and keep the same labels. This retains \(42/43\) of the physical targets. The normalized limiting mixed projection decreases by **more than \(0.023248\)** and remains **greater than \(0.024035\)**. The comparison includes every omitted conductor and every prime-power digit.

The restriction also gives an exact reduction of the true residual covariance to the nonroot targets and 43 square-divided root branches. The sign of that residual remains open.

## Removing a common root without changing the other label laws

Keep the selected labels
\[
s=3^{1176i}+5^{d_0+10584j},\qquad d_0=8,\ 3536,
\]
in the two native height rectangles. Let \(C\) be the original short window on \(n\equiv r\bmod216\), \(r=71,179\), and \(n\equiv341\bmod343\). The counts \(U,V\) use the true Boolean tests \(b_2((n-s)/49)\). The argument also works when \(C\) is already restricted to any fixed \(19^a\)-cell. [Native height rectangles](https://github.com/Samsen879/a303656/pull/1819/files)

Both label families are identically \(14\bmod43\). Put \(p=43\) and
\[
 C^\times=C\cap\{n\not\equiv14\bmod p\}.
\]
On each retained residue the true one-label first moment is multiplied by \(1+1/p\), since the remainder is a \(p\)-unit. This multiplier is the same for every label in both families, so **normalizing by the new means leaves the other conductor profiles unchanged**. This holds for any fixed panel away from \(p\), even when its exponent periods read factors of the \(p\)-period. The argument conditions on the physical target and uses a constant multiplier on labels; it requires no independence of label phases. Refining the retained targets by further powers of \(p\) still gives the same multiplier. The first moments use fixed-modulus Selberg–Delange at the two literal shifted endpoints. [Selberg–Delange expansion](https://arxiv.org/abs/2010.12929)

Write \(G_C,G_\times\) for the old and retained limiting mixed projection coefficients, normalized by the respective products of means. Let \(F(s-t)\) be the product of the full kernels at all other eligible inert primes. Then the previous positive divisor expansion gives
\[
 1+G_\times=\mathbb E F(s-t),\qquad
 1+G_C=\mathbb E\!\left[F(s-t)K_p(s-t)\right].
\]
The label-pair law in both expectations is the same, including its \(19^a\)-tilt if that cell was fixed. Every cross difference is divisible by \(p\), so the exact kernel gives the pointwise bounds
\[
 (1-p^{-2})(1+p^{-1})
 \ \le\ K_p(s-t)=(1-p^{-2})\sum_{j=0}^{v_p(s-t)}p^{-j}
 \ \le\ 1+p^{-1}.
\]
Consequently
\[
 \boxed{\quad
 \frac{1+G_C}{1+1/p}\ \le\ 1+G_\times\
 \le\ \frac{1+G_C}{(1-p^{-2})(1+p^{-1})}.
 \quad}
\]
In particular,
\[
 G_C-G_\times\ \ge\ \frac{1805}{79507}(1+G_\times).
\]
Combining this with the previously certified \(G_C>0.04785\) gives
\[
 G_\times>\frac{21151}{880000}>0.024035,\qquad
 G_C-G_\times>0.023248.
\]
On every fixed \(19^a\)-cell the corresponding retained coefficient remains above \(0.0090829\), and above \(0.010197\) when \(n\equiv11\bmod19\).

This common-root restriction has a precise scope. For the unchanged label families, an additional inert prime is a common fixed root exactly when it divides
\[
 \gcd(3^{1176}-1,5^{3528}-1)
 =2^5\,7^3\,13\,29\,43\,73\,197\,1009\,3529.
\]
Indeed, constancy across each index requires the two step powers to be one, and equality across rectangles further requires \(5^{3536-8}=1\). Because \(10584=3\cdot3528\), the displayed gcd is sufficient as well. **The only new inert prime available by this common-fixed-root rule is \(43\)**. The factorization also shows that the common congruence stops at the first \(43\)-digit.

## Exact reduction of the actual residual

Split the deleted root targets into the \(p\) physical cells
\[
 B_j=C\cap\{n\equiv14+pj\bmod p^2\},\qquad 0\le j<p.
\]
On \(B_j\), a label can hit only if \(s\equiv14+pj\bmod p^2\). For such labels there is the exact test
\[
 b_2((n-s)/49)=b_2((n-s)/(49p^2)).
\]
Thus each branch uses the two shifted endpoints divided by \(49p^2\), and only the compatible labels. There is no approximation in this deletion and division.

The \(3\)-axis runs uniformly through the \(p\) lifts of the common residue, since \(3^{1176}\equiv560\bmod p^2\). This lift period is coprime to the \(19^a\) period on that axis. Therefore the first means on every \(B_j\), relative to those on \(C\), are \(p^{-1}+o(1)\) for each family. On \(C^\times\) they are \(1+p^{-1}+o(1)\). These statements use the physical short windows and fixed cells.

For a finite projection \(Q\) that includes the \(p^2\)-partition, write \(R_D(Q)\) for the covariance of the two orthogonal residuals on \(D\), normalized by the product of the means on \(D\). Then the finite-window law of total covariance gives an **exact** decomposition with physical cell probabilities and actual mean ratios as weights. At leading order those weights are
\[
 R_C(Q)=
 \left(\frac{p-1}{p}(1+p^{-1})^2+o(1)\right)R_{C^\times}(Q)
 +\sum_{j=0}^{p-1}\left(p^{-4}+o(1)\right)R_{B_j}(Q).
\]
For the full, unprojected covariance, the same weighted sum of within-cell covariances has the additional between-cell coefficient \((p-1)/p^2+o(1)\). This identifies the residual task on the retained targets and the compatible square-divided branches. The total root weight is \(p^{-3}\), but a uniform bound on the **normalized** root residuals would be needed to use that weight as a numerical error bar.

The projection comparison takes the physical-window limit for each fixed panel first, then the all-inert limit using the summable kernel tails. The finite residual identity needs no such interchange. Neither result determines the true centered sign or improves the global zero bound.

## Exact native replay

The script verifies the common-root classification, the lift, and the rational comparison. It constructs true norm hits on the retained targets and on the even root branch, as well as companion targets with an odd \(43\)-valuation for both labels. These finite witnesses check the arithmetic identities, separately from the asymptotic height ranges.

Run `python3 -I -B check.py`. Exact rational inequalities and native fixtures passed; independent proof review pending. Depends on #1938 for its explicit lower bounds.
