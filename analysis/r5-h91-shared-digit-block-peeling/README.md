A nonempty core can be peeled **in blocks**. In an inclusion-minimal hit cover, the rows reading the top digit of a shared prime-power coordinate must supply enough hits to cover that digit. A fixed resultant sharpens the requirement from “at least \(\ell/4\) rows” to “at least \(\ell\) rows” when those rows avoid its prime divisors.

### Block inequality

On a fixed chart \(t=b+Bj\), let \(d_r\) be the exact phase period at row \(r\), and put \(L=\operatorname{lcm}_r d_r\). Let \(\kappa_r(m)\) be the maximum number of quartic roots in one coset of the order-\(m\) subgroup of that row’s phase group. The quartic gives \(\kappa_r(m)\le4\). The previous nonconstant-coset exclusion also gives \(\kappa_r(m)<m\) for \(m>1\).

For \(g\mid L\), remove the block \(I(g)=\{r:d_r\nmid g\}\). If the retained rows have a common unit index, freeze it modulo \(g\). The removed row \(r\) then has residual period \(m_r=d_r/\gcd(d_r,g)\), and removes at most \(\kappa_r(m_r)/m_r\) of that fiber. Therefore
\[
\sum_{r\in I(g)} \frac{\kappa_r(m_r)}{m_r}<1
\]
certifies a common **integer** unit phase for the full panel whenever the retained rows have one. This works even when no individual row is peelable.

Every inclusion-minimal hit cover must satisfy the reverse inequality for every \(g\) with \(I(g)\ne\varnothing\). In particular, take \(g=L/\ell\). Only rows at maximal \(\ell\)-depth contribute, and their combined capacity must be at least \(\ell\). A finite odd-valuation cover contains a minimal hit cover, so this is a necessary condition on such a subfamily.

### A fixed obstruction to sharing a digit

Let \(T_k\) be the Chebyshev trace-power polynomial. Define
\[
P(X)=X^2+178X+12321,\qquad Q(X)=X^2-24642X+7041,
\]
\[
R_m=\operatorname{Res}(P,T_{2m}-1)\operatorname{Res}(Q,T_m-1).
\]
Two distinct roots in one order-\(m\) coset have quotient with \(m\)-th power one. Within a reciprocal pair, the quotient is the square of a root with trace in \(P\). Across pairs, the quotient trace is a root of \(Q\), by the Pell addition identity. Hence a collision forces \(r\mid R_m\).

The integer \(R_m\) is nonzero: \(P\) has nonreal roots, while the roots of \(T_k-1\) lie in \([-1,1]\). The irreducible quadratic \(Q\) has a root greater than one, so neither conjugate can satisfy \(T_m=1\). Thus \(\kappa_r(m)\le1\) outside the fixed prime divisors of \(R_m\). For a top digit \(\ell\), if \(n\) rows read that digit and \(e\) of them divide \(R_\ell\), a minimal cover must satisfy
\[
\boxed{n+3e\ge\ell.}
\]
This separates the physical primes \(r\), the original row periods \(d_r\), and the shared CRT coordinate \(\ell\).

### Exact frozen controls

On the protected chart
\[
t=35184075679871703675346430635694
  +80082918729752072756440830445519\,j,
\]
the known rows \(3547\) and \(13003\) both have period \(197\), so neither is singly peelable. Each has only one square-coordinate-compatible reciprocal pair. Their combined capacity is \(2+2<197\), so the block is peelable.

The four actual veto classes are \(j=91,96\) for \(3547\) and \(j=177,10\) for \(13003\), modulo \(197\). Each has exact valuation one at its stated prime and is a unit at the other. At \(j=50\bmod197\), both are units. These are infinite integer progressions with the earlier protected reads intact.

At the known \(20278919\) row, the original order is \(457\cdot2017\) and all four roots hit. But
\[
R_{457}\equiv8936571,\qquad R_{2017}\equiv15083399
\pmod{20278919}.
\]
Thus the row contributes at most **one** hit when either coordinate is varied with the other fixed.


### Independent replay and scope

Run `python3 -B verify.py`. The exact finite controls were independently checked. The result retains the stated phase, scope and native tests and makes no pointwise conjecture claim.
