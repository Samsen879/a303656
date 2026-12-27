# CORE-X44 — Gaussian-power pinning in exact norm identities

**Status:** Explicit representation families and a coverage bound for two specified transfers. A303656 remains open.

Write \(N(z)=z\bar z\), \(\pi=2+i\), and \(\mathcal O_f=\{u\pi^f,u\bar\pi^f:u\in\{1,-1,i,-i\}\}\). All arguments allow \(f=0\) and \(d=0\). Taking absolute values of the real and imaginary parts of the final Gaussian coordinate gives the required nonnegative square coordinates.

## Multiplication by an integral quaternion of norm \(3^k\)

For \(q=\alpha+\beta j\) with \(\alpha,\beta\in\mathbb Z[i]\) and \(jz=\bar z j\),
\[
q(z+w j)=Z+Wj,\qquad Z=\alpha z-\beta\bar w,\quad W=\alpha w+\beta\bar z .
\]
Consequently \(N(Z)+N(W)=3^k(N(z)+N(w))\) when \(N(\alpha)+N(\beta)=3^k\). The input is pinned by \(w\in\mathcal O_f\) and the output by \(W\in\mathcal O_d\). A natural target lift takes a predecessor \(m=3^e+N(z)+5^f\) to \(n=3^k m\), with \(c=e+k\). The upper bound below allows an independently chosen output exponent \(c\ge0\), so it covers every target \(n=3^c+N(Z)+N(W)\) obtained from the pinned multiplication.

For \(k\ge1\), there are no admissible degenerate multipliers with \(\beta=0\). Indeed, a Gaussian integer of norm \(3^k\) is divisible by \(3\) when \(k\ge1\): the two squares in its norm must both vanish modulo \(3\). Then \(W=\alpha w\) would be divisible by \(3\), which is impossible since \(N(W)=5^d\). For \(\beta\ne0\), the equation for \(W\) fixes \(\bar z=(W-\alpha w)/\beta\). The quotient must belong to \(\mathbb Z[i]\). Thus for each fixed \(q,w,W,c\) there is at most one target.

For \(2\le n\le X\), positivity gives \(5^d,3^c\le X\), \(5^f\le X/3^k\), and \(3^k\le X\). There are \(O(3^{3k/2})\) integral multipliers at norm \(3^k\), since three coordinates each lie between \(-3^{k/2}\) and \(3^{k/2}\) and the last has at most two choices. Hence all \(1\le k\le K\) contribute at most \(O(3^{3K/2}(1+\log X)^3)\) targets. All \(k>K\) satisfy \(n\equiv3^c\bmod 3^{K+1}\). The residues for \(c\ge K+1\) coincide, and there are at most \(K+2\) residues in total. This gives at most \((K+2)(X/3^{K+1}+1)\) large-multiplier targets. Taking \(K=\lfloor (2/5)\log_3 X\rfloor\) gives the unconditional bound
\[
O\!\left(X^{3/5}(1+\log X)^3\right).
\]
The bound includes arbitrary products of such left multipliers, since their product has norm \(3^k\). Quaternion conjugation sends right multiplication to left multiplication and preserves the two orbit conditions, so the same estimate applies to right multiplication. Multipliers acting alternately on the left and right are outside this argument.

There is an explicit family within the transfer. Take \(\alpha=1+i,\ \beta=1,\ w=\pi^f,\ W=\pi^d\). Then \(z=\overline{W-(1+i)w}\) and \(Z=(1+i)\overline W-3\bar w\). For every \(e,f,d\ge0\), the corresponding lift is
\[
3\bigl(3^e+5^f+N(\pi^d-(1+i)\pi^f)\bigr)
=3^{e+1}+5^d+N\bigl((1+i)\bar\pi^d-3\bar\pi^f\bigr).
\]
There is no integrality condition left in this family. For example \(e=f=d=0\) gives the lift \(3\mapsto9\), with output square coordinates \(2,1\). Fixed \(f,d\) or growing choices of either still lie under the bound above.

## Sum and difference of Gaussian coordinates

The Gaussian parallelogram identity gives \(N(z+w)+N(z-w)=2(N(z)+N(w))\). With predecessor \(m=3^e+N(z)+5^f\), set \(n=2m+3^e\) so the new three-power is \(3^{e+1}\). To pin the five-power take \(w=\pi^f\), \(z=w+\pi^d\). This gives a second explicit family, for every \(e,f,d\ge0\),
\[
2\bigl(3^e+5^f+N(\pi^f+\pi^d)\bigr)+3^e
=3^{e+1}+5^d+N(2\pi^f+\pi^d).
\]
For example \(e=f=d=0\) gives \(6\mapsto13\). For any pinned transfer of this form with \(w\in\mathcal O_f\), \(z-w\in\mathcal O_d\), the output pins \(z\) once \(w\) is given. The predecessor norm identity gives \(2\cdot5^f\le n\), and the output gives \(5^d,3^{e+1}\le n\). There are therefore \(O((1+\log X)^3)\) targets up to \(X\), including all unit and conjugate choices. This bound also holds with an independently chosen output exponent \(c\) in place of \(e+1\).

Any infinite fixed arithmetic progression has order \(X\) members up to \(X\). Even the union of these transfer families therefore misses a relative density one subset of every fixed progression. The bounds count targets of the specified pinning mechanisms. They give no conclusion about representations by other legal rows, or about transfers that begin with an unrestricted four-square predecessor.
