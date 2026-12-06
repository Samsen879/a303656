# The partial \(\Phi_{54}(3)\) owner in the original D13 height boxes

The receiver is the complete fixed \(U\) with tag 1694572635, frozen
main `21ca85cc4eb2058ea165ceedabeb60425532a54d\), and the
[original receipt at #3570](https://github.com/Samsen879/a303656/tree/10735c66c4be74b6ab104a4b3ae01f8bc9554864).
The five original source blobs and byte hashes are in `sources.json`.

Put \(j=3^{22609},\ g=3j,\ B=3^{92378},\
A=(B-g)/2,\ S=(B+g)/2,\ A_0=A/g,\ F=f_{34},\ G=f_{36}\), and
\(N=S/(gFG)\). The common plus stock \(K\) is the true \(K\) of
each of the two bounded whole-owner seeds. Let \(z=N/K\).
The literal axes are

| Slot | Phase | \((a,b,d,t)\) | Literal \((e,k)\) |
|---|---|---|---|
| \(F\) | \(\tau=0\) | \((j\alpha,3\beta,gFz,GK)\) | \((z,K)\) |
| \(G\) | \(\tau=22610\) | \((3\beta,j\alpha,GK,gFz)\) | \((K,z)\) |

Here \(\alpha\beta=A_0\), so \(ab=A,\ dt=S,\ ek=N\).
The \(F\) stock retains \(K\equiv1\bmod96\). The actual \(t\) is
fixed throughout each chart, in the original positive directed
range. The two original cuts are \(L_0\le b-13a\le L_1<0\) and
\(t_0\le t\le t_1\).
An original point still requires the lower circle, both square
differences, Gaussian integrality, the exact fixed receiver and
its ordinary height, two heads, 49 valuations and 42 inert checks.

## The actual split and the whole owners that may move

Use the real block
\[
 P=\Phi_{54}(3)=387400807=19441\cdot19927 .
\]
Both factors are prime, have order 54 for 3, and divide the
ordinary initial beta owner in both seeds. The two proper choices
for the part of \(P\) left in beta are therefore exactly 19441
and 19927. Equivalently let \(p\in\{19441,19927\}\) be the prime
moved from beta to alpha.

In addition allow any subset of the following **whole** blocks
to switch to the opposite owner. Take every \(C_i=\Phi_i(3)\)
with \(i\mid69768,\ i\ge3,\ i\ne54\), coprime to 26, which is
held wholly by one of the two actual seed owners.
The replay determines the pool by exact divisibility and checks
pairwise coprimality, separation from \(P\), and combined divisibility
on each side. There are 28 such atoms on \(F\) and 29 on \(G\).
All unallocated or already split stocks outside \(P\) are frozen.
This chart allows one designated split and all choices of the
whole portable owners just specified.

## Exact bound around the odd degree correction

Let \(w_i=\varphi(i)\), and write \(C_i=3^{w_i}Q_i\).
For a selected switch take \(\epsilon_i=1\) when its donor is
alpha and \(\epsilon_i=-1\) when its donor is beta. The resulting
literal beta has
\[
 \frac{\beta}{\beta_0}
 =3^{\delta-9}\frac{3^9}{p}\,\rho,\qquad
 \delta=\sum_i\epsilon_iw_i,\qquad \rho=\prod_i Q_i^{\epsilon_i}.
\]
Every \(w_i\) is even. The factor \(3^9/p\) is close to 1 for
each genuine prime. The replay bounds the normalized product
exactly and verifies, for both labels and primes,
\[
 \frac14<\frac{3^9}{p}\rho<4 .
\]

The exact height interval is contained in
\(9/10<\beta/\beta_0<11/10\) in both labels. To verify this,
use the original coordinate as a rational function of beta:
\[
 L_F(\beta)=3\beta-13jA_0/\beta,\qquad
 L_G(\beta)=jA_0/\beta-39\beta .
\]
It is increasing on \(F\) and decreasing on \(G\). Evaluation
at the two rational endpoints gives strict opposite failures of
the given physical \(L\) cuts. Thus \(\delta\le6\) or
\(\delta\ge12\) is impossible, by the factor \(3^{\delta-9}\).
The entire real partial-stock problem in this chart reduces
to \(\delta=8\) or \(\delta=10\).

The odd correction is a real geometric threshold. For example
the formal beta \(\beta_0\,3^9/19441\) is a positive integer
inside both \(L\) intervals, but has a 3-factor and is not an
ordinary divisor of \(A_0\). The certificate keeps this control
separate from an actual stock transfer.

## The remaining two degrees fail the original Gaussian gate and height

All selected atoms and each removed prime are units at 2 and 13.
The original Gaussian inverse with fixed plus axes forces
\(t\equiv5b\bmod13\). Also \(13\nmid S\), so \(b\) is a unit.
For \(F\), \(b=3\beta\), and for \(G\), \(b=j\alpha\).
Thus in either case Gaussian integrality requires the raw beta
transfer ratio to be 1 modulo 13. Its parity is already preserved.
For removal of \(p\) this means
\[
 \prod_i C_i^{\epsilon_i}\equiv p\pmod{13}.
\]

Use a small dynamic program with state
\((\delta\bmod12,\prod_i C_i^{\epsilon_i}\bmod13)\).
At a state retain the minimum and maximum attainable \(\rho\),
using exact rational arithmetic. Initially only \((0,1)\)
exists with both bounds 1. Leaving a block untouched keeps
the state and bounds. Switching it adds its signed degree,
multiplies the modular address by its signed raw residue,
and multiplies both bounds by its positive \(Q_i^{\epsilon_i}\).
This gives the exact extrema in the residue cell by induction.
No enumeration of the whole-owner subsets is needed.
There are only 48 and 72 reached cells on \(F\) and \(G\).

For \(\delta=8,10\) read the cell \((\delta\bmod12,p\bmod13)\)
and multiply its extrema by \(3^\delta/p\). The following
integer parts of the resulting ratios times \(10^6\) are
display controls. The replay uses the exact rational comparisons.

| Removed \(p\) | Label | \(\delta=8\), floor upper bound | \(\delta=10\), floor lower bound |
|---:|---|---:|---:|
| 19441 | \(F\) | 823574 | empty cell |
| 19927 | \(F\) | 715302 | empty cell |
| 19441 | \(G\) | 823574 | 1430989 |
| 19927 | \(G\) | 715302 | 1242862 |

Every upper bound in the first column is below \(9/10\),
and every nonempty lower bound in the second column exceeds
\(11/10\). This excludes every proper split in both exact charts.

The Gaussian-compatible raw split is itself a genuine nonempty
stock situation. For removal of 19441, switch the whole indices
\(9,24,36,72,136\); this has \(\delta=14\).
For removal of 19927 switch \(9,12,136\); this has \(\delta=62\).
In both labels the replay checks the actual donor divisions,
the one-prime part left in beta, \(ab=A\), literal \(ek=N\),
the true \(t\) cut and Gaussian integrality. Their \(L\) values
fail the original interval, as the theorem requires.
This proof treats all whole choices in the specified chart
with one designated partial block. Whole-only choices and
other partial owners are outside the exclusion.

## Offline replay

Use the five byte-pinned inputs in `sources.json`.

    python3 -I -B replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json STOCK.txt | cmp - receipt.json

Only the Python standard library is used. The calculation verifies
the two small prime factors and propagates rational envelopes in
the stated residue cells.
