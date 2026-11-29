# A source-level obstruction to common polynomial G1 thresholds

Let \(\mathcal P=\{p:p\text{ prime},\ p\equiv1\bmod4,\ p\ne5\}\). For \(p\in\mathcal P\), let \(D(p)\) be the supremum of the bad residuals in the following restricted source family (zero if none). For \(q\in\mathcal P\setminus\{p\}\), \(u\) a power of two, set \(r=upq,\ n=r+2\). The source at label \((0,0)\) is a true two-square norm. Call it bad if no other actual label with positive residual \(R\) can give a proper \(h=\gcd(r,R)\), \(1<h<\min(r,R)\), capturing at least one of \(p,q\). This is the G1 odd-kernel capture predicate on this exact two-kernel source, with the usual restriction to both axes relaxed to allow even a single-axis partner. Neither \(h\) nor \(r/h\) is required to be P1 or a norm; the stronger F rule can also fail but is not needed here.

For every **shared fixed** \(A,C>0\),
\[
\#\{p\in\mathcal P:p\le X,\ D(p)\le Cp^A\}=O_{A,C}((\log X)^2).
\]
In particular, a common polynomial threshold for all these sources cannot hold on a positive-density family of split primes. This does not rule out choosing a different source for the same target \(n\).

## Proof

For \(M>3\), multiply all nonzero weight differences
\[
P(M)=\prod_{a,b\ge0:\ 2<3^a+5^b<M}(3^a+5^b-2),
\]
counting labels separately. If distinct \(p,q\le X\) both avoid the prime support of \(P(uX^2+3)\), then all other positive residuals at \(n=upq+2\) miss both primes. Indeed mod \(p\) and \(q\) each residual equals the negative of its nonzero weight difference in the product. Thus every common gcd divides \(u\), leaving both odd split prime valuations in the quotient. The source is bad, for both \(p\) and \(q\), including when a partner may change only one axis.

Choose the least power of two at least \(\max(1,CX^A)\). Then both such bad residual thresholds exceed \(Cp^A,Cq^A\). At most one prime among those missing from the product can be good. At height \(M=uX^2+3\) there are \(O_{A,C}((\log X)^2)\) weight differences; each contains only \(O_{A,C}(1)\) distinct prime factors \(\ge\sqrt X\). Thus there are \(O_{A,C}((\log X)^2)\) good primes in \([\sqrt X,X]\). Iterating the square-root ranges sums a geometric series in squared log size.

There is also a quantitative boundary. Put \(L=\log M\). Replacing the set \(3^a+5^b<M\) by the box \(\max(a\log 3,b\log 5)\le L\) changes only \(O(L)\) boundary terms of size \(O(L)\); each summand equals \(\max(a\log3,b\log5)+O(1)\). The Riemann sum gives
\[
 \log P(M)=\frac{2}{3\log3\log5}L^3+O(L^2).
\]
For fixed \(\gamma>0\), choose \(u\ge\exp(\gamma X^{1/3})\) as the least such power of two. Then \(L=\gamma X^{1/3}+O(\log X)\). The same absent-prime argument shows all but at most one good prime entering the support. Primes below \(X/(\log X)^2\) contribute \(o(X/\log X)\); each remaining prime costs \((1-o(1))\log X\) in the log product. Dividing by the [fixed-progression prime count](https://personal.math.ubc.ca/~gerg/papers/downloads/EBPAP.pdf) yields
\[
\limsup_{X\to\infty}
\frac{\#\{p\in\mathcal P:p\le X,\ D(p)\le \exp(\gamma p^{1/3})\}}
{\pi(X;1,4)}
\le \min\{1,4\gamma^3/(3\log 3\log 5)\}.
\]
Taking \(\gamma=1/4\) gives lower relative density at least \(1-1/(48\log 3\log 5)>0.9882\) for exceeding that threshold. Sending \(\gamma\) to zero gives relative density one for exceeding \(\exp(p^{1/3}/f(p))\) whenever \(f(p)>0\) tends to infinity. No GRH or Artin conjecture enters this argument.

## Actual check and limitation

Run **python verify_density_controls.py** with assertions enabled. At \(p=1009,q=1013,u=2^{27}\), \(r=137186221490176\) is a literal two-square norm and no one-axis or two-axis actual partner captures either prime. The same target does have another exact P1 label, making this a concrete warning against promoting a source failure to a target failure. The other control distinguishes keeping one specified prime from the weaker success condition.
