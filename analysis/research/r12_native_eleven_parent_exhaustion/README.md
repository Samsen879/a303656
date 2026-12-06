# Exact seventh-layer coverage of eleven full native parent balls

**The eleven designated graphs exhaust the roots modulo \(11^7\) in their eleven literal mod-\(121\) parents.** In each parent, exactly \(11^{22}\) of the \(11^{25}\) original-coordinate roots modulo \(11^6\) can lift. The other \(11^{25}-11^{22}\) die at the seventh layer. Combined with the existing tenth-layer graph closures, this gives **zero roots modulo \(11^{10}\) in each of the eleven full parent balls**.

I checked native index 76 with constants \((1740,1722,1688,1362)\), twist \(1\), and the original gauge \(x_0=1\). The parent labels are exactly the pinned \((\alpha,\beta)\) with \(\beta=1+3\alpha\) over \(\mathbb F_{11}\). The new calculation uses original rows **15, 27, and 26**, numbered from zero. [Frozen seventh-layer evaluator and parent frame](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) · [Pinned parent indexing](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template)

### Coverage proof

Put \(p=11\). The 25 unit rows determine the 25 regular coordinates uniquely at each precision once the seven free coordinates are given. Write the free coordinates as \(X_{\rm free}+p^2t\), and let \(G(t)\) be the eight remaining original rows on that graph, divided by \(p^4\). The checker independently reconstructs the unit graph by digit-wise lifting and checks its old quadratic packet \(P=G\bmod p^2\).

In each of the eleven parents, the old count is \(p^{25}\). The checker verifies that \(P(c+Dv)=0\bmod p^2\) identically for the four-dimensional rank-zero class \(c+\operatorname{span}D\). Those four first digits and the three unrestricted higher digits in each free coordinate already contribute \(p^4p^{21}=p^{25}\). Thus **every** sixth-layer root has this first digit.

Use the pinned six-dimensional plane with basis \(L\), and complete it by \(e\). Every candidate for the seventh layer then has a unique two-digit description
\[
t\equiv c+Dv+p(ej+Lu)\pmod{p^2},
\qquad
v\in\mathbb F_p^4,\quad j\in\mathbb F_p,\quad u\in\mathbb F_p^6.
\]
Write \(a=(v,j)\). The checker verifies \(DP=0\bmod p\) on \(c+\operatorname{span}D\), so changing higher digits of \(t\) cannot change \(G\bmod p^3\). The quadratic part of \(P\) vanishes on \(L\), so the seventh-layer gate is affine in \(u\),
\[
C(a)+M(a)u=0,\qquad M(a)=DP(c+Dv+pej)L/p\bmod p.
\]
The affine map \(a\mapsto M(a)\) has rank three. Express \(a=a_0+\sum_{i=1}^{3}z_i e_i+Ww\), where the two columns of \(W\) span its kernel. The checker compares \(z=0\) with the pinned graph representatives and verifies the entire gate vanishes there.

For \(z\ne0\), original rows 15 and 27, each divided by \(p^6\), are homogeneous quadratics in \(z\) alone. Their common projective zeros are exactly two directions in each parent. One is always \((1,6,10)\). On either direction \(d\), writing \(z=\lambda d\), original row 26 divided by \(p^6\) is exactly \(\kappa_d\lambda^3\), independently of \(w,u\), and every higher digit. The common direction has \(\kappa_d=1\) in all eleven parents. The other direction gives the following coefficients.

| \(\alpha\) | Other direction \(d\) | \(\kappa_d\) |
|---:|:---:|---:|
| 0 | \((1,0,5)\) | 8 |
| 1 | \((1,10,0)\) | 5 |
| 2 | \((1,7,7)\) | 7 |
| 3 | \((0,1,5)\) | 10 |
| 4 | \((1,8,1)\) | 4 |
| 5 | \((1,5,8)\) | 6 |
| 6 | \((1,4,3)\) | 3 |
| 7 | \((1,9,6)\) | 9 |
| 8 | \((1,1,10)\) | 1 |
| 9 | \((1,3,9)\) | 10 |
| 10 | \((1,6,2)\) | 2 |

These are coefficient checks. In the original free coordinates, the four \(v\) directions carry \(p^2\) and the seven \((j,u)\) directions carry \(p^3\). The integral implicit graph for the unit rows inherits those weights. Modulo \(p^7\), only monomials of weighted degree at most six remain. The 98 downward-closed Newton nodes determine those coefficients, since all required factorials are units. After restriction to a projective direction, the carry has ordinary degree at most three and takes 20 nodes to verify. The only exhaustive field test is over the 133 points of \(\mathbb P^2(\mathbb F_{11})\).

Hence \(z=0\) is the exact lift criterion. Each of its \(p^2\) coarse classes allows \(p^6\) choices of \(u\) and \(p^{21}\) higher free digits modulo \(p^7\), giving \(p^{29}\) roots in each parent. At level six the corresponding weight is \(p^2p^6p^{14}=p^{22}\). The prior tenth-layer graph vetoes therefore apply to every possible tenth-layer descendant in these balls.

### Exact controls and replay

In the \(\alpha=0\) parent, the unit graph applied to the following **original coordinates 25–31** gives these controls at precision \(11^7\).

| Free coordinates | Original-equation result |
|---|---|
| \((11384,6554,1260,3346,216,473,11)\) | All 33 rows vanish modulo \(11^7\). |
| \((18523,21800,1381,16656,942,1683,11)\) | All 33 rows vanish modulo \(11^6\). Only row 26 is nonzero modulo \(11^7\), with value \(11^6\). This is the common projective direction, so its entire coarse class fails. |

Use the Python modules in the three pinned directories on `PYTHONPATH`. Run `python -B bridge.py "$SEVENTH/frozen"` with `SEVENTH` set to the first directory. The replay uses the original evaluator and checks its input hashes. Its final record digest is `7b13d3cb3a0270cb253772af5bcc1cf755d360a2b6d73a13623dac2d4be99b01`. [Seventh-layer modules and frozen inputs](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero) · [Original-evaluator adapter](https://github.com/Samsen879/a303656/tree/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent) · [Parent labels](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template)


The p^29 count is at level seven in each literal parent. The p^22 count is of level-six roots having at least one seventh-layer lift. Combined with #303 this excludes every tenth descendant of these eleven parent balls, not the other native mod-121 parents.
