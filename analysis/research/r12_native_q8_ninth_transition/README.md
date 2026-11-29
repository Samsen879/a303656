# Exact native q=8 ninth-layer transition

**The \(q=8\) ninth-layer transition is complete in all eleven mod-\(121\) parents.** The regular stratum has no lift modulo \(11^9\). The rank-zero stratum contributes exactly \(2\cdot11^{32}\) ninth-layer roots per parent.

| Eighth-layer stratum, per parent | Roots mod \(11^8\) | Those that lift | Roots mod \(11^9\) |
|---|---:|---:|---:|
| Regular | \(12\cdot11^{29}\) | \(0\) | \(0\) |
| Rank zero | \(10\cdot11^{29}\) | \(2\cdot11^{25}\) | \(2\cdot11^{32}\) |

The scope is native index 76, \(\beta=8+3\alpha\bmod11\), twist \(1\), constants \((1740,1722,1688,1362)\), and gauge \(x_0=1\). Row and coordinate indices start at zero. [Frozen original evaluator, catalog, and arithmetic helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

### Coefficient transport and exact counts

Put \(p=11\). On the graph of the 25 original unit rows, write the free coordinates as \(X_{\rm free}+p^2t\). The remaining original rows divided by \(p^4\) give \(G(t)\bmod p^5\). Its degree is at most four, with cubic coefficients divisible by \(p^2\) and quartic coefficients by \(p^4\). The checker recovers this packet from 330 Newton nodes of the original evaluator.

For a fixed coarse class \(t_0\), the shifted packet \(G(t_0+pz)/p\bmod p^4\) is \(g+Az+pB_{t_0}(z)\). The quadratic Hasse part retains the cubic source contribution. The first unit pivot gives a six-variable packet \(f\bmod p^3\) of degree at most three. Its reduction modulo \(p\) is affine. Indeed, the leading quadratic vanishes on the pivot tangent frame, so the first pivot correction is affine modulo \(p\). Expanding through the next digit gives cubic coefficients in \(f\) divisible by \(p^2\).

Write \(\rho=\operatorname{rank}(f\bmod p)\). For \(\rho=1\), a second unit pivot gives \(H\bmod p^2\) in five variables. For \(\rho=0\), coefficientwise division \(H=f/p\) gives a packet in six variables. In either case \(H\) consists of original residual rows divided by \(p^7\), has degree at most three, and has quadratic reduction modulo \(p\).

The checker reconstructs the eighth-layer roots as disjoint affine planes. Per parent, the regular stratum has 132 three-dimensional planes. The rank-zero stratum has 110 two-dimensional planes from the successive original row-15 and row-27 quadratic reductions. On each plane \(Y(w)=b+Dw\), the exact ninth-layer equation for the next digit \(v\) is
\[
\underbrace{H(Y(w))/p}_{C(w)}
+\underbrace{D\bar H(Y(w))}_{M(w)}v=0\pmod p.
\]
The carry \(C\) has degree at most three and the slope \(M\) is affine. The replay checks the following by coefficients.

- **All 132 regular planes are excluded.** Original row 29 has zero slope and a nonzero constant carry throughout each plane.
- **In the rank-zero stratum, 88 planes are excluded by the same row-29 test.** On the other 22, both the carry and the slope are supported on original rows 15, 26, and 27. Only row 26 of the slope varies. The \(3\times3\) minors are therefore affine, and every one of the 22 planes has a fixed nonzero minor. The correction has rank three everywhere, with every right-hand side compatible.

Each accepted \((w,v)\) has original-coordinate weight \(p^{26-\rho}\). The first pivot has two free top digits, the second has three when present, and each of the \(6-\rho\) free coordinates has four digits above the two now fixed. Each surviving rank-zero plane therefore contributes \(p^2p^3p^{26}=p^{31}\), giving \(22p^{31}=2p^{32}\). The original Jacobian has rank 25, so each liftable eighth-layer root has \(p^7\) children.

### Original-coordinate controls

All controls are in \((\alpha,\beta)=(0,8)\). The listed values are coordinates \(25,\ldots,31\).

| Stratum | Free coordinates | Original-equation result |
|---|---|---|
| Regular | \((1731399,718111,1491,12509,106,165,13189)\) | Root mod \(11^8\), with no lift. Row 29 divided by \(11^8\) is \(10\bmod11\). |
| Rank zero, excluded plane | \((4727601,86128,17947,15413,106,1012,1210)\) | Root mod \(11^8\), with no lift. Row 29 divided by \(11^8\) is \(6\bmod11\). |
| Rank zero, surviving plane | \((17948424,204587,47229,18075,106,1012,132979)\) | All 33 rows vanish mod \(11^9\). |
| Same surviving plane and same low digits | \((17582399,219228,47229,18075,106,1012,132979)\) | Root mod \(11^8\), with no lift. Changing one correction digit gives carries \(3,9,6\) in rows 15, 26, 27. |

The checker independently solves the original Jacobian lift equation for each negative control and verifies inconsistency.

### Replay

Save as `q8_ninth.py`. Set `BASE` to the pinned directory linked above and run `PYTHONPATH="$BASE" python -B q8_ninth.py "$BASE/frozen"`. The verified ledger digest is `575411b5a7a340ffcd7b87e1d1554c3a2a4e0d8c9211a82c6ae4716ff80ad807`.


The independent root replay matched the full ledger digest and verifies original positive/negative controls. This is the q=8 ninth transition only.
