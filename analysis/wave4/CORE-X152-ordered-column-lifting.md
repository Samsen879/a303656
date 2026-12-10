# CORE-X152 — Ordered column lifting for P54

A303656 remains unresolved. The result below applies at every sufficiently large target in the specified progression.

Let \(n\equiv379\bmod780\) and \(L_b=\log_b(n/2)\). Let \(F\) consist of inert primes \(p\ne3\) for which, with \(o_p=\operatorname{ord}_p(5)\), \(5^{o_p}\not\equiv1\bmod p^2\). Put \(Q=\prod_{p\in F}p^2o_p\). For any fixed \(0<\epsilon<1\), uniformly whenever \(Q\le L_5^\epsilon\) and \(n\) is sufficiently large in terms of \(\epsilon\), there is a P54 anchor \(R=n-3^c-5^d>0\) with both true-gap neighbors positive, \(R\equiv1\bmod4\), and
\[
v_p(R)\in\{0,2\}\quad(p\in F).
\]
Its strongly safe divisor \(D=3^{2j}5^\ell13^k\) satisfies
\[
D>\frac{(L_3-2j-1)(L_5-\ell)}{64(Q+1)}.
\]
Every \(p^2\) with \(p\in F\) and \(v_p(R)=2\) can also be removed safely.

## Construction and proof

Use P54's \(A=3^{2j}, P=4\cdot5^{\ell-1}, W=4A13^{k-1}\). Choose \(j\ge1\) maximal with \(A\le\sqrt{L_5/(Q+1)}\), then \(\ell\ge1\) maximal with \(2j+1+4P\le L_3\), then \(k\ge1\) maximal with \(\ell+(Q+1)W\le L_5\). These exist eventually since \(\ell=O(\log L_5)\), \(Q\le L_5^\epsilon\), and the required budget for \(k=1\) is at most \(\ell+4\sqrt{L_5(Q+1)}\). Maximality yields \(P>(L_3-2j-1)/20\) and \(W>(L_5-\ell)/(13(Q+1))\). Use \(D=(65/16)PW\).

Choose \(c\in[2j+1,2j+1+3P)\) satisfying \(c\equiv0\bmod3\) and \(3^c\equiv n\bmod5^\ell\). P54 gives \(c\equiv2\bmod4\) and a \(d_0\in[\ell,\ell+W)\) satisfying
\[
5^{d_0}\equiv n-A\bmod3^{2j+1},\quad
5^{d_0}\equiv n-3^c\bmod13^k,\quad d_0\equiv0\bmod4.
\]
The second congruence uses the actual chosen \(c\). Work inside \(d\equiv d_0\bmod W\), with accumulated period \(M=W\).

Process \(F\) in increasing order. At \(p\), set \(S=\operatorname{lcm}(M,o_p)\). Since \(p\notin\{2,3,13\}\) and \(o_q\mid q-1\) for each \(q\le p\), we have \(p\nmid S\). By lifting the order, \(5^S\) generates the order-\(p^2\) group of units congruent to 1 modulo \(p\) in \(\mathbb Z/p^3\mathbb Z\). If the current residual is a unit at \(p\), use \(t=0\). Otherwise \((n-3^c-p^2)/5^d\) in that group determines a unique \(0\le t<p^2\) with \(5^{d+tS}\equiv n-3^c-p^2\bmod p^3\). Replace \(d\) by \(d+tS\) and \(M\) by \(p^2S\). The latter preserves the chosen residue modulo \(p^3\) and all prior conditions. If \(\ell\le d<\ell+M\) before the step, the new exponent lies in \([\ell,\ell+p^2S)\). Consequently \(d<\ell+QW\).

The genuine neighbors have labels \((c+P,d)\) and \((c,d+W)\). Each power in the anchor and neighbors lies within the corresponding half-target budget. The sums are even and \(n\) is odd, giving strict positivity. The original P54 gap valuations still apply, because the base exponents changed only within the stated classes and the gaps have the same lengths. The valuation at 3 is exactly \(2j\) from \(c\ge2j+1\). All other new inert valuations certified by the construction are 0 or 2.

## Consequences and scope

For fixed \(F\) the guaranteed safe mass is \(\asymp(\log n)^2\). For growing \(F\), take all eligible primes up to \(B=\lfloor\epsilon\log L_5/(12\log 2)\rfloor\), with natural \(\log\). Indeed \(Q\le\prod_{p\le B}p^3\) and \(\sum_{p\le B}\log p\le4B\log2\). The latter follows by bounding the prime product in \((m,2m]\) by \(\binom{2m}{m}\le4^m\) and summing over dyadic intervals up to the first power of two at least \(B\). The safe mass is \(\gg_\epsilon(\log n)^{2-\epsilon}\). This cutoff treats primes satisfying the explicit order condition. It gives no exclusion for primes failing it or for larger primes.

On \(n\equiv9739\bmod16380\), the retained P54 classes satisfy \(c\equiv0\bmod6\), \(d\equiv0\bmod6\). The latter follows from \(n\equiv1\bmod9\), \(9\mid A\), and \(\operatorname{ord}_9(5)=6\). As \(n\equiv2\bmod7\), every anchor in these classes is divisible by 7. The ordered lift forces exact valuation 2 there. For \(F=\{7\}\) one may use the sharper \(Q=49\), since \(6\mid W\) and \(5^6\not\equiv1\bmod49\).

Exact control used frozen \(j=\ell=k=1\) and the least \(n\ge2\cdot5^{100000}\) congruent to 9739 modulo 16380. Exhaustive orbit evaluation in Python and digit-by-digit lifting in JavaScript BigInt both yield \(c=6\), \(d=528\), \(M=1067220\) for \(F=\{7,11\}\). Both checked \(R\bmod343=49\), \(R\bmod1331=212\), the original safe factors, and both genuine neighbor inequalities. This checks the recurrence at actual height. The general assertion follows from the order and height arguments above.
