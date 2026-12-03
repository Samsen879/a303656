# Two-coset readout certificate on the original #1948 H91 class

This proof specializes a finite residue-cycle certificate to the
authentic signed anchor \(k=-56/325\) and prime \(p=213247\).
It certifies divisibility of a literal published polynomial readout.
The certificate supplies no actual anchored square or H91 witness.

## Reusable certificate

Let \(x_j\) be an integer orbit with affine step \(x\mapsto Ax+b\).
Fix a positive modulus \(q\). A proposed cell is the full congruence
class \(r+q\mathbb Z^n\) of a canonical representative \(r\).
Give a finite labeled list of distinct cells, a seed label, and one
successor label for each cell. Check the native seed modulo \(q\) and
check \(A r+b\equiv r_{\rm next}\bmod q\) on every supplied edge.
Walk the supplied edges once from the seed, requiring that each cell
occurs exactly once and that the final successor is the seed. The
result is exactly the reachable residue cycle. In particular there
are no omitted residues, duplicate residues, or unreachable
components. This check uses the supplied cycle and does not discover
it by scanning the orbit or the ambient residue space.

For an integer polynomial \(P\), positive denominator \(d\mid q\)
and fixed integer offset \(s_r\) assigned to each cell, verify
\[
P(r)\equiv s_r\pmod d
\]
at the cell representative. Since an integer polynomial respects
congruences, this is necessary and sufficient for
\((P(x)-s_r)/d\) to be integral for **every integer lift** in the
corresponding cell. The same rule works for a signed or negative
lift of a canonical representative. The exact orbit satisfies it
by the checked seed and transitions. If \(d\nmid q\), this checker
requires additional precision or a separate proof. A success
at the canonical representative alone does not supply that proof.

## Authenticated original class

Use the published \(E,S\) and \(\beta=39480499+2496966\sqrt{250}\).
The #1948 CRT fixes the class
\[
t=t_0+mj,\qquad
t_0=8784575327176108268279124,\qquad
m=13031136386507535077855486.
\]
The readout uses the original coordinates
\[
X_n+Z_n\sqrt{250}=\beta^n,\qquad n=E+St,\qquad j\ge0.
\]
The adapter authenticates the exact archived code and proof, decodes
the small CRT branches, and recomputes \(t_0,m\). It uses binary
powering only modulo \(q=p^4=2067910415182626094081\).
The seed pair is
\[
s=(521654104743955076062,727817682411303786139)
\]
and multiplication by \(\beta^{Sm}\) is minus the identity modulo
\(q\). Thus the original progression has exactly the cells
\(s+q\mathbb Z^2\) and \(-s+q\mathbb Z^2\). The verifier checks
the two edges and the original source residue
\(X_{E+St_0}\equiv 53794p^3\pmod{p^4}\).

The original coefficients for this anchor are
\[
A=1859036400,\qquad B=33264,\qquad C=6479200,\qquad H=43192,
\qquad H^2=A+B+C.
\]
With \(r=C-A-B\), use the literal polynomial
\[
P(X,Z)=H^2+500(A+B)Z^2.
\]
This is the right-hand side of the published necessary relation
\(U^2+10V^2=P(X_n,Z_n)\) for a true anchored square.
It is defined on the whole Pell orbit regardless of whether the
anchored square exists. The two-cell certificate verifies
\((P-r)/p^4\) integral on both full cells, solely from their residues.

## Affine-span obstruction and exact-depth refinement

The affine span of the two residues modulo \(q\) contains the
origin. Indeed \(q\) is odd, and with \(h=(q+1)/2\) the integral
affine combination \((1-h)s+h(-s)\) reduces to zero.
Thus every affine lattice containing the actual orbit has some
element congruent to \((0,0)\bmod q\). The literal polynomial fails
there:
\[
P(0,0)-r=2(A+B)\equiv177883\not\equiv0\pmod p.
\]
The formula cannot be extended to an integral quotient on any one
such full affine lattice.

On the true orbit, the exact norm equation gives the additional
identity
\[
P(X_n,Z_n)-r=2(A+B)X_n^2.
\]
The exact norm equation follows from the checked norm of \(\beta\)
and multiplicativity. Both cells have exact real-coordinate
valuation 3, and \(2(A+B)\) is a \(p\)-unit. Hence the numerator
has exact \(p\)-valuation 6 everywhere on the original progression.
Dividing by \(p^6\) gives residue 26114 modulo \(p\) on both phases.
This stronger conclusion uses the Pell equation. In the plus cell,
adding \(q\) to the second canonical coordinate leaves the residue
cell unchanged and changes the numerator by an amount of exact
valuation 4. The two-cell certificate alone therefore cannot justify
dividing by \(p^6\) on every lift.

This failure concerns the literal \(Z^2\) polynomial. A different
polynomial \(2(A+B)X^2\) has the same values on the exact conic
and different values off it. The affine-span obstruction does not
preclude using that conic-equivalent readout.

## Inputs and cold replay

The exact public source bytes were compared with the immutable Git
blob IDs and are pinned by SHA-256 in the adapter. The replay parses
only selected AST data. It never runs the upstream scans.

| Included file | Source at #1948 head | Git blob |
| --- | --- | --- |
| `source/1948-h91_crossphase.py` | [Pell coefficients and frozen index](https://github.com/Samsen879/a303656/blob/50774edc3f24663964316b0327a1c37d4e58ea18/analysis/analysis/h91_single_lift_anchored_factor_height_wave202/h91_crossphase.py) | `4985c252c37bfb4090b4bb97bfccc45a3e86d523` |
| `source/1948-factor_height.py` | [CRT and signed anchor](https://github.com/Samsen879/a303656/blob/50774edc3f24663964316b0327a1c37d4e58ea18/analysis/analysis/h91_single_lift_anchored_factor_height_wave202/factor_height.py) | `82595831f08a5190d7929ab922020b7bc1b63def` |
| `source/1948-theorem.md` | [Literal readout and source scope](https://github.com/Samsen879/a303656/blob/50774edc3f24663964316b0327a1c37d4e58ea18/analysis/analysis/h91_single_lift_anchored_factor_height_wave202/theorem.md) | `d61ee51bc0e75026f9a0671f95d6695fa0587d3d` |

```sh
sha256sum -c SHA256SUMS
python3 -B -O native_1948.py --expect receipt.json
```

The receipt includes rejection of an omitted phase, an unreachable
extra phase, a forged phase offset, and an unsupported precision
increase. Cold replay uses only the Python 3.12.16 standard library.
The general proof is the modular induction above. No Lean
compilation was run.
