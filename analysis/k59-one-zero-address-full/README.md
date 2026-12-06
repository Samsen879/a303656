# Exhaust the two-dimensional physical footprint of one native K5(9) zero address

**The obstruction transfers in two dimensions.** For the fixed \(K5(9)\) gauge, all **1,331** physical keys
\[
v_*+11^2 I(64,2,74,6,33)+11^3 J(7,0,4,9,0)\pmod{11^4},
\qquad 0\le I<121,\quad 0\le J<11,
\]
have original roots at \(11^{16}\). Of these, **605 first fail at \(11^{17}\)** and **726 first fail at \(11^{19}\)**. There are no \(11^{19}\) roots on this footprint.

### Two-dimensional law

In the transported scalar coordinate, set \(u=9+I-2J\) and \(c=2(u^2-1)\) modulo 11. The \(11^{17}\) gate and the original row-29 carry after solving the \(11^{18}\) gate are
\[
y^2+c=0,\qquad F_{29}/11^{18}=4+7c+5uy.
\]
The second direction changes the phase by \(J\mapsto J-6I\). The high digit of \(I\) leaves these two formulas unchanged. I checked the identities coefficientwise on all 1,331 keys. At a simple root the \(11^{18}\) gate has a unit coefficient in the next normal digit. At a double root it has a unit coefficient in a free coordinate. If row 29 vanished, substituting \(t=u^2\) would give \(t^2=8\bmod11\), which is impossible.

One **128-node weighted Newton packet** suffices. The free-coordinate increments for \(I,J,z\) carry powers \(11^4,11^5,11^6\) respectively. Thus the lower set \(4i+5j+6|\gamma|\le18\) contains every source coefficient that can contribute modulo \(11^{19}\). The packet SHA256 is `45b599f4ffdc34ea2ffe6af392ec91666de0a2ea7791e5875ff641fd2284134b`.

### Literal keys and native address

The **physical-key calculation** exhausts the displayed footprint. Independently, the frozen zero address \(q=(21,1,0,9,0,\ldots)\), label \((9,5)\), in chart `188cc9d9…c4d0` has five physical digit columns
\[
(41,9),\ (88,0),\ (73,3),\ (114,0),\ (63,5)
\]
relative to \(v_*\) in \(\mathbb Z/121\times\mathbb Z/11\). Their actual digit sumset is the full module. The frozen address has \(11^{40}\) original roots at \(11^{16}\), equal to the count on the physical footprint, so the two level-16 root sets coincide. The other addresses of the chart are outside this certificate.

| Level | Original-coordinate roots on the footprint |
|---|---:|
| \(11^{16}\) | \(11^{40}\) |
| \(11^{17}\) | \(10\cdot11^{41}\) |
| \(11^{18}\) | \(10\cdot11^{43}\) |
| \(11^{19}\) | \(0\) |

The two regular coordinates leave eight free top digits at each of levels 16–18. The tail fixes one, two, then three digits respectively, conditional on the specified scalar branch. At levels 17 and 18 there are 484 two-branch keys and 242 one-branch keys. The ordered physical-key and branch ledger SHA256 is `c800426791f9f4cb22d05735f21d8b9e7c7c1c5bebd4739770cd220a916fa2bd`.

A fresh control in the independent direction is \((I,J)=(1,0)\), key `(163,75,8172,13835,5285)`. The double branch \(y=0\) gives
`v=(200529295585991,42254001,379749773739005,1492576,71126839291392)`.
Both evaluators pass all 33 original equations modulo \(11^{18}\). At \(11^{19}\) only zero-based row 29 remains, with digit 4. The paired failed choice at the same key leaves digits 1 and 4 in rows 28 and 29. All 32 highest-digit directions leave row 29 unchanged in both controls.


From this package root, run `python3 -I -S -B verify.py`. The common weighted packet, 1,331 physical keys, raw controls and output totals were independently replayed. Extends #1319's line. Only the named zero address and physical footprint are in scope.
