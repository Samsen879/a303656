**The eight positive offsets are exhaustive for fixed algebraic-cover identities with infinitely many literal rational lifts.** This holds at every finite cover degree. In particular, no such cover adds one of the four offsets \(2,9,10,25\). The obstruction combines integrality on the Pell torus, odd-degree norm descent, and four small-prime witnesses.

Precisely, let \(X/\mathbb Q\) be a fixed smooth geometrically integral curve with a nonconstant map to the compactified Pell conic
\[
T:\ Y^2-5W^2=1.
\]
Suppose \(t(W/5)+e=A^2+B^2\) on \(X\), with \(A,B\in\mathbb Q(X)\), where \(t(z)=500z^4+180z^2\). If infinitely many points of the literal progression
\[
Y+W\sqrt5=\beta^{R+Mk},\qquad \beta=9+4\sqrt5,\quad k\ge0
\]
have rational lifts on \(X\), then for \(0\le e\le44\) the offset must be in \(\{0,4,5,16,17,18,26,29\}\). The constants \(R,M\) are pinned in the replay.

### Integral lifts force a translated power map

Pass to the smooth projective model of \(X\), and let \(X^\circ\) be the preimage of \(T\). The map \(X^\circ\to T\) is finite. Its affine coordinate ring has finitely many generators integral over \(\mathbb Q[Y,W]/(Y^2-5W^2-1)\). Clear the constant denominators in their monic equations by inverting a fixed finite set \(S\) of primes. At a rational lift of a literal integral Pell point, each generator then takes a rational value integral over \(\mathbb Z[S^{-1}]\), hence in \(\mathbb Z[S^{-1}]\). This denominator control applies even if the displayed norm coordinates have poles elsewhere on \(X\).

By Siegel’s theorem, infinitely many such points force genus zero and at most two geometric points at infinity. Over \(\mathbb Q(\sqrt5)\), the base coordinate \(u=Y+W\sqrt5\) omits \(0,\infty\), so there must be exactly one point over each. Each has multiplicity equal to the cover degree \(d\). [Siegel’s original work and translation](https://link.springer.com/book/10.1007/978-88-7642-520-2), [Lang, *Integral points on curves*](https://www.numdam.org/articles/10.1007/BF02698777/)

Choose a literal rational lift \(P_*\), with base value \(u_*=\beta^{R+Mk_*}\). Over \(\mathbb Q(\sqrt5)\), take the genus-zero coordinate \(v\) with a simple zero and pole at the two omitted points and \(v(P_*)=1\). Comparing divisors gives \(u=u_*v^d\). Quadratic conjugation exchanges the two omitted points and fixes \(P_*\), so it sends \(v\) to \(v^{-1}\). Thus \(v\) descends as a coordinate on the same norm-one torus. This handles the translate directly from an actual lift.

### All degrees reduce to four local tests

Write \(d=2^j m\), with \(m\) odd, and pass to the intermediate torus coordinate \(v'=v^m\). The extension of function fields has degree \(m\). If \(G=t(u_* (v')^{2^j})+e\), with \(t\) here evaluated via the corresponding \(W/5\), is a Gaussian norm upstairs, taking the extension norm makes \(G^m\) a Gaussian norm downstairs. Dividing the norm coordinate by \(G^{(m-1)/2}\) makes \(G\) itself a norm. Thus only translated \(2\)-power maps need testing.

For each remaining offset the following table gives a torus point \(U\bmod p^2\). The replay constructs it by the rational conic chart with the indicated parameter and sign.

| Offset \(e\) | Inert prime \(p\) | Chart parameter | Sign | \(t(U)\bmod p^2\) | Odd order bound \(h\) |
|---:|---:|---:|---:|---:|---:|
| 2 | 11 | 1 | − | 20 | 55 |
| 9 | 31 | 1 | − | 146 | 465 |
| 10 | 11 | 4 | + | 34 | 55 |
| 25 | 179 | 1 | − | 4808 | 15931 |

In every row \(t(U)+e\) has valuation one. Both \(U/\beta^R\) and \(\beta^M\) have order dividing \(h\) modulo \(p^2\), so \(U/u_*\) does too for **every** literal translate. Since \(h\) is odd, \(U/u_*\) is a \(2^j\)-th power for every \(j\). Its selected root has odd order modulo \(p\), so it is in the rational chart \(W/(Y+1)\). Lifting that chart parameter in its residue class modulo \(p^2\) gives infinitely many rational source points with the same valuation-one obstruction. Finitely many poles of \(A,B\) may be avoided. A sum of rational squares has even valuation at an inert prime, giving the contradiction.

The replay also verifies the 33 pointwise exclusions and the original eight identities. As a positive cover control, \(u=\beta^R v^2\) lifts every literal index with \(v=\beta^{Mk/2}\). The half-unit \(\beta^{R/2}v\) gives the original \(+16\) coordinates, with the required denominator dividing out modulo 25. All **47 original negative gates** remain on the unchanged progression, including \(2t+73\equiv17108403\bmod4259^2\).

This exhaustion concerns fixed covers with infinitely many rational lifts. A fixed branched cover may still have finitely many literal lifts, and isolated integer representations at the four offsets remain open.



## Replay

Run `python fixed_cover_veto.py` for the four exact prime-square tests and the literal original gates. This does not exclude isolated points or other base progressions.
