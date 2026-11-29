# Exact exponent projection of the full assigned 47-negative panel

**Exactly four classes modulo \(159310\) extend to the full frozen 47-negative panel on the integral \(\lambda=125\) orbit.** They are \(41260,73300,86010,118050\). Each has an infinite integer progression retaining the exact \(e=73\) residue. The previously verified class \(320\bmod159310\) fails the assigned \(2t+65\) row at 359, already modulo 359.

Write \(Y_n+W_n\sqrt5=(9+4\sqrt5)^n\), \(Z_n=W_n/5\), and \(t_n=500Z_n^4+180Z_n^2\). I used \(n>0\) with \(10\mid n\), the integral progression from the direct \(+4\) test. The frozen panel has 38 odd-prime valuation-one rows and nine dyadic rows. The source also checks \(t+1\) at 167 and \(t+8\) at 103, which the construction below retains. [#551 source](https://github.com/Samsen879/a303656/blob/03d8109/analysis/h91-new-integral-pell-torus/new_torus.py), [#556 source](https://github.com/Samsen879/a303656/blob/341a2e5/analysis/h91-unshielded-torus-cover-obstruction/unshielded_veto.py)

### The two rows that determine the projection

| Assigned row | Unit order mod \(p\) | Unit order mod \(p^2\) | Index classes mod the first order |
|---|---:|---:|---|
| \(t+32\) at 179 | 89 | 15931 | \(36,53\) |
| \(2t+65\) at 359 | 179 | 64261 | \(89,90\) |

The second row reads \(n\bmod179\), which is also the lift digit of the first row. For \(n\equiv320\bmod159310\), that digit is 141 and \(2t_n+65\equiv186\bmod359\). The class passes the earlier local panel, with \(t_n+32\equiv10561\bmod179^2\), but its intersection with the assigned 359 row is empty. This says nothing about whether another prime obstructs \(2t_n+65\).

Each tame class in the table has exactly one discarded lift at its assigned prime. For \(t+32\), those lifts are \(6978,8953\bmod15931\). For \(2t+65\), they are \(17631,46630\bmod64261\). Joining the tame classes with \(10\mid n\) gives the four listed residues, none of which hits a discarded 179 lift. The \(+25\) shield at 179 follows from the \(+32\) gate, and the actual order-five orbit at 31 misses every root of \(t+9\bmod31\).

### Extension to the whole panel

Let \(R\) be the old passing index in the replay. Set \(L_0\) to the lcm of 10 and the exact depth-two orders at all assigned odd primes other than 179 and 359. The replay verifies
\[
\gcd(L_0,89\cdot179\cdot359)=1.
\]
Fix \(n\equiv R\bmod L_0\). At 359 take \(n\equiv R\) or \(-R\bmod64261\) according as the chosen digit modulo 179 is 90 or 89. Inversion negates \(Z\) and preserves \(t\), so both choices keep the exact 359 residue. Join that class with the chosen residue modulo 15931, then with \(R\bmod L_0\). This gives an infinite progression for each row below.

| \(n\bmod159310\) | \(t+32\bmod179^2\) | \(2t+65\bmod359^2\) | \(2t+73\bmod4259^2\) |
|---:|---:|---:|---:|
| 41260 | 14320 | 10411 | 17108403 |
| 73300 | 20048 | 10411 | 17108403 |
| 86010 | 20048 | 10411 | 17108403 |
| 118050 | 14320 | 10411 | 17108403 |

Here \(17108403=4017\cdot4259\), so \(e=73\) has valuation exactly one at its original prime. The two rows with residue 14320 give new classes with the same assigned prime and depth at every gate. If the **exact old residue** \(20048\bmod179^2\) is also required, only 73300 and 86010 survive. For the nine dyadic rows, \(4\mid Z_n\) implies \(64\mid t_n\), so each offset retains its original odd part \(3\bmod4\) after removal of its power of two.

**Positive scope.** All four progressions carry the eight known integer norms at offsets \(0,4,5,16,17,18,26,29\). In particular, the \(+16\) identity works also on the \(320\bmod159310\) control. For any \(10\mid n\), the real coefficient of \(\beta^{n/2}\) is \(\pm1\bmod25\). Choose its sign \(u\) so that \(u\equiv-1\bmod25\). Then
\[
A=\frac{-6u^2-16u+15}{25},\qquad
B=\frac{-8u^2+12u+20}{25},\qquad A^2+B^2=1+5Z_n^2.
\]
Taking the Gaussian norm of \(2(5Z_n+2i)(A+iB)\) gives \(t_n+16\). With the auxiliary exclusions retained from the old orbit, the remaining undecided offsets in \(0\le e\le44\) are \(2,9,10,25\). The \(+1\) and \(+13\) identities of the separate nine-positive family do not transfer to these progressions: the retained rows give valuation one at 167 and 7, respectively. No ninth norm or full H91 configuration is certified here. [Eight-positive orbit](https://github.com/Samsen879/a303656/pull/469), [separate nine-positive family](https://github.com/Samsen879/a303656/pull/213)

Run `python3 verify.py` to reproduce the phase projection, full assigned depths, auxiliary gates, exact e=73 residue, and all eight positive controls. The exact projection applies within the integral progression 10 | n and to this frozen assigned-prime panel.
