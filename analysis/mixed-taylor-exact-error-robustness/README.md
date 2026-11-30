# Exact robust fixed query counts on a mixed p-adic disk

On the \(p=3\) disk of radii \((1,3)\), **one spare query detects every single bad answer modulo \(27\)**. Modulo \(9\), one spare query is insufficient. The exact minima for fixed designs on the literal degree-six grid are:

| Precision | Error-free reconstruction | One erasure or detection of one bad answer | Correction of one bad answer |
|---|---:|---:|---:|
| \(9\) | 3 | 6 | 9 |
| \(27\) | 5 | 6 | 9 |

The same six nodes \(\{0,1,2\}\times\{0,1\}\) attain both detection minima. The same nine nodes \(\{0,1,2\}^2\) attain both correction minima. A node \((x,y)\) means a query at \(a+(3x,27y)\).

## Exact criterion

Let \(M\) be the finite module of restricted polynomial functions modulo \(p^k\), and \(E_S\) evaluation on a fixed set of nodes \(S\). Set
\[
d_S=\min_{0\ne m\in M}\operatorname{wt}(E_S m),
\]
allowing \(d_S=0\) if evaluation has a kernel. This minimum is already attained on \(M[p]=\{m:pm=0\}\). Indeed, multiplying any nonzero \(m\) by its last nonzero power of \(p\) gives an element of \(M[p]\) and can only shrink the support.

Thus \(d_S\ge1,2,3\) are the exact criteria for error-free reconstruction, recovery from one erasure or detection of one bad answer, and correction of one bad answer, respectively. More generally, \(e\) erasures and \(b\) bad answers are jointly correctable exactly when \(d_S>e+2b\).

In particular, if \(r=\dim_{\mathbb F_p}M[p]\), a design of \(r+1\) nodes detects one error exactly when the evaluation rows on \(M[p]\) span its dual and their unique relation has every coefficient nonzero. This is equivalent to every single-row deletion leaving a basis.

## The mixed-radius example

At center zero, the exact image modulo \(27\) consists of
\[
A+Bx+Cx^2+9(D+Ex)y,
\qquad
A,B,C\in\mathbb Z/27,\quad D,E\in\mathbb F_3.
\]
Modulo \(9\), only the first three terms survive, with coefficients in \(\mathbb Z/9\). The description holds at any integral center by translation of the source lattice.

To verify the image directly, use the saturated degree-six basis built from \(h_i=(X_i^3-X_i)/3\) and low monomials. On this disk,
\[
h_1(3x)\equiv -8x,\qquad h_2(27y)\equiv -9y\pmod{27}.
\]
These two elements, their product, \(h_1^2\), and \(1\) generate the displayed image. Among other basis elements, ordinary monomials containing the second coordinate vanish. Multiplying \(h_2\) by any positive-degree low monomial also vanishes. The only surviving \(h_1\)-multiple that can exceed degree two in \(x\) contributes a multiple of \(9x^3\), which equals the same multiple of \(9x\) modulo \(27\). The remaining square \(h_2^2\) vanishes. Independence follows by evaluating at \(y=0,\ x=0,1,2\), then taking the \(y=1\) differences at \(x=0,1\).

After division by \(3^{k-1}\), the subgroup killed by \(3\) is therefore the field-function space
\[
\begin{cases}
a_i, & k=2,\\
a_i+b_i y,\quad b_0+b_1+b_2=0, & k=3,
\end{cases}
\qquad i=x\bmod3.
\]
The three \(a_i\) are independently arbitrary. In particular, \(1-(x-i)^2\) gives an indicator for each of the three residue classes of \(x\). If a class gets fewer than \(d\) queries, its indicator has weight less than \(d\). This proves the lower bounds of six and nine, even if the nodes are chosen anywhere on the disk.

For the six-node rectangle, a nonzero constant on a class contributes weight two. If any slope is nonzero, at least two slopes are nonzero, and each contributes at least one across \(y=0,1\). The distance is exactly two. At precision \(27\), an especially simple check on the received values \(v_{ij}\) is
\[
\sum_{i=0}^2(v_{i1}-v_{i0})=0\pmod{27}.
\]
A single changed answer changes this sum by its nonzero error, up to sign. At precision \(9\), four queries either omit a residue class or meet some class only once. Its indicator gives an explicit ambiguity after one erasure, or an undetectable single error.

For the nine-node rectangle, a nonzero constant on a class gives weight three. A nonzero slope gives exactly two nonzero values in that class, and at least two classes must have nonzero slopes. Thus the distance is exactly three, with equality attained by a class indicator.

## Replay

I checked the full 28-row tensor-binomial value matrix at center \((1,2)\). The active Smith exponents were \(0,0,0\) modulo \(9\) and \(0,0,0,2,2\) modulo \(27\). Every deletion of one row from the six-node design and every deletion of two rows from the nine-node design preserved the corresponding full-grid image size. This shorter replay exhausts the exact subgroup that controls the distance:




This prints \((9,6,2),(9,9,3),(27,6,2),(27,9,3)\). The robust minima are for fixed query designs.
Run the finite socle code replay with `python3 -I -B verify.py`.
