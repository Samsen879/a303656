# Selectable native witnesses with exact odd lifting

Let \(T=\left(\begin{smallmatrix}4&3\\5&4\end{smallmatrix}\right)\),
\((u_j,v_j)^t=T^j(1,1)^t\), \(n_j=70u_j^2+4\), and
\(R_s(j)=n_j-s\). Write \(\lambda=4+\sqrt{15}\).
In the original normalized address \(X=2j+1\),
\[
 n_j=18+7(\lambda^X+\lambda^{-X}).
\]
Thus the quadratic for shift \(s\) is
\(7Y^2+(18-s)Y+7=0\), where \(Y=\lambda^X\).
It is essential to start with actual scalar addresses.
At every good witness prime \(p\equiv3\bmod4\), excluding
\(2,3,5,7,11,13\), an actual phase \(a\) for one simple
target has reflected phase \(-1-a\) for the other, and these
exhaust the hits modulo \(h=\operatorname{ord}_p(\lambda^2)\).
Then \(p\nmid h\). An option is one specified shift, prime,
and one of the two genuine orientations. It carries
\(X\equiv b\bmod m\), with \(b=2a+1\), \(m=2h\), using the
oriented phase \(a\). The full-return anchor is the compulsory
clock \((1,2k)\), where \(k=\operatorname{ord}_M(T)\) for the
actual integer modulus \(M\). A panel specifies a finite option
list for each required shift. Assume the selected witness
primes are distinct. For 2, 6 and 10 this follows at any
simultaneous hit because all pairwise shift differences
are powers of 2.

## 1. A pairwise lift test independent of unused candidates

