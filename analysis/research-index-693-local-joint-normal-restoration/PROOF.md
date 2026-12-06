# #693 chart 9 → 10: a local two-coordinate correction

**Scope.** This concerns the original index-76, twist-one, q=4, alpha=10,
beta=1 parent of #693 at f563e903d1c083157a5ff3f94d906ce220a12cdf.
The two matched root pairs, with zero-based original rows, are

| Chart 9 root | Chart 10 root | Row-28 carry |
|---|---|---:|
| (10,1,0,0) | (10,0,0,0) | 7 |
| (7,7,0,0) | (7,6,0,0) | 5 |

The earlier full-coordinate obstruction stands. This note gives a
local recovery map after the low tangential root and first normal
equation have been matched. It uses the pinned #217/#322/#334/#345
row eliminations and original evaluator rather than a new census.

## Contract

Let p=11. In each chart write \(y=Y(w)+p e\eta\), with \(Y\) affine
and tangent columns \(D_i\). The restored six-row packet \(H\)
represents the original rows \(14,15,28,29,30,31\) divided by \(p^7\)
modulo \(p^4\). A polynomial calculation in \((w,\eta)\) gives
\(H=pG\) coefficientwise. Modulo \(p\) the two active rows of \(G\) are
\[
C_{14}(w)+M(w)\eta,\qquad C_{15}(w).
\]
The last four rows of \(H\) are \(p^3(R(w),0,0,0)\pmod{p^4}\),
coefficientwise, with \(R\) independent of the normal coordinate.

At a fixed low point of either checked tangent plane, choose
\(\eta=-C_{14}(w)/M(w)\pmod p\). The first normal value can depend on
the two free low tangent parameters. In each matched pair its change
between charts is constant along the plane: \(5\) on the carry-7
pair and \(4\) on the carry-5 pair, in \(\mathbf F_{11}\).

The replay substitutes the two tangent-plane directions
\((3,6,1,0)\) and \((5,7,0,1)\) into the coefficient polynomials.
It checks \(C_{15}=0\), constant nonzero \(M\), constant nonzero
\(t=\partial_{w_0}C_{15}\), and the asserted constant \(R\) on both
planes, in both charts. These are identities in the low tangent
parameters. They do not require equality of the row-14 tangent
gradient across charts or across low points.

For each of these low points, take **any** higher digits with those
same low coordinates. Suppose the current active residuals of \(H\)
divided by \(p^k\) are \((d_{14},d_{15})\bmod p\), where \(k=2\)
or \(3\). Let \(b=\partial_{w_0}\overline{G}_{14}(w,\eta)\).
Use the correction
\[
 y' = y+p^{k-1}uD_0+p^k v e,\qquad
 u=-d_{15}/t,\quad v=-(d_{14}+bu)/M\pmod p .
\]
At each step this is the unique correction to this pivot pair with
the other three tangent corrections fixed to zero. Allowing those
three digits to vary gives \(p^3\) solutions to the two linear
equations. In normalized coordinates \((w,\eta)\) the increment
is divisible by \(p^{k-1}\); multiplying the quadratic remainder by
the leading \(p\) of \(H=pG\) makes it divisible by \(p^{2k-1}\),
hence by \(p^{k+1}\). The same scaled derivative applies at the
next step because the low normalized coordinates are unchanged.
The row-28 carry stays fixed for the same reason. The other three
tail rows still vanish modulo \(p^4\).

Thus one can leave the higher \(w_1,w_2,w_3\) digits fixed and solve
for the two pivot coordinates \(w_0,\eta\) modulo \(p^3\), starting
from their known low residues. In the original equations the 25
initial unit rows and the two successive unit pivots are restored
at the corrected point. All 33 rows then vanish modulo \(p^{10}\);
at precision \(p^{11}\) exactly row 28 retains \(R\,p^{10}\).
This conclusion concerns the specified local chart planes.

## Two native checks and two obstructions

On the carry-7 pair the target's first repair starts from
\(y=(857,10320,1023,0,0)\) and the active packet residual is
\((8,8)p^2\bmod p^3\), giving the original \((8,8)p^9\bmod p^{10}\).
The two-pivot matrix is
\(\left(\begin{smallmatrix}0&8\\6&0\end{smallmatrix}\right)\).
The steps use \((u,v)=(6,10)\), then \((6,7)\). The final target
\(y=(1649,20847,1023,0,0)\) keeps the carry 7 and satisfies all
original rows modulo \(p^{10}\).

On the distinct carry-5 pair the first normal digit moves from 8
to 1. After the source repair and copying later digits to the target,
\(y=(865,2251,6,0,0)\) has original residual \((4,1)p^9\bmod p^{10}\).
The target matrix is
\(\left(\begin{smallmatrix}6&3\\9&0\end{smallmatrix}\right)\).
The steps \((6,5)\) and \((2,2)\) give
\(y=(1173,5518,6,0,0)\). The literal source and target both pass
all 33 rows modulo \(p^{10}\) and both carry \(5p^{10}\) at row 28.

A second-normal digit by itself has zero coefficient in row 15.
It cannot eliminate either nonzero row-15 residue. Separately, if
one fixes the original \(x\bmod p^9\), a literal correction
\(x\mapsto x+p^9 h\) also fails on both bad starts. The original
Jacobian modulo 11 has zero rows 14 and 15, rank 25, and augmented
rank 26 for the required residual. The successful coupled correction
moves earlier original digits. On the carry-7 control the first
changed original digit is at \(p^4\).

## Replay

Run from this directory, using the earlier coefficient-obstruction
checker as a byte-pinned loader and the same seven public staged files:

    python3 -I -B verify.py PREVIOUS_VERIFY_PY STAGED_ROOT

The required loader is the [pinned #3411 verify.py](https://github.com/Samsen879/a303656/blob/1ea34d04ed8247b2bdab39a704e6b3024b0168e9/analysis/research-index-693-chart-lift-obstruction/verify.py),
SHA-256 930eea7b28c61052125bed966783635a647f398be5cdbbbd646c9a26767d514a.
Its PINS.json identifies the seven exact public files. Only its setup
and two chart builders are called. This replay substitutes the new
plane coefficients, solves the two local systems, independently
checks the original-coordinate derivative and evaluates every
original row of each corrected point. The 1,452 signed entries and
the previous standalone audit are outside this run.
