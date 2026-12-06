# A common-translation quotient for odd-prime third lifts

Let F be a polynomial map with p-integral coefficients, p odd, x0 a
mod-p solution and x1 one mod-p^2 lift. Take K spanning the right
kernel of J = DF(x0) mod p and W spanning its left kernel, with any
gauge equation included. A mod-p^2 parent x1+pKt extends to p^3
exactly if Q(t)=W F(x1+pKt)/p^2 is zero mod p. This is well defined
on parents, since shifting the representative by p^2v changes the
quotient by WJv=0. Taylor expansion makes Q quadratic. Evaluate it
at 0, e_i, 2e_i and e_i+e_j to recover its coefficients.

For a component with linear coefficients l and symmetric Hessian H,
a direction d preserves all its values if and only if Hd=0 and ld=0:
the difference is (Hd)·t + ld + d^T H d/2. Stack those rows over every
component to obtain the full common translation subspace D. Enumerate
a complement (pivot-coordinate axes). If h quotient points pass and
k=dim ker J, there are h·p^dim D eligible mod-p² parents and
h·p^(dim D+k) mod-p³ solutions over the starting residue.

Run `python replay.py` (stdlib) for the frozen #168 regression and
a different held-out polynomial. In 19 sextic cases the layer reduces
from 161051 candidate parents to 121 quotient positions, an exact
count reduction, not a wall-time factor. The 12 dimension-three octic
survivors reduce to dimension two; all 66 octics fail by p^3.
In the 26 sextic representative strata the verified aggregate is
2085556 eligible parents, producing 35147568282046 mod-1331 solutions.
Counts are for gauge-fixed frozen strata, not a new finite-field
census.

Do not use the quotient as a fourth-lift quotient: the included
nonlinear held-out case has two parents in the same third-lift coset,
both lifting to 27, but only one to 81. The independent brute force
and z^3 equation difference certify the split. The finite work is not
an exact p-adic lifting theorem.
