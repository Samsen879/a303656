**One oblique stride reduction by a factor of \(6367\) suffices, and that index is minimal.** It gives a rank-two family on which both valuations are exactly two, while preserving the literal anchor, the full \(199^3\) read, the \(6367\) root label, and the archived fixed-\(w_1\) local panel.

### The minimal modification

Put \(p=199,\ q=6367,\ S=157081129293072600000,\ J=13S\). Use the archived anchor
\[
(j_*,n_*)=(136817663614266234600099,\ 10995679050515117110960).
\]
Within the marked strides \(J,S\), the requirements \(p^2\mid Q\) and \(6367\)-label \(671\) give two rows modulo \(p\), with coefficients \((101,197)\) and \((160,112)\). Their determinant is \(90\bmod p\). Thus the simultaneous first-digit component is exactly
\[
(j,n)=(j_*+pJr,\ n_*+pSs).
\]
The full archived two-arm family also contains points with \(v_p(Q)=1\), so fixing the \(199\)-digit first requires restricting to its corresponding component. [Archived anchor and marked panel](https://raw.githubusercontent.com/Samsen879/a303656/66e3d3e/analysis/h91-coupled-inert-residue-cover/replay_coupled.py)

On the simultaneous component, the exact next reads are
\[
\frac{Q}{p^2}\equiv190+13r+49s\pmod p,\qquad
\frac{Q}{q}\equiv2015+2822r+3950s\pmod q.
\]
These are affine identities. The two step units are principal at the indicated depths, so their products add the first-order increments. To preserve \(Q\equiv190p^2\bmod p^3\), take
\[
H=\{(r,s):s\equiv150r\bmod p\}
  =\langle(1,150),(0,p)\rangle.
\]
The intersection with the original archived class is \(qH\), of index \(q^2\) in \(H\). There \(Q/q\equiv2015\bmod q\), so the \(q^2\) lift is impossible.

Every lattice between \(qH\) and \(H\) corresponds to a subspace of \(H/qH\simeq\mathbb F_q^2\). It reaches the lift iff the form \(2822r+3950s\) is nonzero on its image. Thus the smallest possible enlargement has index \(q\) over \(qH\). Choose
\[
H'=\langle(1,150),(0,pq)\rangle.
\]
This reduces the stride \(q(1,150)\) to \((1,150)\) and preserves the transverse stride. The read on the new direction is \(3191\bmod q\), a unit. The same index change in the direction \((1,567897)\) would fail, since that direction lies in the kernel of the \(q\)-read.

### Exact even-even family

Write \((r,s)=(r,150r+pq u)\) in \(H'\). Then
\[
q^2\mid Q\quad\Longleftrightarrow\quad r\equiv3976\pmod q.
\]
For \(r=3976+qt\), one further lift gives
\[
Q/q^2\equiv4648+3191t+2909u\pmod q.
\]
This follows by taking the \(q\)-th powers of the two principal step units. For example, \(3191t+2909u\equiv0\bmod q\) defines a full-rank affine sublattice of index \(q^2\) in \(H'\) with exact valuations \((2,2)\). That index is minimal for an entire affine sublattice with exact \(v_q(Q)=2\). The first factor \(q\) fixes the \(q^2\) lift. At the next digit, any nonzero stride in the indicated linear read would eventually hit zero.

Two concrete points, specified by the literal anchor and the displayed exponent map, are:

| \(r\) | \(s\) | \(Q\bmod p^3\) | \(Q\bmod q^3\) |
|---:|---:|---:|---:|
| 3976 | 596400 | \(190p^2\) | \(4648q^2\) |
| 10343 | 1551450 | \(190p^2\) | \(1472q^2\) |

The marked panel survives already under \(J,S\). At each archived panel modulus \(m\), \(B^S\) is the identity modulo \(5m\). The raw unit numerator \((7969,2520)^J\) acts as a unit scalar, with the \(31\)-row checked on the actual numerator eigenline. It is the identity at the \(128\) and \(3125\) rows. The fixed-\(w_1\) polynomial is homogeneous of degree four, so the remaining square-class reads are preserved. The replay checks the anchor and both new points directly. [Archived fixed-offset polynomial](https://raw.githubusercontent.com/Samsen879/a303656/66e3d3e/analysis/h91-coupled-inert-residue-cover/prior_check.py)

The replay passed. This gives an infinite family passing the retained local panel and both valuation gates. A full norm or integer square certificate remains a separate condition.

Replay with `python3 -B verify.py`. Antecedent: [archived residue-mass obstruction #2900](https://github.com/Samsen879/a303656/pull/2900). An even-even point passes these local vetoes only; no rational witness or pointwise solution is implied.