For witness option \(i\) with prime \(p_i\), define
\(w_i=v_{p_i}(y_{2h_i})\), where
\(\lambda^n=x_n+\sqrt{15}y_n\). This is a finite positive
integer. At its scalar root the exact step identity is
\[
 v_{p_i}\bigl(R_{s_i}(j+h_i t)-R_{s_i}(j+h_i t')\bigr)
       =w_i+v_{p_i}(t-t')\quad(t\ne t').
\]
Indeed the real part of \(\lambda^{2h_i}-1\) has depth
\(2w_i\) by the norm-one equation, while its imaginary
coefficient has depth \(w_i\). Odd-prime binomial lifting
gives depth \(w_i+v_{p_i}(t-t')\), with a nonzero imaginary
leading digit. On substituting in the residual the leading
digit is multiplied by \(7\sqrt{15}(Y-Y^{-1})\), a scalar
unit because the actual target is simple. This derivation
also applies at negative indices by invertibility of \(T\)
and reflection.

For any one other oriented clock \(C=(b_C,m_C)\), including
the return, set \(e=v_{p_i}(m_C)\). Form the representative
\[
 X\equiv b_i\bmod2h_i,\qquad X\equiv b_C\bmod p_i^e .
\]
The latter congruence is vacuous at \(e=0\). The two
moduli are coprime and an odd positive representative
always exists. Call the **directed test from \(C\) to \(i\)**
a pass if \(R_{s_i}((X-1)/2)\bmod p_i^{w_i+e}\) is zero
or has odd valuation. A nonzero even valuation is frozen
by the step identity. This test depends only on the two
specified clocks. Define the unary test for a witness by
the same calculation at \(e=0\). It is useful even in an
isolated panel.

Two selected witness options are compatible exactly when
their scalar residues agree modulo the gcd of their moduli,
their primes are distinct, and both directed tests pass.
For the compulsory return anchor only the test from the
anchor to the witness is required, in addition to scalar
compatibility. Apply the unary test as well.

**Selectable-panel theorem.** There exists an original
full return with a finite odd valuation for every required
shift through the specified candidate primes if and only if
one can choose one oriented option per shift, passing every
unary test and compatible pairwise and with the anchor.

For necessity, an actual common index satisfies each
scalar pair test and every directed test. In particular,
a frozen even valuation cannot be remedied by any additional
clock. For sufficiency, the generalized CRT first supplies
one scalar progression \(j=j_0+Lt\), with
\(L=\operatorname{lcm}(k,h_i\text{ for selected }i)\).
For every selected witness \(i\), a largest \(p_i\)-exponent
among the selected clock moduli (including the anchor) equals
\(v_{p_i}(L)\). If this maximum is zero use the unary test.
Otherwise the directed test from any such largest clock
gives exactly the truncation modulo
\(p_i^{D_i}\), \(D_i=w_i+v_{p_i}(L)\), of this common
progression. If nonzero, the odd valuation is frozen. If
zero, the normalized residual \(R_{s_i}(j_0+Lt)/p_i^{D_i}\)
is an isometry in \(t\) and a permutation modulo each
\(p_i^a\). Choose its unit digit modulo \(p_i\) when \(D_i\)
is odd, or choose value \(p_i\bmod p_i^2\) when \(D_i\)
is even. The selected witness primes are distinct, so
these finitely many parameter digits combine by CRT, and
one can take \(t\ge0\). This constructs actual odd depths,
rather than merely admitting the scalar root.

This gives a static compatibility graph on *oriented*
options, with one vertex required from each shift. In
particular, selecting a new prime does not require
recomputing old pair tests. Charging the deepest clock
from the whole panel before selection could wrongly
freeze a valuation.

## 2. Composable finite impossibility certificates

Delete an option with a verified unary failure or anchor
conflict. More generally, an option can be deleted if for
some other required shift every still active option is a
verified incompatible pair with it. Record the shift in
each such deletion. Induction on the list shows the
deletion cannot remove an admissible transversal.
An empty list certifies impossibility. If this propagation
stalls, branch on one remaining shift, list all its active
options as children, and apply the same rule under each
forced option. A complete blocked tree is a finite,
independently checkable certificate. It can reuse the
pair facts across branches and across panel changes.
The exactness theorem supplies completeness by finite
branching. It does not promise a polynomial-size
certificate. Equivalently, use one-hot clauses per role
and a binary clause for each incompatible pair.

For fixed witness data the entire checked graph is stable
between two actual full orders \(k,k'\) whenever
\(\gcd(k,h_i)=\gcd(k',h_i)\) and
\(v_{p_i}(k)=v_{p_i}(k')\) for every candidate.
Only anchor comparisons could change, and their scalar
and lift tests use precisely those invariants.

## 3. Original infinite modulus family and selectable repair

Put \(M_*=\operatorname{lcm}(y_{11},y_{23})
=49044020354126606921105714113\), where again
\(\lambda^u=x_u+\sqrt{15}y_u\), and take
\[
                    M_a=\operatorname{lcm}(M_*,2^a),\qquad a\ge0 .
\]
The exact full order of \(M_*\) is 506: the orders at
\(y_{11},y_{23}\) are 22 and 46. In general
\(\operatorname{ord}_{y_u}(T)=2u\) for \(u\ge2\):
the norm identity gives the return at \(2u\); a proper
order below \(u\) contradicts \(0<y_v<y_u\) via the two
off-diagonal entries, and at \(u\) one has
\(3y_u<x_u-1<4y_u\), excluding scalar identity.
The full order at \(M_a\) is \(k_a=11\cdot23\cdot2^{e(a)}\),
where \(e(0)=e(1)=1\), and \(e(a)=\max(2,a-2)\) for \(a\ge2\).
This uses the exact order 4 modulo 4 and the depth 4
of \(T^4-I\) at 2. Squaring at depth at least 2 increases
the depth by one. These are actual full matrix orders
on an unbounded family, with no odd factors beyond
11 and 23.

Use the finite hard-shift panel
\[
          S_2=\{211,179\},\qquad S_6=\{97843\},\qquad
          S_{10}=\{107,1187\}.
\]
The replay certifies the following original witnesses
with one address per reciprocal pair. The other address
is \(-1-a_i\bmod h_i\).

| Shift | Prime | Scalar period \(h_i\) | Address \(a_i\) |
|---:|---:|---:|---:|
| 2 | 211 | 106 | 56 |
| 2 | 179 | 89 | 32 |
| 6 | 97843 | 48921 | 48645 |
| 10 | 107 | 27 | 1 |
| 10 | 1187 | 297 | 21 |
| 10, admitted for repair | 283 | 141 | 42 |

Each prime of the original finite panel separately admits
a depth-one witness at every \(M_a\). For 211 and 179
use the displayed address and digit \(j=0\bmod p\),
giving units 92 and 37. For 97843 the same type of digit
gives unit 47538. For 107 take \(j=1\bmod107\)
on the displayed address, as \(R_{10}(1)=32\cdot107\).
For 1187 take the reflected address \(275\bmod297\)
and \(j=-1\bmod1187\), giving unit 236.
The addresses and these additional digits are compatible
with \(j=0\bmod k_a\) separately for each witness by
the generalized CRT. Each digit lock preserves the
original residual modulo \(p^2\), since
\(\lambda^{2p h_i}=1\bmod p^2\) by binomial lifting.

Nevertheless this panel has no joint return on any
\(M_a\). The 23-part of \(k_a\) forces the displayed
97843 address, so \(j=0\bmod3\). Both 107 phases are
\(1\bmod3\). The return's 11-part forces the reflected
1187 address, which is \(2\bmod3\). This deletes both
107 options and the surviving 1187 option in the
shift-10 domain, independent of the choice for shift 2.
The blocks hold already at scalar depth, so no odd
lift can restore this panel. This is a finite selectable
obstruction, not a statement about all witnesses.

Admit 283 for shift 10. The ordinary phase \(42\bmod141\)
has \(j=0\bmod3\), and it combines jointly with
\(j=56\bmod106\) and \(j=48645\bmod48921\), together
with zero modulo \(k_a\). Add the digits \(j=0\bmod
211,97843,283\). All gcd constraints are paid: the
common factor 2 is paid by 56, the common factor 23
with the return by 48645, and the common factor 3
by 42 and 48645. Each witness digit modulus is
coprime to the other scalar clocks and the return.
Thus every \(M_a\) has a literal simultaneous
depth-one return with units \(92,47538,122\) on
\(211,97843,283\). At \(a=0\) one such index is
\(8570971289038946172\). The uniform statement comes
from the CRT and periodic locks, not from the replay
of finitely many exponents.

A separate precision control uses the genuine shift-10
prime 971. At \(j=26\) it has depth one on a full return
modulo 2. If the optional original index restriction
\(j=968\bmod971^2\) is imposed on the same orientation
\(j=26\bmod97\), the valuation freezes at 2.
The test must be charged only when that extra clock
is actually imposed. This is an auxiliary index
restriction, not an extra witness or a full matrix
return modulo \(971^2\).

## Replay and sources

Run python3 -I -B -O replay.py. The replay constructs the
oriented compatibility graph using scalar and directed
lift tests, verifies the finite deletion certificate,
checks the repaired full-return indices, and checks the
unused-clock precision control. It uses the specified
witness list and no prime panel scan.

Predecessor JR3_signed_return_orientation_graph.zip,
SHA-256 51a92a7ef03674293ca107ef9354f39f389bf50d7ec24107fef357b31345e5cf.
For standard cyclic finite-field facts see
[J.S. Milne, Fields and Galois Theory](https://www.jmilne.org/math/CourseNotes/FT.pdf).
For the optional clause formulation see
[Aalto University, The resolution proof system](https://users.aalto.fi/~tjunttil/2020-DP-AUT/notes-sat/resolution.html).

Published predecessor signed graph: [#3655](https://github.com/Samsen879/a303656/blob/c735023e07e42905c288d8f2672ba211365a1b9d/analysis/jr3-signed-orientation-graph/PROOF.md).
