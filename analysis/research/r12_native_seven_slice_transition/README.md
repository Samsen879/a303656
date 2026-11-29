# Exact seventh-layer transition in 77 native parent balls

**The \(11^6\to11^7\) transition is now decided in all 77 literal mod-\(121\) parents across the seven requested slices.** Original row 29 alone kills every sixth-layer branch in \(q=0,2,6,9\), where \(q=\beta-3\alpha\). Every parent in \(q=4,7,8\) has seventh-layer roots. The \(q=8\) count uses two different weights because its projected rank drops on a line.

All counts below are **per mod-\(121\) parent** and count original coordinates. I used native index 76, twist \(1\), constants \((1740,1722,1688,1362)\), and gauge \(x_0=1\). Row numbers start at zero. [Frozen original evaluator, catalog, and arithmetic helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

| \(q\) | Roots mod \(11^6\) | Roots mod \(11^6\) that lift | Roots mod \(11^7\) |
|---:|---:|---:|---:|
| \(0,2\), each | \(2\cdot11^{23}\) | \(0\) | \(0\) |
| \(4\) | \(11^{24}\) | \(11^{20}\) | \(11^{27}\) |
| \(6,9\), each | \(11^{23}\) | \(0\) | \(0\) |
| \(7\) | \(11^{24}\) | \(11^{21}\) | \(11^{28}\) |
| \(8\) | \(11^{24}\) | \(21\cdot11^{19}\) | \(21\cdot11^{26}\) |

### Complete transition

Put \(p=11\). The unit block consists of columns \(0,\ldots,24\) and rows \(0,\ldots,13,\ 16,\ldots,25,\ 32\). Fixing the seven free coordinates as \(X_{\rm free}+p^2t\) determines the regular coordinates uniquely at each precision. Let \(G(t)\) be the eight remaining original rows on that graph divided by \(p^4\). The replay constructs \(P=G\bmod p^2\) directly from original graph evaluations. The physical factor \(p^2\) on each free displacement gives \(\deg P\le2\) and \(\deg(G\bmod p^3)\le3\).

The first translation quotient finds all roots of \(P\bmod p\). For each representative \(a\) with translation directions \(D\), put \(J=DP(a)\bmod p\) and let \(H\) be a full left kernel of \(J\). The exact sixth-layer gate on \(t\bmod p=a+Dv\) is
\[
H\bigl(P(a+Dv)/p\bigr)=0.
\]
Its translation quotient gives all sixth-layer charts. Each has a polynomial section \(T(y)\) through the first two digits, obtained by solving the regular part of this linear digit equation. When \(J\) has rank zero, one additional second-digit direction is included in \(y\).

In every sixth-layer chart found here, the remaining six second-digit directions \(N\) satisfy \(JN=0\), and the leading quadratic part vanishes on \(N\). Thus for \(t=T(y)+pNu+p^2h\), the exact seventh-layer gate after eliminating \(h\) is
\[
C(y)+M(y)u=0,\qquad
C(y)=H\,G(T(y))/p^2,\qquad
M(y)=H\,DP(T(y))N/p
\quad\text{over }\mathbb F_p.
\]
The degrees are at most four and two, respectively. An integer polynomial lift of the sixth-layer section suffices for this degree argument. Reducing its second digit to the standard representative changes \(t\) by \(p^2h\), whose contribution is killed by \(H\). Consequently the interpolation retains the actual carry. For a compatible \(y\) of projected rank \(\rho=\operatorname{rank}M(y)\), the original-coordinate weight is
\[
p^{6-\rho}\,p^{21-\operatorname{rank}J}.
\]
The first factor counts \(u\), and the second counts \(h\bmod p\) and the two higher free digits.

The replay first projects off the span of **all coefficient columns** of \(M\). This gives the following original-row tests before solving a single pointwise matrix.

- **\(q=0,2,6,9\).** In every sixth-layer chart, the projected row is literally \(F_{29}\), and \(F_{29}/p^6\) is a nonzero constant. This covers 66 charts across 44 parents.
- **\(q=4\).** Original row 15 leaves one affine plane of 121 classes per parent. On it all classes are compatible, with \((\operatorname{rank}J,\rho)=(1,1)\).
- **\(q=7\).** Original row 15 leaves one affine three-dimensional set of 1,331 classes per parent. All are compatible, with \((\operatorname{rank}J,\rho)=(0,2)\).
- **\(q=8\).** Original rows 15 and 27 leave one affine plane per parent. On this plane the matrix \(M\) is affine with a rank-one coefficient map. Its zero set is an affine line of 11 compatible classes. The other 110 are compatible of rank one. With \(\operatorname{rank}J=1\), this yields \(11p^{26}+110p^{25}=21p^{26}\).

### Original-equation controls

The entries are coordinates \(25,\ldots,31\) of the indicated representative. The checker reconstructs the other 25 and evaluates all 33 original rows.

| Parent \((\alpha,\beta)\) | Free coordinates | Result |
|:---:|---|---|
| \((0,6)\) | \((19128,3463,1183,1058,51,11,55)\) | Root mod \(11^6\). Row 29 divided by \(11^6\) is \(4\bmod11\), and the entire chart has no seventh-layer lift. |
| \((0,8)\) | \((44054,4090,281,6580,106,44,1210)\) | Root mod \(11^7\) from projected rank one. |
| \((0,8)\) | \((115686,11592,644,11420,106,1012,1210)\) | Root mod \(11^7\) from projected rank zero. |

### Replay

Save the code as `slice_transition.py`. Set `BASE` to the pinned directory linked above and run `PYTHONPATH="$BASE" python -B slice_transition.py "$BASE/frozen"`. The only project dependencies are the frozen evaluator, the catalog, and the generic `replay.py` and `sixth121.py` helpers. The new script builds its own unit graph and does not load the \(q=1\) closure. The verified ledger digest is `a88063ba9a0050ac9526c77290c1c07b0708f9e2b6993e21b76bf1fcc8528e40`.


The root independent replay matched the full 77-parent deterministic ledger digest; the displayed rank-zero witness uses the representative emitted by that root run. Forty-four balls die at level seven; thirty-three live into the next transition. No result on other mod-121 planes or integer representations.
