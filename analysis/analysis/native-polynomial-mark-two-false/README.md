# Construct main-scale true false/false targets with polynomial inert marks

Short-window semilinear prime sieve gives a main-scale actual false/false population for native pairs with polynomial marks. On two of four configurations the original weight is positive; the remaining companion-size concentration is unbounded, so no certified weighted main-order subtraction or global result. Exact fixture replay passed, analytic audit queued.

I proved that a polynomial-mark construction produces \(\gg T/\log X\) **genuine false/false targets** per native cross-rectangle pair. At the original Selberg cutoff, the weight is bounded below on two of its four possible configurations. On the other two, small weight forces explicit constraints on the companion prime sizes. I did not bound the mass of those constraints, so the construction gives a route to a main-order subtraction, but no certified subtraction or new exception bound yet.

### Actual false/false count

Use the [original native label rectangles](https://github.com/Samsen879/a303656/pull/1819), \(s<t\), \(h=t-s\), and either \(71\) or \(179\bmod216\) cell, including its \(n\equiv0\bmod7\) refinement. Write \(L=\log X\), \(T=|C\cap I|\), and \(I=(x,x+Y]\subset[X/2,X]\) with \(Y\ge X/L^A\). Keep the original \(D=\lfloor\sqrt T/L^5\rfloor\).

Choose inert primes \(p,q\nmid Mh\), where \(M\) is the fixed cell modulus, in the bands
\[
 .490\le\log_X p\le .491,\qquad
 .012\le\log_X q\le .013,
 \qquad m\le X^{.001},\quad \kappa(m)=1 .
\]
Read the left remainder as \(n-s=mpP\), with \(P\) an inert prime, and force \(q\mid n-t\). There are \(\gg T/L\) distinct actual targets for which \(v_q(n-t)=1\) and every inert factor of \((n-t)/q\) exceeds \(z=X^{.240}\). The bound is uniform over the native cross-pairs and windows.

Here is the distribution calculation. Fix \(p,m\) and count the genuine prime \(P\) in
\[
                 (x-s)/(mp)<P\le(x+Y-s)/(mp).
\]
The scale is \(U=X/(mp)\ge X^{.508}\), and the cell fixes a reduced class modulo \(M\). The condition \(q\mid n-t\) fixes a reduced class modulo \(q\). For each inert \(\ell<z\) outside \(Mq\), sieve out the root \(mpP=h\bmod\ell\). When \(\ell\mid h\) the root is zero and is already impossible for \(P\); one may exclude an arbitrary nonzero class there to get a uniform **lower** sieve. This gives local sieve density \(1/(\ell-1)\). Use semilinear level \(X^{.2405}\). The lower sieve is positive since the level exceeds \(z\) by a fixed power, and the full progression modulus is at most \(M X^{.2535}\), below \(U^{1/2}\) by a fixed power. Apply Bombieri–Vinogradov to the maximum error at both endpoints, **summed over \(q\) and the sieve divisor**. The multiplicity of a modulus is at most its divisor count, which costs a logarithmic factor by Cauchy–Schwarz using the trivial progression bound. The result for fixed \(p,m\) is \(\gg Y/(mpL^{3/2})\). [Iwaniec, *The half dimensional sieve*](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/29/1/100981/the-half-dimensional-sieve), [Nath and Xie, §3](https://arxiv.org/html/2501.16723v3)

The \(q^2\)-addresses removed to enforce \(v_q=1\) cost
\[
 O\!\left(\frac{Y}{mp}\sum_q q^{-2}+\#\{q\}\right)
       =o\!\left(\frac{Y}{mpL^{3/2}}\right);
\]
this step needs no prime distribution at modulus \(q^2\). Summing over \(p,m\) uses a positive inert-prime harmonic mass in the \(p\) band and \(\sum_{m\le X^{.001}}\kappa(m)/m\asymp\sqrt L\). The left factorization uniquely specifies \(p,P,m\), and \(q\) is the unique inert prime below \(z\) on the right. Thus the sum counts distinct targets. A further \(O(Y/z+\sqrt X)=o(T/L)\) deletion removes targets with an inert square factor above \(z\) on the right.

Both remainders now have a literal odd inert valuation, so both true \(b_2\) values vanish. Since \((n-t)/q\equiv3\bmod4\), it has an odd number of inert factors. Their sizes force exactly **one or three**, all distinct.

### Where the original weight can be small

Let \(\alpha=\log p/\log D,\ \beta=\log q/\log D\), and let \(R\) be the number of right companion primes below \(D\). The prime \(P\) is above \(D\), and \(p\) times any other mark exceeds \(D\). The bounded-mark expansion of the **original** Selberg polynomial is therefore
\[
 \Lambda_D=\Psi_{\rm right}-(1-\alpha)+o(1).
 \tag{1}
\]
Here \(\Psi_{\rm right}\) is the alternating sum of \((1-\log d/\log D)_+\) over products of the right marks below \(D\). This follows from the exact optimal coefficients
\[
 \lambda_d=\mu(d)\prod_{\ell\mid d}(1-g_\ell)^{-1}
                 \frac{G_d(D/d)}{G(D)}.
\]
For polynomial \(D/d\), the uniform logarithmic denominator asymptotic gives the ramp. For smaller \(D/d\), monotonicity bounds the coefficient by \(O(\eta)\) when \(D/d\le X^\eta\), and then \(\eta\downarrow0\). There are at most five marks, so the error is uniform. [De la Bretèche and Tenenbaum, *Remarks on the Selberg–Delange method*](https://arxiv.org/abs/2010.12929)

| \(R\) | Original-cutoff consequence |
|---|---|
| \(0\) | \(\Lambda_D=\alpha+\beta-1+o(1)\), bounded away from zero since \(pq\ge X^{.502}\). |
| \(1\) | There is exactly one right companion in total. Small weight forces the product strip described below. |
| \(2\) | The third companion exceeds \(D\). The product of the right marks below \(D\) is at most \(X/D\), so their alternating ramp is \(O(\log L/L)\). Hence \(\Lambda_D=-(1-\alpha)+o(1)\), bounded away from zero. |
| \(3\) | Small weight forces three pair-sum constraints, described below. |

More precisely, fix \(0<\delta<10^{-3}\). In the \(R=1\) case, with companion \(Q\), \(|\Lambda_D|<\delta\) implies
\[
                 |\log(pqQ/D^2)|\le(\delta+o(1))\log D .
 \tag{2}
\]
Indeed the right ramp is \((\beta+\log Q/\log D-1)_+\). Three companions with only one below \(D\) are impossible because the two above \(D\), combined with the other factors, would exceed \(X\).

For \(R=3\), put \(\gamma_i=\log Q_i/\log D\) and \(f(w)=\min(\beta,(1-w)_+)\). The right ramp is
\[
 \Psi_{\rm right}=\beta-\sum_i f(\gamma_i)
                         +\sum_{i<j}f(\gamma_i+\gamma_j).
\]
If any \(\gamma_i>1-\beta\), the terms involving that vertex have zero pair contribution, and \(\Psi_{\rm right}\le0\). In checking this, three such vertices are impossible by the product bound. Consequently, small weight requires all three singles to contribute \(\beta\), and every pair to satisfy
\[
            f(\gamma_i+\gamma_j)\ge 1-\alpha-\delta-o(1).
 \tag{3}
\]
At least one pair is unsaturated, since \(\beta-(1-\alpha)\ge .004-o(1)\). In particular \(\max_i Q_i\le X^{.252+o(1)}\) in this critical case.

The precise remaining estimate is an upper bound for the actual count in (2) and (3) that leaves a positive fraction of the proved \(\gg T/L\) count outside them. Outside those strips the original square contributes at least a fixed positive multiple of \(\delta^2\) per target. The issue is the joint count with \(P\) and the real companion factors in the same target window, rather than the availability of raw false/false points. For example, a direct further progression restriction by \(qQ_i\) in (3) can reach \(X^{.265+o(1)}\), beyond the guaranteed square-root level \(X^{.254}\) for \(P\).

### Exact finite control

This standard-library JavaScript uses actual native first-phase tags, factors both remainders, and evaluates the original hard-cutoff polynomial by integer arithmetic. The finite checks certify the Boolean outcomes and the exact weight; the exponent bands in the theorem are asymptotic.

Run `node check.js` in this directory.

Executed output, with \(\Lambda_D\) scaled by \(10^6\) and truncated toward zero:

```text
71 50040359 [787,63079] [19,167] -351724
71 50162183 [883,56359] [7,960691] -169656
179 50059475 [823,60343] [43,9059] 38604
```
