# Complete native q=4 tenth-layer transition

**The tenth-layer transition is complete in all eleven \(q=4\) mod-\(121\) parents.** Each has exactly \(12\cdot11^{35}\) original-coordinate roots modulo \(11^{10}\). Every admissible ninth-layer coarse class has tenth-layer descendants, and exactly \(11^{-4}\) of the actual ninth-layer roots lift.

| Count per parent | Exact value |
|---|---:|
| Roots mod \(11^9\) | \(12\cdot11^{32}\) |
| Roots mod \(11^9\) that lift | \(12\cdot11^{28}\) |
| Roots mod \(11^{10}\) | \(12\cdot11^{35}\) |

The scope is native index 76, \(\beta=4+3\alpha\bmod11\), twist \(1\), constants \((1740,1722,1688,1362)\), and gauge \(x_0=1\). Row and coordinate indices start at zero. [Frozen original evaluator, catalog, and arithmetic helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

### Exact carry and rank

Put \(p=11\). Solving the 25 original unit rows gives a graph with free coordinates \(X_{\rm free}+p^2t\). The remaining eight rows divided by \(p^4\) give \(G(t)\bmod p^6\). Its degree is at most four. Its cubic and quartic coefficients are divisible by \(p^2\) and \(p^4\), respectively, from the \(p^2\) on every physical displacement. The replay recovers this packet from 330 Newton nodes of the original evaluator.

Fix one of the eleven previously certified eighth-layer coarse classes \(t_0\) in a parent. Expanding \(G(t_0+pz)/p\bmod p^5\) requires its constant, linear, quadratic, and cubic Hasse parts. The two successive unit pivots give a five-variable packet \(H\bmod p^3\), equal to the six remaining original rows divided by \(p^7\). The first pivot correction is affine modulo \(p\) because the leading quadratic vanishes on its tangent frame. Expanding that correction through the required digits gives a quartic first reduced packet with degree-\(d\) coefficients divisible by \(p^{d-1}\) for \(d=2,3,4\). The second unit elimination preserves degree at most four, with cubic coefficients divisible by \(p\) and quartic coefficients by \(p^2\). These bounds justify the coefficient interpolation at both pivots.

Write the eighth-layer hyperplane as \(Y(w)=y_*+Dw\), with \(w\in\mathbb F_p^4\), and let \(e\) be the chosen normal. The ninth-layer packet gives the old condition \(C_{15}(w)=0\) and the unique normal digit \(\eta=-C_{14}(w)/M_{14}(w)\). At \(y_0=Y(w)+pe\eta\), all tenth-layer corrections can be written as \(y_0+pD\tau+p^2e\delta\), up to higher free digits. Their exact affine gate is
\[
\frac{H(y_0)}{p^2}
   +D_w\!\left(C(w)+\eta M(w)\right)\tau
   +M(w)\delta=0\pmod p.
\]
The quadratic term in \(D\tau\) vanishes because \(H\bmod p\) vanishes identically on the eighth-layer hyperplane.

Two checks settle the transition in all 121 live coarse classes.

- **The four residual rows apart from 14 and 15 vanish coefficientwise through the tenth layer on the whole transported hyperplane.** For each such row, the replay checks the three coefficients of \(p^{-2}H(Y(w)+pe v)\bmod p\) as a quadratic in \(v\). They are \(H(Y(w))/p^2\), \(\partial_eH(Y(w))/p\), and the leading normal-square coefficient. All are zero, even before substituting the unique ninth-layer digit.
- **The correction has rank two at every old root.** The pair \((C_{15},M_{14})\) depends on two coordinates. In their joint quotient, \(C_{15}\) has 12 roots, and each has nonzero gradient and nonzero \(M_{14}\). The normal correction supplies row 14, and a tangent correction supplies row 15.

Thus each accepted \(w\) has \(p^3\) choices of the five correction digits \((\tau,\delta)\). Each choice has weight \(p^{29}\): two top digits in the first pivot, three in the second, five in each of the four tangent coordinates, and four in the normal coordinate. The count is
\[
11\cdot 12p^2\cdot p^3\cdot p^{29}=12p^{35}.
\]
The original Jacobian has rank 25, so a liftable ninth-layer root has \(p^7\) children. Dividing by \(p^7\) gives the number of actual ninth-layer roots that lift.

### Matched original-coordinate controls

Both controls are in \((\alpha,\beta)=(0,4)\) and use the same accepted ninth-layer coarse data and old normal digit. The listed entries are coordinates \(25,\ldots,31\).

| Free coordinates | Result |
|---|---|
| \((163817796,4089853,16363,1498598,147616,99,231)\) | All 33 original rows vanish mod \(11^{10}\). |
| \((202631087,2157241,16363,1659649,147616,99,231)\) | All rows vanish mod \(11^9\). Changing the next normal digit leaves only row 14 nonzero mod \(11^{10}\), with value \(5\cdot11^9\). The original Jacobian lift equation is inconsistent. |

### Replay

Save as `q4_tenth.py`. Set `BASE` to the pinned directory linked above and run `PYTHONPATH="$BASE" python -B q4_tenth.py "$BASE/frozen"`. The verified ledger digest is `8e775126d730373c64292c8b2ab1b802461c69ba5fa270998fac9daba493ba64`.


The root independently matched the full ledger digest and both original-coordinate controls. This is the exact tenth-layer count for q=4 only, not an eleventh-layer or integer conclusion.
