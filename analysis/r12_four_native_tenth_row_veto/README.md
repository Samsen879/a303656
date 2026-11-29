# Original-row identity vetoes the tenth level on all four live native fibres

The two remaining live fibres \((\alpha,z)=(0,9),(1,7)\) each have **\(11^{31}\) original roots modulo \(11^9\) and zero modulo \(11^{10}\)**. All four live fibres on the two #253 lines now have the same exact count. The obstruction is an identity between two original equations that holds on a larger region of each of the two verified charts. [#253 matched lines](https://github.com/Samsen879/a303656/pull/253)

### Why original row 29 is constant

Set \(p=11\) and use zero-based original equation indices. In the regular graph, write the free parameter as \(t=\operatorname{plane}(w)+H\eta\). I verified the following on the **entire indicated congruence region** in each chart, with the remaining coordinates of \(\eta\) arbitrary.

| Chart | \(w\) | \((\eta_0,\eta_1)\bmod p\) | Affine form \(\ell\) |
|---|---|---|---|
| \(\alpha=0\) | \((1,2)\) | \((7,7)\) | \(1+6\eta_2+\eta_3+\eta_4+9\eta_5+\eta_6\) |
| \(\alpha=1\) | \((2,2)\) | \((9,6)\) | \(5+5\eta_2+5\eta_3+2\eta_4+5\eta_5+\eta_6\) |

The original equations satisfy
\[
F_{27}\equiv p^8(3+6\ell^2)\pmod{p^9},
\qquad
F_{29}\equiv p^9(6+8\ell^2)\pmod{p^{10}}.
\]
Consequently,
\[
\boxed{F_{29}-55F_{27}\equiv 2\cdot11^9\pmod{11^{10}}.}
\]
Every ninth-layer root has \(F_{27}\equiv0\pmod{11^9}\), so row 29 has the forced nonzero carry \(2\). The boxed identity uses the original equations on a specified graph region and survives any affine reparametrization of that region. Row 29 itself varies away from the ninth-layer roots. On the \(\alpha=0,z=0\) control, the two normalized carries are \(F_{27}/p^8\equiv10\) and \(F_{29}/p^9\equiv8\pmod p\). [Frozen native evaluator](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

### Exact equations and counts for the new pair

The ninth-digit matrices both have rank three, with image supported on original rows \(14,15,26\). Keeping the last four ninth-digit coordinates \(u=(u_0,u_1,u_2,u_3)\) free, the tenth-digit equations projected to original rows \(27,28,29,30,31\) have these exact right-hand obstructions:

| \((\alpha,z)\) | Ninth-digit origin | Projected tenth-layer carry |
|---|---|---|
| \((0,9)\) | \((6,3,0,0,0,0,0)\) | \((10+7u_0+9u_1+7u_2+6u_3,\ 8,\ 2,\ 0,\ 0)\) |
| \((1,7)\) | \((0,0,5,0,0,0,0)\) | \((1+9u_0+10u_1+3u_3,\ 2,\ 2,\ 0,\ 0)\) |

There are \(p^4\) ninth-digit choices in each fibre. The graph directions \(H\) have invariant factors \(p\) six times and \(p^2\) once. Thus each fixed ninth digit has \(p^{27}\) original representatives at layer nine. At layer ten, a compatible \(u\) would contribute another \(p^4\) next-digit choices of weight \(p^{27}\) apiece. Row 29 excludes every \(u\).

The reconstructed ninth-layer origins pass all 33 original equations. Their SHA256 values are `6ab55051cc00ac312e8fc68f80689c0c01684164944ee0ceb3c3fdb843b8d45a` and `59c272f4de89255e4ff1f71f5f2d58837ff18cdfd62526111931609040e5b68f`.

### Reproduction

The row identities are coefficient certificates. In the seven variables
\[
\eta=(a+p y_0,b+p y_1,y_2,\ldots,y_6),
\]
the original free-coordinate increments have valuations at least \(4,4,3,3,3,3,4\). The regular graph has integral Taylor coefficients because its pivot is a unit. Modulo \(p^{10}\) this leaves 56 possible monomials, with cubic terms confined to \(y_2,\ldots,y_5\). The corresponding 56 Newton nodes determine all coefficients since their factorials are units. For each individual fibre \(\eta=e+pd\), all increments have valuation at least four, so 36 nodes determine the quadratic polynomial \(D(d)=F_{\rm out}/p^8\bmod p^2\). Its reduction is affine. For a ninth-digit solution \(d\), the next equation is exactly \(D(d)/p+M v=0\bmod p\).

Put the frozen evaluator directory and the two linked chart directories on `PYTHONPATH`. Save the script as `check_row29.py` and run `python -B check_row29.py /path/to/r11_seventh_native_rankzero/frozen`. [Eighth-layer graph](https://github.com/Samsen879/a303656/tree/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent) · [#223 chart](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template)


Both selected lines together have exactly four distinct ninth-level fibres with 11^31 original roots each, and none has a tenth-level lift. The first two are rechecked by the same row identity. This does not restrict other parts of either parent class. Rows and residue precisions refer to the frozen original formulation rather than only the local reduced equations.
