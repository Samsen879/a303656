# Auxiliary odd-order oriented norm certificates and exact factor equivalence

**The original rank-7 cofactor \(C\) remains UNKNOWN.** I found an explicit class of odd order at least \(525\) in the auxiliary order of discriminant \(-4M\), where \(M=C-2370^2\). I also proved that a primitive mixed norm at **any odd exponent** exists for each proper saturated split of \(C\). Extracting such a norm would give a factor. The known odd-order class does not identify which class belongs to an unknown split.

### A literal odd-order class, without an exponent search

In \(\mathbb Z[\sqrt{-M}]\), take \(P=(3,\sqrt{-M}-1)\). The root \(1\bmod3\) lifts to \(4\bmod9\), since \(M\equiv2\pmod9\). Thus \(g=[P]^2\) is represented, up to inversion, by the reduced form
\[
[9,8,(M+16)/9].
\]
The auxiliary class group has 2-primary part of order two. For prime \(M\equiv5\pmod8\), its only nontrivial ambiguous class is dyadic. A square root of that class would give an integral principal ideal of norm \(2a^2\) with \(a\) odd, whereas \(x^2+My^2\) cannot be \(2\bmod8\). Thus \(g\) has odd order.

If \(g^t=1\), then \(P^{2t}\) has a generator of norm \(3^{2t}\). Its real coordinate satisfies
\[
|x|\le 3^t,\qquad x\equiv\pm3^t\pmod M.
\]
Whenever \(2\cdot3^t<M\), this forces \(x=\pm3^t\) and \(y=0\). That scalar generates an ideal with both orientations above \(3\), whereas \(P^{2t}\) uses just one. The literal inequality \(2\cdot3^{524}<M\) proves \(\operatorname{ord}(g)\ge525\) in one step.

### Exact factoring equivalence and its cost

Let \(M>5\) be prime with \(M\equiv5\pmod8\), let \(u\) be even and coprime to \(M\), and set \(n=M+u^2\). For every proper saturated split \(n=de\), put
\[
J_d=(d,\sqrt{-M}-u),\qquad I=J_d\overline{J_e}.
\]
Since \(J_dJ_e=(\sqrt{-M}-u)\), the class of \(I\) is \([J_d]^2\) and has odd order. If \(j=\operatorname{ord}([I])\), an integral generator of \(I^j\) supplies
\[
x^2+My^2=n^j,\qquad \gcd(x,y,n)=1.
\]
Its orientations recover the split by \(\gcd(n,x-uy)\), up to exchanging \(d\) and \(e\). Conversely, any primitive norm with a proper gcd gives a saturated split immediately. For each \(p\mid n\), at most one of \(x-uy,x+uy\) is divisible by \(p\), and their product is divisible by \(n\).

For the literal \(C\), which was already certified to be composite and not a perfect power, **any** proper factor can be converted to a proper saturated factor in polynomial time. If that factor \(f\) meets every prime, separate the primes by a threshold between the distinct ratios \(v_p(f)/v_p(C)\). The ratios cannot all agree, since a common reduced denominator greater than one would make \(C\) a perfect power. A grid of denominator \(\operatorname{bitlength}(C)^2+1\) separates distinct ratios, and a binary search using gcds finds a proper block.

This is an exact equivalence between factor information and the **existence of a mixed odd-power certificate**, with efficient extraction from a supplied certificate. It gives no polynomial-time algorithm for producing the coordinates from a factor. That direction still requires an auxiliary order relation, and the coordinates can have size linear in \(j\log n\). The literal class \(g\) above has no certified relation to an unknown \([I]\).

### Exact replay

Both controls use \(j=7\). The negative control exposes \(v_7(105)=1\). The positive control splits \(153=9\cdot17=3^2+12^2\), so a proper split alone need not give a negative sign.


Run `python -I -B verify.py`. Root reproduced the literal odd-order lower bound, two signed controls, and the mixed-valuation saturation case. No raw C decision or efficiently obtainable literal witness.
