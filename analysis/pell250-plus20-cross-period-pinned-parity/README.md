# Exact pinned-digit parity with a genuine crossed Pell period

**A native cross-period obstruction occurs at \(q=475283\).** Its tame period is \(167\cdot1423\), so its two root classes fix the first 1423-adic lift digit. On \(k\equiv21\bmod89\), both fix the wrong digit. Every \(q\)-root index there already has valuation one at 1423. Adding \(q\) therefore leaves the two-prime survivor set itself unchanged on that progression, with density \(9595/14362464\).

### Conditional parity with pinned digits

On an active root branch \(k=r+hj\), suppose
\[
v_p(F(k))=\mu+v_p(j-\alpha),\qquad \alpha\in\mathbb Z_p.
\]
For the simple roots here, \(\mu=1\). Fix \(k\equiv k_0\bmod L\), with \(h\mid L\), and put \(j_0=(k_0-r)/h\), \(e=v_p(L/h)\). The conditional even-valuation probability is
\[
\begin{cases}
\mathbf 1_{\mu+\nu\ \mathrm{even}},
  &j_0\not\equiv\alpha\bmod p^e,\quad \nu=v_p(j_0-\alpha)<e,\\[2mm]
p/(p+1),&j_0\equiv\alpha\bmod p^e,\quad \mu+e\ \mathrm{even},\\[1mm]
1/(p+1),&j_0\equiv\alpha\bmod p^e,\quad \mu+e\ \mathrm{odd}.
\end{cases}
\]
An inactive branch contributes 1. In the mismatch case every index in the class has the same valuation. In the match case, writing \(k=k_0+Ln\) gives \(j-\alpha=p^e u(n-\theta)\) for a \(p\)-adic unit \(u\). The free valuation has mass \((1-1/p)p^{-a}\) at \(a\ge0\), yielding the two parity probabilities.

For several primes, multiply their weights **after fixing a class modulo \(L\)**, then average over classes. At finite free depth the remaining congruences on \(n\) have coprime prime-power moduli. The omitted root cylinders have densities tending to zero, so this also computes natural density.

### Literal cross-period control

I targeted primes of the form \(cp\pm1\) for the three previously certified primes \(p\), stopping at \(c=334\). For \(q=475283\), the order of \(\beta^{2M}\bmod q\) is \(237641=167\cdot1423\). Solving the two quadratics for \(Z,Y\) and testing membership in the cyclic orbit gives exactly these two roots:

| \(q\)-root index mod \(237641\) | Factor | Index mod 1423 | Depth-two slope at \(q\) |
|---:|:---:|---:|---:|
| 59607 | \(F_+\) | 1264 | 240434 |
| 88489 | \(F_-\) | 263 | 234849 |

Both slopes are units. Here \(F_\pm=5Z^2+1\pm Z\), using the actual frozen Pell coordinate. On \(k\equiv21\bmod89\), the active 1423 branch has \(j=(k-21)/89\) and root digit \(j\equiv26\bmod1423\). Its matching index digit is therefore \(k\equiv912\bmod1423\). Both \(q\)-root classes mismatch at depth one, forcing \(v_{1423}(F_+)=1\) throughout those classes.

At the literal index \(k=1010171\), both exclusions occur:
\[
F_+\equiv1083\cdot1423\bmod1423^2,\qquad
F_+\equiv29949\cdot475283\bmod475283^2.
\]
The matching-digit controls exhibit the parity shift. Fixing \(k\equiv2335\bmod89\cdot1423\) gives conditional even probability \(1423/1424\); fixing the next root digit \(1112\) gives \(1/1424\). The representatives \(2335\) and \(140833799\) have exact valuations two and three, respectively.

All indices use the original frozen progression.

Run `python3 verify.py`. The replay proves exact root membership and unit slopes at the new prime, both parity-shift controls and all 47 original negatives including e=73. No local survivor is asserted to be a norm.
