# CORE-X70 — Target-dependent affine lifts from smaller targets

Write \(N(z)=z\bar z\) and call \(3^c+5^d\), with \(c,d\ge0\), a shift. A shift is legal at a target if it is at most that target. In particular, zero residual is legal.

## A lower bound against arbitrary child witnesses

Fix distinct rational primes \(p_1,\ldots,p_s\) each given as \(N(\pi_j)\) for a Gaussian integer whose conjugate is nonassociate. For example, use \(2+i,3+2i,4+i,5+2i\) with norms \(5,13,17,29\). For \(h\ge1\) set
\[
R=144(p_1\cdots p_s)^h,\qquad n=2R+20.
\]
Allow every child of the form \(m=R+B\), where \(B\) is any shift with \(B\le R/2\). Every such \(m\) satisfies \(1<m<n\). At each child an adversary may return the legal shift \(B\) and any Gaussian integer \(z\) with \(N(z)=R\), including the same \(z\) at every queried child.

Let \(M\) be the number of legal parent exponent pairs. Suppose a procedure uses affine maps \(z\mapsto\alpha z+w\) or \(z\mapsto\alpha\bar z+w\), with \(\alpha\ne0\) and \(\alpha,w\in\mathbb Z[i]\). Its allowed pairs of coefficients and conjugation choices may depend arbitrarily on the target and may be indexed by child. Let \(T\) count distinct maps in their union. The procedure may choose which child and map to use adaptively, and may choose the legal parent exponents after seeing the coordinates. If it must succeed for every legal response, then
\[
2MT\ge (h+1)^s.
\]
This concerns maps applied to individual replies. A transformation combining different replies into a new input is outside the policy.

To see this, first take \(w=0\). Then \(N(\alpha)R=n-A\), where \(A\) denotes the parent shift. Since \(A\ge2\) and \(R>18\), \(N(\alpha)\) must be 1 or 2, and \(A\) would be \(R+20\) or 20. Both are 4 modulo 8 and 2 modulo 3. A shift that is 4 modulo 8 must have \(c\) odd and \(d\) even, and consequently is 1 modulo 3. Thus these maps lift no point. For \(w\ne0\), use \(\zeta=z\) or \(\bar z\) as appropriate. The remaining equality is
\[
2\operatorname{Re}(\alpha\zeta\bar w)=n-A-N(\alpha)R-N(w).
\]
It defines a real line with nonzero normal, intersecting \(N(\zeta)=R\) in at most two points. This also bounds the case \(A=n\), when the image must be zero. So a single map works at at most \(2M\) points. The circle contains the distinct points
\[
12\prod_{j=1}^s\pi_j^{k_j}\bar\pi_j^{h-k_j},\qquad 0\le k_j\le h.
\]
Distinctness follows from Gaussian unique factorization (the norm is a Euclidean function), because each listed factor has rational prime norm and all the corresponding prime classes are distinct. One missed point can be the common response at every child.

For fixed primes \(\log n\asymp h\) and \(M=O((\log n)^2)\), so the map count is \(\Omega((\log n)^{s-2})\). Arbitrary fixed \(s\) is available: given a finite list of odd primes take a positive even multiple \(x\) of their product, and an odd prime \(p\mid x^2+1\). This \(p\) is new. It divides \((x+i)(x-i)\) in \(\mathbb Z[i]\) but divides neither factor, so it factors there into elements of norm \(p\). An element of odd prime norm cannot be associate to its conjugate, since association would make one coordinate zero or make their absolute values equal. Thus no fixed power of \(\log n\) uniformly bounds the permissible map count on all these families. The lower bound applies also to a nonlinear rule whose output always comes from such a menu of affine maps. It leaves unrestricted coordinate-dependent maps and policies selecting other children open.

## An exact transfer with variable translation

Take any positive even \(e\) and any even \(f\ge0\), so \(B=3^e+5^f\equiv2\pmod8\). For every positive divisor \(q\) of \(B/2\), put
\[
u=\frac{B-2q^2}{4q}.
\]
This is an integer since \(B/(2q)\) and \(q\) are odd. For every integer \(t\), the actual child \(m=B+u^2+t^2\) has witness \(z=u+it\) at shift \(B\), and
\[
2m=B+N((1+i)(z+q))
   =3^e+5^f+(u+q-t)^2+(u+q+t)^2.
\]
Indeed the norm increment over \(2N(z)\) is \(4qu+2q^2=B\). Both shifts are legal and signed coordinates can be replaced by absolute values. Taking \(q=B/2\) permits unbounded translation as the genuine exponents vary. This gives every member of each quadratic target family, although membership requires the specified coordinate and does not follow from an arbitrary child witness. Whether there is a transfer that covers a full even arithmetic progression, or settles A303656, remains open in this work.

The comparison point is [PR #3900](https://github.com/Samsen879/a303656/pull/3900), which analyzes exact norm doubling with finite carries and a Pell family.
