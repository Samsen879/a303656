**The minimum index for two independent digits over \(\mathbb F_\ell\) is \(\ell^{e_1+e_2}\), where \(e_i\) is the first primary-torsion depth at which the joint read image has dimension \(i\).** At the native H91 anchor, releasing the two frozen \(199\)-digits costs \(199^2\). A one-layer refinement of the same archive gives a sharp \(199^3\) counterexample to multiplying the two separate one-read costs.

### Two-direction criterion

Let \(K\) preserve the old marks, let \(\Gamma\subset K\) be the archived lattice, and let
\[
G=(K/\Gamma)[\ell^\infty].
\]
After quotienting the read space by the image already available on \(\Gamma\), suppose the two desired digits give a joint homomorphism \(F:G\to\mathbb F_\ell^2\). Put
\[
W_e=F(G[\ell^e]),\qquad e_i=\min\{e:\dim W_e\ge i\}.
\]
If \(e_2\) is undefined, no extension inside \(K\) frees both reads. Otherwise the minimum index for an extension that reaches **every pair** is \(\ell^{e_1+e_2}\). A single specified pair can require less.

For the lower bound, take two cyclic summands of a successful subgroup whose generators have independent images. If their orders are \(\ell^a,\ell^b\), with \(a\le b\), then \(a\ge e_1\) and \(b\ge e_2\). For the upper bound, take one element from \(G[\ell^{e_1}]\) and a second from \(G[\ell^{e_2}]\) with independent images. Their generated subgroup has order at most the stated product and attains the lower bound. In Smith coordinates, \(W_e\) is the span of the read columns of cyclic generators whose orders are at most \(\ell^e\). Multiples of the larger-order generators contribute zero to an exponent-\(\ell\) read.

### Native \(199\)-digit control

Write \(p=199,\ q=6367\), and use the literal anchor and marked steps \(J,S\) in the replay. In coordinates
\[
(j,n)=(j_*+Jr,n_*+Ss),
\]
the earlier \(11,23,47\) gates and the fixed-offset panel stay fixed. The \(p\)-root modulo \(p\) and the \(q\)-label modulo \(32\) also stay fixed. The **two reads being released** are the first \(p\)-lift and the remaining digit of the \(q\)-label. After dividing the first read by its tangent unit \(75\), their matrix over \(\mathbb F_{199}\) is
\[
F(r,s)=
\begin{pmatrix}101&197\\160&112\end{pmatrix}
\binom rs,\qquad \det F=90\bmod199.
\]

The original two-arm archive has shifts \((r,s)=(pq u,qv)\), so it already has a one-dimensional image. Its component fixing both reads is \(\Gamma_0=pq\mathbb Z^2\). From that component, the \(p\)-primary quotient has two order-\(p\) generators with independent images. The minimum index is \(p^2\), attained by \(q\mathbb Z^2\).

For a sharp obstruction to multiplying the separate costs, refine the frozen component to
\[
\Gamma_1=q\langle(p,0),(0,p^2)\rangle.
\]
Its \(p\)-primary Smith orders are \(p,p^2\). The order-\(p\) image is the line through \(F(q,0)=(98,39)\). Each coordinate is individually free at index \(p\), but they move on the same line. The joint filtration has \(e_1=1,e_2=2\), so full control costs **\(p^3\)**, again attained by \(q\mathbb Z^2\).

Two actual controls in that lattice are:

| Shift \((r,s)\) | Joint read | Native result |
|---|---|---|
| \(q(127,46)\) | \((1,0)\) | \(Q\equiv75p\bmod p^2\), label \(671\), \(Q\equiv2015q\bmod q^2\) |
| \(q(84,63)\) | \((0,1)\) | \(Q\equiv156p^2\bmod p^3\), label \(2463\), \(Q\not\equiv0\bmod q\) |

This full release still leaves a precise deeper obstruction. Whenever label \(671\) is retained in \(q\mathbb Z^2\), the step units reduce to the identity at \(q\) and are \(p\)-torsion modulo \(q^2\). Reduction is injective on that torsion, so the \(q^2\) residue stays \(2015q\). Control of the two \(199\)-digits therefore leaves the \(6367^2\) lift unresolved on the retained-label branch.

The replay passed. The result concerns the exact index for local digit reachability with the old marks retained. A rational norm or square certificate requires further arithmetic.

Run `python3 -B verify.py`; one-direction antecedent [#2907](https://github.com/Samsen879/a303656/pull/2907).
