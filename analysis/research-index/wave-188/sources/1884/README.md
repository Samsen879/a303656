# Sharpen the native polynomial-mark false/false construction

Two inert left marks plus split prime yield genuine main-scale false/false targets. Averages off the low-weight two-companion cases, leaving three-companion mass unresolved. No certified weighted main-order deduction or global improvement. Root exact branch controls passed; proof audit queued.

Changing the left remainder to **two inert marks and one split prime** removes the one-companion obstruction from the previous construction. This new family still gives \(\gg T/\log X\) genuine false/false targets. At the original cutoff, configurations with zero or one right companion below the cutoff have a definite negative Selberg polynomial. I also bounded the low-weight two-companion configurations by \(O(\sqrt\delta\,T/\log X)\) after averaging over the native label pairs, where \(\delta\) is the weight threshold.

The only unresolved configuration for this construction has **three** right companions below the cutoff. I did not prove that it leaves enough weight for a main-order subtraction, so the centered covariance and exception bound are unchanged.

### The new family and its exact cutoff structure

Use the [original native rectangles](https://github.com/Samsen879/a303656/pull/1819), \(s<t\), \(h=t-s\), and either \(71\) or \(179\bmod216\), including the \(n\equiv0\bmod7\) refinements. Let \(M\) be the fixed cell modulus, \(T=|I\cap C|\), \(L=\log X\), and \(D=\lfloor\sqrt T/L^5\rfloor\). Retain the literal window \(I=(x,x+Y]\subset[X/2,X]\), \(Y\ge X/L^A\).

Choose distinct inert \(p_1,p_2,q\nmid Mh\) and a split-supported \(m\) in the bands
\[
 \log_X p_1\in[.489,.490],\quad
 \log_X p_2\in[.001,.0015],\quad
 \log_X q\in[.012,.013],\quad m\le X^{.0005}.
\]
Set \(n-s=mp_1p_2P\), with \(P\) a split prime. Impose \(v_q(n-t)=1\) and require all other inert factors of \(n-t\) to exceed \(X^{.240}\).

The lower count uses the semilinear sieve over \(P\) in the exact interval
\[
       (x-s)/(mp_1p_2)<P\le(x+Y-s)/(mp_1p_2).
\]
For fixed \(m,p_1,p_2\), its scale is at least \(X^{.508}\). The condition \(q\mid n-t\) gives a reduced progression for \(P\) modulo \(q\), and the target cell gives its reduced class modulo \(M\), including the split class modulo \(4\). Exclude one nonzero residue modulo each available inert prime below \(X^{.240}\). If the actual bad root is already impossible, pad with an arbitrary nonzero residue to preserve a uniform lower sieve. The level \(X^{.2405}\) gives a positive semilinear lower function. The full moduli \(Mqd\le M X^{.2535}\) lie below the square-root level \(X^{.254}\) by a fixed power. Bombieri–Vinogradov applies to the errors at **both** endpoints summed over \(q,d\); divisor multiplicity costs only logarithmic factors. [Iwaniec, *The half dimensional sieve*](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/29/1/100981/the-half-dimensional-sieve), [Nath and Xie, §3](https://arxiv.org/html/2501.16723v3)

The count for fixed \(m,p_1,p_2\) is \(\gg Y/(mp_1p_2L^{3/2})\). Removing the \(q^2\) addresses by direct progression counts costs \(o\) of that amount. Summing the two inert-prime harmonic bands and the split-supported harmonic sum over \(m\) gives \(\gg T/L\). The left factorization specifies \(p_1,p_2,P,m\) uniquely, and the right side specifies \(q\) uniquely as its only inert prime below the sifting threshold. The remaining right inert factors number one or three by parity and the height bound. Repeated companions cost \(O(Y/X^{.240}+\sqrt X)=o(T/L)\) by square-multiple counting. On every retained point **both true \(b_2\) values are zero**.

To evaluate the original polynomial, write \(a=\log p_2/\log D\), \(b=\log q/\log D\), and \(\gamma_i=\log Q_i/\log D\) for the right companions \(Q_i<D\). The exact optimal coefficient formula gives the alternating logarithmic ramp up to uniform \(o(1)\), as in the previous construction. The three common marks satisfy \(p_1p_2<D,\ p_2q<D,\ p_1q>D\), and their ramp is \(-a\). In every term containing a companion, \(p_1Q_i>D\), so the only remaining left and right marks in that term are \(p_2,q\). Consequently the original polynomial satisfies
\[
 \Lambda_D=-a-\sum_i F(1-\gamma_i)
                  +\sum_{i<j}F(1-\gamma_i-\gamma_j)+o(1),
 \qquad
 F(t)=(t)_+-(t-a)_+-(t-b)_++(t-a-b)_+ .
 \tag{1}
\]
There are no triple terms because three companions exceed \(D\) in product. The function \(F\) is nonnegative, bounded by \(a\), and supported on \(0<t<a+b\). With zero or one companion below \(D\), (1) gives \(\Lambda_D\le-a+o(1)\). This removes the entire previous single-companion critical strip.

### The low-weight two-companion count

Fix \(0<\delta<10^{-4}\), and suppose exactly two companions \(Q_1,Q_2\) are below \(D\) and \(|\Lambda_D|<\delta\). The third companion \(R\) is above \(D\). By (1) the pair term must satisfy \(F(1-\gamma_1-\gamma_2)\ge a-\delta-o(1)\). On the descending side of \(F\) this forces
\[
 D^{1-\delta-o(1)}\le qQ_1Q_2\le X/D.
\]
It follows that the split-supported remainder \(m'=(n-t)/(qQ_1Q_2R)\) is at most \(X^\delta\) for sufficiently large \(X\).

Now fix the marks and cofactors and write
\[
 A=mp_1p_2,\qquad B=m'qQ_1Q_2,\qquad AP-BR=h.
\]
Here \(AB\le X^{.492}X/D=X^{.992+o(1)}\). With \(g=(A,B)\), the two genuine primes \(P,R\) run on affine forms over a row of length \(Yg/(MAB)+O(1)\), using the two original endpoints. The ordinary two-prime upper sieve on that row costs
\[
 \ll \frac{Yg}{AB L^2}\prod_{\ell\mid ABh}(1+C/\ell).
\]
The length is a fixed positive power of \(X\). Away from \(ABhM\) the two roots are distinct; any incompatible progression contributes zero.

The inert marks contribute bounded harmonic sums over their polynomial bands. The fixed-phase exceptions cost a bounded factor, and \(g\) is a split-supported divisor of \(h\). Use \(g=\sum_{d\mid g}\varphi(d)\) and write \(d\mid m,m'\). The weighted split harmonic sums then cost \(O(\sqrt L\sqrt{1+\delta L})\), and the common-divisor sum is bounded by \(\prod_{\ell\mid h}(1+C'/\ell)\). Its native pair average is bounded: expand the product, free one exponent to get a collision bound \(1/\operatorname{ord}_e(3^8)+O(1/L)\), and group the denominators by dyadic order. In order shell \(V\), their support divides \(\prod_{j<2V}(3^{8j}-1)\), so the Euler weight is polynomial in \(\log V\) against the \(1/V\) collision factor. For the finite-label error first cut the primes at \(L^4\); larger prime divisors of a nonzero \(h\) have negligible reciprocal sum. Thus the native average of the critical count is
\[
             O\!\left((\sqrt\delta+o(1))\,T/L\right).
\]
This pays the two-companion low-weight case by taking \(\delta\) small after fixing the bands.

The remaining three-companion low-weight case must have at least one pair
\[
                   D/(p_2q)<Q_iQ_j<D.
\]
Both primes in such a pair lie between \(X^{.240}\) and \(X^{.260+o(1)}\). The switch above loses its short progression there because the remaining companion is also below \(D\). A bound for the actual three-companion count on the small-value set of (1) is the input still needed for a subtraction.

### Exact replay

This uses literal native first-phase tags and genuine integer factorizations. It verifies the hard ramp identity by comparing rational products, without floating-point logarithms. The finite two-companion fixture has **exactly zero ramp**, so the count estimate for that case cannot be replaced by a pointwise positivity assertion. This checks the ramp identity; the uniform \(o(1)\) comparison with the exact Selberg coefficients is the analytic step above.

Run `node check.js` in this directory.

Executed output:

```text
71 122714423 0 [7,911] [11,41659] -1
179 139932323 1 [7,911] [19,2399] -1
179 413566523 2 [7,1091] [11,19,71,24943] 0
179 149051195 3 [7,967] [11,71,271,499] -1
```
