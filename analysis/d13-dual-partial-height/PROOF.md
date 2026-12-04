# Two partial D13 owners and the exact height join

Use the complete receiver \(U\) with tag 1694572635, the frozen main
`21ca85cc4eb2058ea165ceedabeb60425532a54d` and the original
[receipt at #3570](https://github.com/Samsen879/a303656/tree/10735c66c4be74b6ab104a4b3ae01f8bc9554864).
The five exact public inputs and their byte pins are in `sources.json`.
This extends the single \(\Phi_{54}\) partial-owner proof to a second
actual donor and retains the original two physical intervals.

## The two literal partial owners

Put \(j=3^{22609},\ g=3j,\ B=3^{92378},\
A=(B-g)/2,\ S=(B+g)/2,\ A_0=A/g,\ F=f_{34},\ G=f_{36}\), and
\(N=S/(gFG)\). We use the same two mixed-owner seeds as the bounded
whole-fiber proof. Their normalized minus owners are

\[
 \alpha_0=(b_{\rm anchor}/g)\,668356/1199641\quad(F),\qquad
 \alpha_0=(b_{\rm anchor}/g)\,8411170/1998097\quad(G),\qquad
 \beta_0=A_0/\alpha_0.
\]

The original plus factorization is fixed within each seed.
Calling its common owner \(K\) and \(z=N/K\), the literal axes are

| Label | \((a,b,d,t)\) | \((e,k)\) |
|---|---|---|
| \(F,\tau=0\) | \((j\alpha,3\beta,gFz,GK)\) | \((z,K)\) |
| \(G,\tau=22610\) | \((3\beta,j\alpha,GK,gFz)\) | \((K,z)\) |

Here \(ab=A,\ dt=S,\ ek=N\) exactly, with the original \(F\) stock
head \(K\equiv1\bmod96\). The fixed native \(t\) remains in the given
closed interval. The original point still requires its two
physical cuts, signed squares, Gaussian inverse, fixed complete
receiver with both heads, ordinary height, and the 49/42 conditions.

There are two named partial donors, both initially wholly in beta:
\[
 \Phi_{54}(3)=19441\cdot19927,\qquad
 \Phi_{18}(3)=19\cdot37.
\]
Their factors are prime. Move exactly one prime \(p\) of the first
and exactly one prime \(q\) of the second from beta to alpha.
The donor product divides the actual beta in both labels. Each
seed has one 19 in each owner, so the other copy in alpha is
frozen. The whole-switch pool consists of the same actually
owned, odd, 13-unit \(\Phi_i(3)\) with \(i\mid69768\) from the
single-partial chart, after excluding both indices 54 and 18.
There are 27 whole atoms for \(F\) and 28 for \(G\). Their
separation from the named donors and one another is checked
exactly. The rest of both ordinary owners stays frozen.

## Two-partial degree and Gaussian criterion

More generally, for actual partial assignments let \(D\) denote
the signed product of moved factors on the beta side. It can
be a rational with numerator and denominator supported on
opposite true donors. For a whole atom \(C_i=\Phi_i(3)\),
write \(C_i=3^{w_i}Q_i\), where \(w_i=\varphi(i)\).
Then the beta ratio is exactly
\[
 \frac{\beta}{\beta_0}=D\,3^\delta\,\rho,\qquad
 \delta=\sum_i\epsilon_i w_i,\qquad
 \rho=\prod_i Q_i^{\epsilon_i}.
\]
Here \(\epsilon_i=1\) means moving the atom into beta, \(-1\)
means moving it out, and 0 means leaving it. Rational
minima and maxima of each possible factor give an exact
product envelope for \(\rho\), without a subset traversal.
The physical beta interval cuts out allowed integer \(\delta\).
The Gaussian requirement, with fixed unit \(t\bmod13\), is
\(D\prod_i C_i^{\epsilon_i}\equiv1\bmod13\). On \(F\) this
keeps \(b=3\beta\) fixed modulo 13. On \(G\) it keeps
\(b=j\alpha\) fixed modulo 13. Odd moves preserve the parity
part of the Gaussian inverse. These tests can be conditioned
on any degree/residue state before performing an exact height
join.

Here \(D=1/(pq)\) and the normalized partial factor is \(3^{12}/(pq)\).
The replay verifies
\[
 \frac18<\frac{3^{12}}{pq}\rho<6
\]
for every whole choice in both seed charts.
The original \(L\) interval lies inside
\(9/10<\beta/\beta_0<11/10\).
All whole weights are even. Thus \(\delta-12\le-2\)
would give a ratio below \(6/9\), and \(\delta-12\ge2\)
would give a ratio above \(9/8\). The only surviving
degree is **12**, with the exact raw Gaussian residue \(pq\bmod13\).
This is the compensation that is unavailable for a single split
of the first block.

## Exact height state and native compensation

The degree and residue alone leave both inside and outside
points. The exact state needed is the product of whole atoms
assigned to beta.

Write \(W_0\) for the initial beta degree, \(P_0\) for its
product of movable whole atoms, and \(C=\beta_0/(P_0pq)\).
Every final beta in the chart is exactly \(CXY\), with \(X,Y\)
the selected whole products in two halves of the known atoms.
Let \(w_X,r_X\) be the degree and residue of \(X\). The right
half must have degree \(W_0+12-w_X\) and residue
\(P_0pq\,r_X^{-1}\bmod13\).
The actual allowable beta box is the exact inclusive inverse
of
\(L_F=3\beta-13jA_0/\beta\) or
\(L_G=jA_0/\beta-39\beta\) on the appropriate label.
Use the positive quadratic root
\((\sqrt{L^2+52A}+L)/6\) on \(F\) and
\((\sqrt{L^2+52A}-L)/78\) on \(G\), applying exact ceilings
and floors. Dividing this integer beta box by \(C X\) gives
a closed interval for the integer \(Y\). A sorted interval
join within each exact right-hand state retains precisely the
physical choices. The other plus endpoint remains fixed and
checked. All subset products use only the designated genuine
whole stock, with its frozen complementary owner.

The replay constructs for each label two ordinary choices with
the same removed primes \((19927,19)\), the same degree 12 and
the same successful Gaussian direction. One meets both original
physical cuts and the other fails the \(L\) cut. The \(F\)
inside control even has both heads 27 and 2 under its own raw
receiver and passes the \(E_3\) cube test. Its exact \(E_3\)
address fails for the fixed \(U\).
The controls have \(ab=A,\ dt=S,\ ek=N\), actual proper residues
in both blocks, the original two square differences, and both
signed norms under their own raw receiver. They establish
genuine compensation of the degree defect and the need for
the exact product state.

## Complete counts in these two specified charts

We retain the original \(E_3\) primes 97, 577 and 769.
For the fixed literal \(d,t\), recompute their exact beta
addresses from the fixed energy
\(169a^2+b^2\equiv26U-169d^2-t^2\pmod{\ell}\) and the
original owner identity \(\alpha=A_0/\beta\) in each field.
The exact tuple, rather than its cubic character, is required.

| Label | Removed \((p,q)\) | Degree and Gaussian | Both physical cuts | E3 cubes | Exact E3 |
|---|---|---:|---:|---:|---:|
| F | 19441, 19 | 322 | 17 | 4 | 0 |
| F | 19441, 37 | 1180 | 41 | 4 | 0 |
| F | 19927, 19 | 1180 | 34 | 6 | 0 |
| F | 19927, 37 | 244 | 5 | 0 | 0 |
| G | 19441, 19 | 673 | 45 | 4 | 0 |
| G | 19441, 37 | 2622 | 58 | 6 | 0 |
| G | 19927, 19 | 2622 | 89 | 7 | 0 |
| G | 19927, 37 | 583 | 36 | 5 | 0 |

Thus the whole-height obstruction for the earlier single split
does not survive the two real partial moves. The exact address
does exclude every physical candidate in this two-partial chart
for the fixed \(U\). The rest of the original zero-phase domain
remains open.

## Offline replay

Use the five byte-pinned inputs in `sources.json`.

    python3 -I -B replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt | cmp - receipt.json

Only the Python standard library is used. The replay checks exact
degree bounds, the two-half stock join, the original E3 addresses
and the matched native controls.
