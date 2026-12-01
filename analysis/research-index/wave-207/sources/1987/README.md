# Exclude integral septic deformations by the odd-support norm ratio

**The original Kummer target is excluded on the entire irreducible three-parameter family**
\[
S_{a,b,k}(X)=X^7+7a(X-t)+7b(X-t)^2-k,
\qquad a,b\in\mathbb Q\cap\mathbb Z_7,\quad k\in\mathbb Q.
\]
Both deformation coefficients vary freely in \(\mathbb Z_7\). The exclusion combines a norm-ratio criterion for **any odd-degree support** with an all-depth Newton polygon argument at \(7\). It leaves the original \(T\) and \(C\) **UNKNOWN**.

### Norm-ratio criterion

Let \(S\in\mathbb Q[X]\) be monic, squarefree, of degree \(r\), and coprime to \(H(X)=(t-X)G(X)J(X-t)\). Use the original odd coordinate \(z=A_0/(X-t)\), where \(A_0=-G(t)J(0)\). The monic transformed support is
\[
u(z)=\frac{z^rS(t+A_0/z)}{S(t)}.
\]
For a root \(\beta\) of \(J(X-t)\), put \(K=\mathbb Q(\beta)\) and \(z_\beta=A_0/(\beta-t)\). The exact identity is
\[
\frac{u(z_\beta)}{z_\beta}
=z_\beta^{r-1}\frac{S(\beta)}{S(t)}.
\]

At good split primes the designated target has word \([z]\). The full words therefore force the right-hand side to be square in \(K(i)\). Indeed, if it were nonsquare there, take the normal closure of its quadratic extension and a Frobenius class represented by an automorphism fixing \(K(i)\) and flipping the square root. At a place with this representative, the prime of \(K\) has degree one, the rational prime splits in \(\mathbb Q(i)\), and the relevant word coordinate disagrees. Chebotarev gives a positive-density set of these rational primes after removal of one finite bad set for the fixed \(S\). [Chebotarev density theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf)

The literal sextic is irreducible, so \([K:\mathbb Q]=6\). An element of \(K\) square in \(K(i)\) is a square or a negative square in \(K\), and both have square norm in even degree. Since \(J_6\) is square,
\[
\boxed{\quad
[\operatorname{Res}_X(S,J(X-t))]
=[J(0)]^{\,r-1}
\quad\text{in }\mathbb Q^\times/\mathbb Q^{\times2}.
\quad}
\]
Here \(N(z_\beta)=A_0^6J_6/J(0)\), and the denominator \(S(t)^6\) is square. In particular, the resultant must be a rational square for **every odd-degree support** under these hypotheses.

### Why the deformed supports fail

If \(v_7(k)<0\), all roots of \(S_{a,b,k}\) have negative valuation. The ordinate there is \(-J_6X^{34}\) times a principal unit. Some local component has odd degree, hence odd residue degree, and \(-1\) is nonsquare in that component.

If \(k\) is integral at \(7\), the support reduces to \((X-k)^7\). At residues \(k=0,5,6\bmod7\), the ordinate is a nonsquare unit in an odd-degree component. At residues \(1,3,4\), the sextic resultant is \(J(k-t)\bmod7\), respectively \(6,5,5\). This contradicts the square norm required by the full words.

It remains to treat \(k\equiv t\equiv2\pmod7\). Write \(d=X-t\). All nonleading coefficients of \(S(t+d)\) are divisible by \(7\). If \(v_7(S(t))=1\), the polynomial is Eisenstein and has a totally ramified degree-seven component with \(v_7(d)=1/7\). Otherwise, let \(j\) be the first index in \(1,2,3\) whose coefficient has valuation one. Such a \(j\) exists because the cubic coefficient is the unchanged \(35t^4\). The rightmost Newton polygon segment joins \((j,1)\) to \((7,0)\): earlier coefficients have valuation at least two, and later ones are above the segment. Its \(7-j\) roots all have valuation \(1/(7-j)\). The denominator forces ramification index at least \(7-j\), so these roots form a single totally ramified component of that degree. [Newton polygon root valuations](https://docs.magma-maths.org/LocalFields/PAdicRingsAndTheirExtensions/polynomials.html)

For \(0<v_7(d)<2\), the literal coefficients give
\[
G(t+d)/d\equiv5,\qquad J(d)/d^4\equiv5
\]
in the residue field. On the component just found, \(H(t+d)/d^6\equiv-25\) is nonsquare in \(\mathbb F_7\). This excludes the entire collision disk, even when both deformation coefficients cancel their first available linear terms modulo \(49\).

The same proof applies to any monic \(7\)-integral degree-seven support reducing to \((X-r_0)^7\) when either \(r_0\ne t\bmod7\), or \(r_0=t\bmod7\) and its shifted constant has valuation one or one of its first three shifted coefficients has valuation one. The rational norm-ratio criterion is more general than this local exclusion.


### Reproduction

Run `python3 -I -B replay.py` with SymPy installed. This is a scoped result. Extends #1984 to two freely varying 7-integral deformation coefficients. Gives the sextic square-norm constraint for any odd support and exact Newton polygon controls. Original T and C in general remain UNKNOWN.
