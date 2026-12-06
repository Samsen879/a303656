# Exact 2-isogeny descent for the H91 A+ elliptic Prym factors

The two actual number-field curves were obtained from the original higher-genus lift in [#3302](https://github.com/Samsen879/a303656/pull/3302).

The number-field descent gives **rank exactly \(1\) for \(E_{+,1}\)** and **\(1\le \operatorname{rank}E_{+,10}\le3\)** over \(H=\mathbb Q(\sqrt{-11})\). Both companion isogeny images are determined exactly. For \(d=10\), the unresolved step is which of the eight locally soluble classes on the original curve have \(H\)-points. Via the Prym identification, the same rank statements apply to \(d=11\) and \(d=110\), respectively.

### Complete local screen

Put \(s=\sqrt{-11}\), \(\omega=(1+s)/2\), and \(b_d=d^2(12320-40s)\). The integral basis is \(1,\omega\), with \(\omega^2=\omega-3\). The units are \(\pm1\), as follows from the norm form \(a^2+ab+3b^2\). The Minkowski bound is \(2\sqrt{11}/\pi<3\), and \(2\) is inert, so the class group is trivial.

The isogeny companion of \(y^2=x(x^2+b_d)\) has coefficient \(-4b_d\). For either coefficient \(b\), every descent class has a representative \(D\) given by a sign and a squarefree product of the six prime generators in the support of \(b\). The local equation is
\[
Z^2=DU^4+(b/D)V^4.
\]
The following table includes both places over each split prime. The two zero-valuation places are included in the replay as controls.

| Place | Uniformizer | \(v(b_1)\) | \(v(b_{10})\) |
|---|---|---:|---:|
| \(2\) | \(2\) | 3 | 5 |
| \(3,\ \omega=0\) | \(\omega\) | 1 | 1 |
| \(3,\ \omega=1\) | \(1-\omega\) | 0 | 0 |
| \(5,\ \omega=4\) | \(1+\omega\) | 1 | 3 |
| \(5,\ \omega=2\) | \(2-\omega\) | 4 | 6 |
| \(11\) | \(s\) | 1 | 1 |
| \(23,\ \omega=5\) | \(5-\omega\) | 1 | 1 |
| \(23,\ \omega=19\) | \(4+\omega\) | 0 | 0 |

Only the valuation at \(2\) changes for the companion, by \(+2\). The norms of the listed prime powers multiply to \(N(b)\), so the list exhausts the coefficient support.

At an odd place, write \(D=\pi^a u\) and \(b/D=\pi^c v\), with \(u,v\) units. Unequal term valuations pass exactly when the dominating coefficient is locally square. Equal valuations are possible precisely when \(a\equiv c\pmod4\). In that case the common depth of a primitive pair is \(\max(a,c)\). Test \(\bar u+\bar v t^4\) for unit \(t\): zero always lifts by the unit derivative, and a nonzero value passes exactly when it is square and the common depth is even.

At the inert dyadic place the two term valuations cannot tie, since \(v_2(b)\) is odd. A unit is square exactly when its residue is a unit square modulo \(8\mathcal O_H\). A gap of at least three leaves the smaller term’s squareclass test unchanged. The only smaller possible gap is one, tested by \(u+2vt^4\bmod8\) with \(t\) a unit. At the complex place there is no condition. At odd good places, unit classes are locally represented by the finite-field isogeny descent and smooth lifting, so there are no further places to test.

| \(d\) | Locally soluble on original | Locally soluble on companion | Represented on original | Represented on companion |
|---:|---:|---:|---:|---:|
| 1 | 2 | 4 | 2 | 4 |
| 10 | 8 | 4 | at least 2 | 4 |

### Exact points and rank

For the companion class \(D=2s\), the following triples solve the quartic exactly. Pairs denote coefficients in the basis \(1,\omega\).

| \(d\) | \(U\) | \(V\) | \(Z\) |
|---:|---|---|---|
| 1 | \((4,-8)\) | \((2,-1)\) | \((-4,124)\) |
| 10 | \((16,-8)\) | \((1,0)\) | \((-8,224)\) |

The companion coordinate \(x=D(U/V)^2\) has class \(2s\), independent of the companion torsion class \(-4b_d\). Neither companion has \(H\)-rational 4-torsion: doubling to \((0,0)\) would require \(x^2=-4b_d\), which has odd valuation at the active place over \(23\). Odd-order torsion maps trivially to squareclasses. Thus both points are nontorsion, as are their images under the dual isogeny.

The original curve has exactly one nonzero rational 2-torsion point. If the two represented images have sizes \(a,a'\), the isogeny indices give \(2^{r+1}=aa'/2\). For \(d=1\), the torsion classes and the displayed point attain \(a=2,\ a'=4\), proving \(r=1\). For \(d=10\), \(a'=4\) is exact and \(2\le a\le8\). This gives the stated unconditional bounds. The two points map to nonrational \(\omega\)-coordinates in the reciprocal parametrization, so they do not give an original rational fibre or a frozen integer witness.

### Replay

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -

The script uses exact integer arithmetic in the integral basis and verifies the entire local table and both rational-over-H point identities. The proof explains why the local table supplies upper bounds and why the points give attained classes. No search completeness or conjectural equality of rank with a local bound is assumed.
