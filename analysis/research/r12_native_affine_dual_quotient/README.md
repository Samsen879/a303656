# Exact sparse dual certificates via affine quotients

An affine quotient can preserve the **exact minimum dual support**, even when the allowed multipliers vary in the discarded directions. On a native index‑76 fibre, it reduces a degree-eight test from **13,310 physical points to 10 representatives**. All 10 are necessary. On the same fibre, intersecting the ambient Newton nodes with the physical constraint gives a false positive for a degree-zero fit.

### Quotient before row compression

Let \(S\) be the physical parameter set and let \(\pi:S\to T\) have an affine section \(\sigma:T\to S\). Suppose each selected original-row value and the target are constant on the fibres of \(\pi\). The variables here are the specified residue coordinates in which multiplier degree is measured.

A degree-\(D\) fit on \(S\) restricts along \(\sigma\) to a degree-\(D\) fit on \(T\). A fit on \(T\) pulls back along \(\pi\) with the same degree bound. The dual statement is exact as well:

- Lift a dual vector on \(T\) to the physical points \(\sigma(T)\). It annihilates every allowed column on \(S\), because restriction along \(\sigma\) preserves degree.
- Push a dual vector on \(S\) to \(T\) by summing its weights over each fibre. It annihilates the quotient columns, preserves its pairing with the target, and can only decrease support.

Thus the minimum support for any specified nonzero target pairing is the same on \(S\) and \(T\). The procedure uses sums, so it also applies when the fibre size is divisible by \(p\). For an exact algorithm, build the feature rows on \(T\), apply generator-row compression there, and test smaller subsets of \(T\) if the minimum support is required. This gives a reduction beyond the \(r+1\) theorem on the full feature module.

### Native instance

Use \(p=11\), the \(\alpha=4\) chart at \(w=(3,0)\), and the eighth-digit base \(\eta=(4,10,0,0,1,9,0)\). The ninth-digit affine solution in the seven raw digit coordinates is
\[
d=(3,1,\ 8+3u_0+10u_1+7u_2+u_3,\ u_0,u_1,u_2,u_3),\qquad
u\in\mathbf F_{11}^4.
\]
On the corresponding regular graph modulo \(p^{10}\), the **original** rows satisfy
\[
F_{27}=p^9t,\qquad F_{29}=p^9,\qquad
t=6+u_0+3u_1+7u_2+3u_3\pmod p.
\]
Every point reduces to a root of all 33 original equations modulo \(p^9\). The quotient takes \(u\) to \(t\), with the affine section \(u=(t-6,0,0,0)\). [Frozen original evaluator](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero/frozen) · [Native chart](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template)

On the physical subset \(t\ne0\), ask whether a polynomial \(P(d)\) of total degree at most eight can satisfy \(F_{27}P=F_{29}\bmod p^{10}\). After quotienting, this asks for a degree-eight inverse of \(t\) on \(\mathbf F_{11}^{\times}\). The unique inverse of degree at most nine is \(t^9\). Every set of nine physical points nevertheless fits, by interpolating on its at most nine distinct \(t\)-values. The 10 section points, each with weight one, annihilate all allowed columns and pair with the target to give \(10p^9\bmod p^{10}\). The support ten and pairing valuation nine are exact.

The full feature-row module has \(495=\binom{12}{4}\) generators. Indeed, degree-eight polynomials in the four free digits evaluate injectively on \(\mathbf F_{11}^{\times}\times\mathbf F_{11}^3\), and multiplication by \(t\) preserves injectivity. The full-module bound is therefore \(496\) points. The quotient has nine generators and gives the sharp bound ten.

### When ambient Newton nodes fail

For a constrained set \(S\), retaining only ambient nodes that lie in \(S\) is universally exact for a polynomial space precisely when their evaluation rows span the evaluation rows on \(S\). Equivalently, every polynomial in that space vanishing on the retained nodes must vanish on \(S\). Affine parametrization can supply a new grid of physical nodes. Intersection with the old grid has no such guarantee.

On the full native fibre above, delete the two fixed coordinates of \(d\). The remaining five coordinates describe the affine hyperplane
\[
d_2=8+3u_0+10u_1+7u_2+u_3.
\]
Of the six ambient degree-one Newton nodes \(0,e_0,\ldots,e_4\), only \((0,1,0,0,0)\) lies on this hyperplane. There \(t=7\), so the constant multiplier \(7\) fits \(F_{29}P=F_{27}\) on the retained node. At \(u=0\), \(t=6\). These two original points give a dual pairing of \(p^9\), and each point by itself admits a fit. This is a nonempty intersection that loses the entire obstruction.


Run `python quotient_dual.py` with Python 3. With `--full`, the replay evaluates the full native fibre, not just the quadratic determination nodes and the section.
