**A 121-parent affine plane at native index 22 is completely classified.** Of its mod-\(121\) parents, 119 first fail at \(11^3\), one first fails at \(11^7\), and one first fails at \(11^8\). The plane contains every possible value of \(x_3\) above the seed. It also contains two distinct parents with \(x_3=49\) whose terminal levels differ.

### The parent-plane certificate

Put \(p=11\). Use the frozen index-22 seed, twist \(1\), gauge \(x_0=1\), and zero-based original row indices. The rank-25 unit block gives an original-coordinate graph over the seven free coordinates \(x_{25},\ldots,x_{31}\). Define the family by the free coordinates
\[
h(t,u)=(76,82,115,23,13,44,0)+p(tV+uW),
\qquad V=(3,-4,-4,2,6,0,0),\qquad W=7V+(0,0,0,0,0,1,0).
\]
The parameters \(t,u\in\mathbf F_{11}\) give 121 distinct mod-\(121\) parents, with \(x_3=49-22t\bmod121\).

On this plane the eight uneliminated rows, divided by \(p^2\) and read modulo \(p\), vanish except for
\[
P_{26}=10t(t-1)+u(4t+6u-1),\qquad
P_{27}=10t(t-1)+u(6t+4u).
\]
The reversible replacement of \(F_{26}\) by \(F_{26}-F_{27}\) gives the normalized row \(u(2u-2t-1)\). On \(u=0\), the surviving values are \(t=0,1\). On \(u=t+6\), \(P_{26}\) reduces to \(9t^2+8t+1\), with discriminant \(6\), a nonsquare modulo 11. Thus **only \((0,0)\) and \((1,0)\) reach \(11^3\)**.

The six degree-\(\le2\) Newton nodes certify this packet. The graph is integral and its free-coordinate increments here carry a factor \(p\), so terms of degree at least three vanish modulo \(p^3\). Also, each uneliminated row has zero derivative modulo \(p\) *on the unit graph*, by the full Jacobian rank. Varying a free coordinate by \(p^2\) therefore leaves the packet unchanged. This certifies the entire mod-\(121\) parent at each \((t,u)\).

| Parameters | \(x_3\bmod121\) | Terminal layer | Roots at preceding layer |
|---|---:|---:|---:|
| \((0,0)\) | 49 | \(11^8\) | \(11^{18}\) |
| \((1,0)\) | 27 | \(11^7\) | \(2\cdot11^{16}\) |
| Every other pair | \(49-22t\bmod121\) | \(11^3\) | 1 per parent |

The replay checks the two deeper closures using the unreduced integer charts. For \(x_3=49\), the last certificate is \(F_{30}-10p^3F_{27}\equiv4p^7\bmod p^8\). For \(x_3=27\), the two sixth-layer sheets have \(\ell=1,8\), and both satisfy \(F_{29}+4(\ell-1)p^2F_{27}\equiv4p^6\bmod p^7\). As a direct transport control, \((0,1)\) has the same \(x_3=49\) as \((0,0)\), but its original mod-\(p^2\) root has an inconsistent full Jacobian lift system at \(p^3\).


### Replay

Run `python3 -B index22_parent_plane.py`. The plane covers every value of coordinate x3, not all parents sharing those values; the same-x3 negative control shows that distinction matters.
