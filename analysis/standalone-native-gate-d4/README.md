# Classify the standalone native two-equation gate over odd primes

The system has **0, 2, or 4 solutions** over \(\mathbb F_p\). The exceptional odd primes \(5,17,59\) all give **0**.

For any other odd prime, write \(\chi(a)=\left(\frac ap\right)\). The exact classification is:

| Condition | Number of solutions \((u,y)\) |
|---|---:|
| \(\chi(17)=-1\) | 0 |
| \(\chi(17)=1,\ \chi(59)=-1\) | 2 |
| \(\chi(17)=\chi(59)=1,\ \chi(44+2r)=-1\), where \(r^2=59\) | 0 |
| \(\chi(17)=\chi(59)=1,\ \chi(44+2r)=1\), where \(r^2=59\) | 4 |

Either choice of \(r\) gives the same character in the last two rows.

### Proof

Eliminating \(y\) gives the resultant
\[
(1+3u^2)^2+2(5u)^2(u^2-1)
=59u^4-44u^2+1.
\]
Any solution has \(u\ne0\). For \(p\ne5\), setting \(t=u^2\) therefore reduces the problem to finding a **nonzero square root value \(t\)** of
\[
59t^2-44t+1=0.
\]
Each such \(t\) gives two choices of \(u\). For each one, the unique \(y=-(1+3t)/(5u)\) satisfies both equations.

The quadratic discriminant is \(100\cdot17\). Away from \(5,17,59\), its roots exist precisely when \(\chi(17)=1\), and their product is \(1/59\). If \(\chi(59)=-1\), exactly one root is a square. If \(\chi(59)=1\), take \(r^2=59\) and let \(t,t'\) be the two roots. Then
\[
\frac{(t+1/r)^2}{t}
=t+t'+\frac2r
=\frac{44+2r}{59}.
\]
The numerator is nonzero since \(t=-1/r\) would force \(t=t'\). Taking characters gives \(\chi(t)=\chi(44+2r)\). The two choices of sign agree since \((44+2r)(44-2r)=100\cdot17\) is a nonzero square in this case.

At \(p=5\), the original second equation forces \(t=3\), a nonsquare. At \(p=17\), the quadratic has the single root \(t=7\), also a nonsquare. At \(p=59\), the equation becomes linear with root \(t=-4\), a nonsquare since \(59\equiv3\bmod4\).


## Splitting field and prime densities

The splitting field is
\[
L=\mathbb Q\!\left(\sqrt{17},\sqrt{59},\sqrt{22+5\sqrt{17}}\right).
\]
Its Galois group is the **dihedral group of order \(8\)**. Among primes, the natural densities for **0, 2, and 4** solutions to the finite-field system are **\(5/8,\ 1/4,\ 1/8\)**, respectively.



The two values of \(u^2\) are \((22\pm5\sqrt{17})/59\). Write \(\alpha,\beta\) for square roots of those values. The four roots are \(\pm\alpha,\pm\beta\), and
\[
\alpha^2-\beta^2=\frac{10\sqrt{17}}{59},
\qquad
(\alpha\beta)^2=\frac1{59}.
\]
Thus the splitting field contains both \(\sqrt{17}\) and \(\sqrt{59}\), as well as \(\sqrt{59}\,\alpha=\sqrt{22+5\sqrt{17}}\) after a choice of sign. Conversely, the displayed field contains \(\alpha\) and then \(\beta\) by the product identity.

Put \(K=\mathbb Q(\sqrt{17})\) and \(b=22+5\sqrt{17}\). The field \(K(\sqrt{59})\) has degree \(4\) over \(\mathbb Q\). Indeed, squaring \(x+y\sqrt{17}\) with \(x,y\in\mathbb Q\) could give \(59\) only if \(xy=0\), and neither \(59\) nor \(59/17\) is a rational square.

If \(b=(c+d\sqrt{59})^2\) for \(c,d\in K\), the coefficient of \(\sqrt{59}\) forces \(cd=0\). This would make either \(b\) or \(b/59\) a square in \(K\). Their norms to \(\mathbb Q\) are \(59\) and \(1/59\), respectively, neither a rational square. Hence adjoining \(\sqrt b\) doubles the degree, giving \([L:\mathbb Q]=8\).

The Galois group acts faithfully on the roots and preserves the partition into opposite pairs \(\{\alpha,-\alpha\}\) and \(\{\beta,-\beta\}\). The full permutation group preserving that partition has order \(8\) and is dihedral. The degree calculation therefore identifies the Galois group with the whole group.

### Chebotarev counts

Outside \(2,5,17,59\), the quartic has distinct reductions, and its roots over \(\mathbb F_p\) correspond to fixed points of Frobenius. Each root \(u\) gives exactly one solution \(y=-(1+3u^2)/(5u)\) of the original two equations.

| Action on the four roots | Elements | Fixed points | Density |
|---|---:|---:|---:|
| Exchange the opposite pairs, or flip both pairs | \(4+1\) | 0 | \(5/8\) |
| Flip exactly one pair | \(2\) | 2 | \(1/4\) |
| Identity | \(1\) | 4 | \(1/8\) |

Fixed-point count is constant on conjugacy classes, so Chebotarev gives the stated densities. The finite exceptional set leaves the densities unchanged.

The distinction between ramification and bad reduction is explicit here. The ramified primes of \(L\) are exactly \(2,17,59\). They already ramify in the quadratic subfields, and \(b\) has norm \(59\), so adjoining \(\sqrt b\) over \(\mathbb Q(\sqrt{17},\sqrt{59})\) is unramified at every other odd prime by the unit discriminant \(4b\). The prime \(5\) is exceptional for the finite-field elimination and reduction.

These are prime densities for the **standalone finite-field system**. Applying them to the original A303656 lift requires identifying this gate in that system and separately checking higher-digit compatibility.

For this standalone polynomial system with its literal coefficients, every solution at a nonexceptional prime lifts uniquely to \(\mathbb Z_p\). Indeed \(5u\) is a unit, so solve the second equation for \(y\); the first reduces to the separable quartic after multiplication by \((5u)^2\). This is not a statement about other reductions or the parent A303656 lift: at another prime one must first connect the original source equations to this standalone system. The special 11-adic use in #1324 is a separate exact transport certificate.

Replay: `python3 -I -S -B verify.py`.
