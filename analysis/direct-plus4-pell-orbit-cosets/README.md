# Depth-two Pell orbit gates versus whole-conic shields

**The orbit-level test gives a positive integer control and an exact reduction for two coefficients in the \(5-\sigma^2\) family.** On the direct \(+4\) orbit with \(\lambda=125\), every exponent \(n\equiv320\pmod{159310}\) gives an integer \(+4\) norm, avoids the \(+9\) valuation-one failure at 31 and the \(+25\) failure at 179, and has \(v_{179}(t+32)=1\). For the \(5-\sigma^2\) charts from \([10]P\) and \([24]P\), existence is equivalent to a single condition on the order modulo 179 of the actual global Pell unit. Those two orders remain undetermined.

### Orbit test at depth two

Write \(t(Z)=500Z^4+180Z^2\). Fix an integral norm-one unit \(\epsilon\) in \(\mathbb Z[\sqrt D]\), an initial point, and a scaling from its second coordinate to \(Z\). At a prime \(p\), let \(h_p\) be the order of \(\epsilon\) modulo \(p^2\). At that precision an index progression \(n=r+Lk\) visits exactly the residues
\[
n\equiv r\pmod{\gcd(L,h_p)}
\qquad\text{in }\mathbb Z/h_p\mathbb Z.
\]
Thus the progression passes a gate at \(p\) exactly when every residue in that class passes. To join prescribed local classes, check that the exponent residues agree modulo the pairwise gcds of their moduli, including any integrality restriction on \(n\). If they agree, generalized CRT gives one integer progression with period the lcm.

In this panel the \(+25\) shield costs no extra condition once the \(+32\) gate is imposed. Indeed,
\[
t(Z)+32\equiv0\pmod{179}
\quad\Longrightarrow\quad
t(Z)+25\equiv-7\pmod{179}.
\]

There is a smaller test for an orbit starting at \(1\) when \(p\nmid 2D\) and the coordinate scaling is a \(p\)-adic unit. The norm-one group modulo \(p\) is cyclic of order \(p-\left(\frac Dp\right)\). Reduction from depth two has kernel of order \(p\). For a gate point of order \(d\) modulo \(p\), the unique lift of order \(d\) is obtained by taking any pair of integer representatives and raising it to \(p(p^{-1}\bmod d)\). This kills the depth-two error in the norm and preserves the point modulo \(p\). If the gate already has valuation one on this lift, the orbit hits the gate **if and only if** \(d\mid\operatorname{ord}_p(\epsilon)\), or this holds for at least one gate point when there are several. The prime-to-\(p\) subgroup of the depth-two orbit supplies the lift.

For an exact prescribed residue modulo \(p^2\), let \(h=\operatorname{ord}_p(\epsilon)\). In normalized \((Y,Z)\) coordinates write \(\epsilon^h=(1,pb)\bmod p^2\). Moving \(j\) times by this step changes \(t(Z)\) by \(pjbYt'(Z)\bmod p^2\). If \(bYt'(Z)\ne0\bmod p\), the step realizes all \(p\) lifts, exactly one of which has \(t+32\equiv0\bmod p^2\).

### Application to the \(5-\sigma^2\) charts

Use \(P=(25,100)\) on \(y^2=x(x^2-70x+1525)\). For the three points below, write \(x=X^2\), \(\sigma=y/(2x)\), \(\lambda=5-\sigma^2\), and \(q=2\,\mathrm{num}(X)\mathrm{den}(X)\) with \(X>0\). The replay checks that \(D=q^2\lambda\) is a positive nonsquare integer. Powers \((Y,W)\) of an integral norm-one unit give \(Z=qW\) and the integer identity
\[
t(Z)+4=\big((45-X^2)Z^2+2\big)^2+(2XZY)^2.
\]
It follows from \((45-X^2)^2+4X^2\lambda=500\) and \(qX\in\mathbb Z\).

At 179, \(t+32\) has just the two roots \(Z=\pm24\). The following residues are for the unique prime-to-179 lifts of all conic points above those roots.

| Chart | \(\lambda\bmod179\) | Gate-point orders | \(t+32\bmod179^2\) on the lifts | Exact condition for the three named requirements |
|---|---:|---:|---:|---|
| \([4]P\) | 118 | none | — | Impossible even modulo 179 |
| \([10]P\) | 139 | 89, 178 | \(50\cdot179\) | \(89\mid\operatorname{ord}_{179}(\epsilon)\) |
| \([24]P\) | 23 | 60 | \(25\cdot179\) | \(60\mid\operatorname{ord}_{179}(\epsilon)\) |

Here \(\epsilon\) can be the fundamental positive norm-one unit for the entire integer chart, or the specified generator of a suborbit starting at \(1\). For \([10]P\), the torus at 31 is split since \(\lambda\equiv16\bmod31\). Restricting to \(\epsilon^{30n}\) makes \(Z\equiv0\bmod31\) and preserves the order-89 component at 179. For \([24]P\), \(31\mid q\), so every integral power has \(Z\equiv0\bmod31\). These arguments prove both directions of the table. If one asks for the *exact frozen residue* \(112\cdot179\bmod179^2\), the two surviving charts additionally require order growth by 179 at depth two. Their prime-to-179 lifts have different residues, and \(Yt'(Z)\) is a unit at every gate point.

### Literal integer controls

On the separate \(\lambda=125\) chart take \((Y,W)=(9+4\sqrt5)^n\) in pair coordinates and \(Z=W/5\). For \(10\mid n\), \(Z\) is integral and \(Y\equiv1\bmod5\), so
\[
t(Z)+4=
\left(10Z^2+\frac{4(1-Y)}5\right)^2+
\left(20Z^2+\frac{8+2Y}5\right)^2
\]
has integer coordinates. The unit orders at depths one and two are \((5,155)\) at 31 and \((89,15931)\) at 179.

- **Whole-conic failure, orbit escape.** At 31 the conic point \((Y,Z)=(34,77)\bmod961\) has \(t+9\equiv155\bmod961\). The actual cyclic orbit never reaches a root of \(t+9\bmod31\). The other whole-conic shield fails even on the integral orbit: \(n=30\) gives \(t+25\equiv88\cdot179\bmod179^2\).
- **Positive and depth-two negative.** The integer exponents \(320\) and \(120470\) are both \(53\bmod89\). They give \(t+32\equiv10561=59\cdot179\) and \(0\bmod179^2\), respectively. Both avoid the two named failures. Exponent \(86010\) also passes and reproduces the exact frozen residue \(112\cdot179\bmod179^2\).
- **Nonempty local classes can fail to give an integral exponent.** The safe class \(n\equiv1\bmod155\) at 31 and the passing class \(n\equiv320\bmod15931\) at 179 intersect at \(1529696\). Their intersection conflicts with \(5\mid n\), so it cannot give integral \(Z=W/5\) in this chart.

The positive controls certify only \(+4\) and the three named local requirements. The other negative gates, including \(e=73\), were outside this test.

### Standalone replay

Run `python3 verify.py`. The explicit \(\lambda=125\) orbit is outside the original \(5-\sigma^2\) parameter family, and is not a counterexample to the whole-conic obstruction of #562. The order tests on the two in-family charts are exact conditional equivalences, not proven hits for their global units.
