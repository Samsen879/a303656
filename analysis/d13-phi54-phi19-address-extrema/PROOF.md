# Exact E3 address and height envelopes for a different mixed-owner family

We use the complete receiver \(U\) of tag 1694572635, frozen main
`21ca85cc4eb2058ea165ceedabeb60425532a54d\), and the original
[receipt at #3570](https://github.com/Samsen879/a303656/tree/10735c66c4be74b6ab104a4b3ae01f8bc9554864).
The five public source blobs and their byte pins are in `sources.json`.
This chart uses \(\Phi_{54}\) and \(\Phi_{19}\) as partial donors.

## Literal ordinary domain

Set \(j=3^{22609},\ g=3j,\ B=3^{92378}\),
\(A=(B-g)/2,\ S=(B+g)/2,\ A_0=A/g\),
\(F=f_{34},\ G=f_{36}\), and \(N=S/(gFG)\).
The source seeds and fixed \(K\) are the two mixed E3 controls.
Write \(z=N/K\) and recover \(\alpha\beta=A_0\) by literal owners.

| Slot | Actual axes \((a,b,d,t)\) | Actual \((e,k)\) |
|---|---|---|
| \(F,\tau=0\) | \((j\alpha,3\beta,gFz,GK)\) | \((z,K)\) |
| \(G,\tau=22610\) | \((3\beta,j\alpha,GK,gFz)\) | \((K,z)\) |

The original \(F\) head \(K\equiv1\bmod96\), the fixed \(t\) in
\([t_0,t_1]\), the signed \(L\in[L_0,L_1]\), and the literal
\(ab=A,\ dt=S,\ ek=N\) are retained. The fixed complete \(U\)
also retains its original two heads, ordinary height, 49/42
conditions, signed squares and Gaussian inverse.

The two named prime products are
\[
 P=\Phi_{54}(3)=19441\cdot19927,\qquad
 Q=\Phi_{19}(3)=1597\cdot363889 .
\]
Both divide the actual \(\beta_0\) exactly. Move one prime \(p\)
of \(P\) and one prime \(q\) of \(Q\) from beta to alpha.
The genuinely available whole switches are the odd 13-unit
cyclotomic atoms of indices dividing 69768, other than these
two, that are initially wholly in an actual seed owner.
There are 27 for \(F\) and 28 for \(G\); all are pairwise
coprime and separated from the named donors. The rest of the
ordinary stocks are frozen. The replay checks all these identities.

For \(C_i=3^{w_i}Q_i\), \(w_i=\varphi(i)\), a whole choice gives
\[
  \frac{\beta}{\beta_0}=\frac{3^\delta}{pq}\rho,\qquad
  \rho=\prod Q_i^{\epsilon_i},\quad \delta=\sum\epsilon_iw_i .
\]
Using exact products of individual minima and maxima, the replay
checks \(1/2<3^m\rho/(pq)<6\), with \(m=16\) for \(q=1597\)
and \(m=21\) for \(q=363889\). The physical beta interval is
strictly inside \((9\beta_0/10,11\beta_0/10)\).
The bounds eliminate \(|\delta-m|\ge2\).
All whole degrees are even. Thus \(\delta=16\) for \(q=1597\);
for \(q=363889\) only 20 and 22 survive parity, and 22 is too
high by the strict \(1/2\) bound multiplied by 3.
The sole degree there is 20.

## Exact residue-keyed extrema

This join works for any designated independent whole stock pool
whose exact beta box, degree and residue requirements have been
established. Partition the actual atoms into two halves.
For each half keep a key (degree, raw product residue) with an
**exact minimum and maximum product** of its selected atoms.
One may normalize each product by \(3^{\text{degree}}\)
to view these as rational extrema. The replay instead stores
the common-degree integer numerators. The include/exclude
recurrence multiplies both endpoints by the genuine atom
when it is selected and takes min/max over each equal key.
This is exact by positivity. Extremizer masks and multiplicities
can be retained without listing left/right pairs.

Let \(P_0\) be the product of movable atoms initially on beta,
and \(C=\beta_0/(P_0pq)\), an actual integer.
For two half products \(X,Y\), the final beta is \(CXY\).
Restrict the degree sum to the exact target, and require
\[
 XY\equiv P_0pq\pmod {13}
\]
for the Gaussian direction. This follows from fixed unit \(t\)
and \(t\equiv5b\bmod13\); the odd stock changes preserve parity.
The computed physical beta box \([\ell,h]\) gives the closed
product box \([\lceil \ell/C\rceil,\lfloor h/C\rfloor]\).
Use the positive quadratic root from the correct signed
\(L_F=3\beta-13jA_0/\beta\) or
\(L_G=jA_0/\beta-39\beta\), with exact endpoint roundings.

To add a true E3 address at a prime \(\lambda\mid E_3\),
let \(B_\lambda\) be the exact allowed beta residues from the
fixed energy
\[
 169a^2+b^2\equiv26U-169d^2-t^2\pmod\lambda ,
 \qquad \alpha=A_0/\beta .
\]
Since \(C\) is a unit there, require
\(XY\bmod\lambda\in C^{-1}B_\lambda\).
Combine this with 13 by CRT **before joining**. For any compatible
left and right states, the exact extrema are the products of
their respective minima and maxima: each is attained because
the halves are on disjoint stocks. An interval hull disjoint
from the physical product box excludes that entire cell pair.
An overlapping hull still requires an exact product check.
Several E3 primes can be added by extending the residue key,
and any weaker projection is obtained by min/max coarsening
of a finer table. There is no premise that the actual products
fill an interval.

## Native application at the exact 577 address

One existing E3 prime suffices here. The actual beta sets at
577 are \(\{194,223,354,383\}\) on \(F\) and
\(\{31,63,514,546\}\) on \(G\).
We keep the exact addresses, including their dependence on
the frozen complementary stock \(C\), and join at modulus
\(13\cdot577\).

| Label | Removed \(p,q\) | Degree and Gaussian cells | With 577 before height | Below height | Above height | Undecided |
|---|---|---:|---:|---:|---:|---:|
| F | 19441, 1597 | 0 | 0 | 0 | 0 | 0 |
| F | 19441, 363889 | 0 | 0 | 0 | 0 | 0 |
| F | 19927, 1597 | 0 | 0 | 0 | 0 | 0 |
| F | 19927, 363889 | 12 | 6 | 6 | 0 | 0 |
| G | 19441, 1597 | 12 | 1 | 0 | 1 | 0 |
| G | 19441, 363889 | 12 | 0 | 0 | 0 | 0 |
| G | 19927, 1597 | 8 | 1 | 0 | 1 | 0 |
| G | 19927, 363889 | 11 | 4 | 3 | 1 | 0 |

The first two cell columns use different residue keys.
One coarse cell can split into several finer ones.
There is no inference from a cell count to the number of
ordinary candidates in its interval hull.

For each label the replay gives two exact, actual mixed-owner
controls. One attains the physical cuts and Gaussian direction
but fails the selected 577 address. The other attains the
exact 577 address and Gaussian direction but fails the real
\(L\) cut. Both are reconstructed from extremizer masks and
retain literal \(ek=N\), the original plus cut, and ordinary
opposite owners. These controls verify that neither separate
gate suffices on the native data. The paired state condition
excludes all remaining cell pairs in this different
\(\Phi_{54}+\Phi_{19}\) chart before enumerating candidates.

The rest of the zero-phase problem remains open.

## Offline replay

Use the five byte-pinned inputs in `sources.json`.

    python3 -I -B replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt | cmp - receipt.json

Only the Python standard library is used. The replay constructs
half-table extrema and joins state pairs. It does not enumerate
paired physical survivors or replay the earlier 97/228 chart.
