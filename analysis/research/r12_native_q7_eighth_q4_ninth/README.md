# Exact native q=7 eighth and q=4 ninth transitions

**All eleven \(q=7\) parents are empty modulo \(11^8\).** Each has \(11^{28}\) roots modulo \(11^7\), and none lift. The optional \(q=4\) calculation also closes the transition: **each of its eleven parents has exactly \(12\cdot11^{32}\) roots modulo \(11^9\)**, coming from \(12\cdot11^{25}\) of its \(11^{30}\) eighth-layer roots.

These are counts in original coordinates for native index 76, with \(q=\beta-3\alpha\), twist \(1\), constants \((1740,1722,1688,1362)\), and gauge \(x_0=1\). Equation and coordinate indices start at zero. [Frozen evaluator, catalog, and arithmetic helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

### \(q=7\) at the eighth layer

Set \(p=11\). Solving the 25 original unit rows gives a graph in the seven free coordinates \(X_{\rm free}+p^2t\). Write \(G(t)\) for the eight remaining original rows on that graph divided by \(p^4\). Modulo \(p^4\), it has degree at most three and its cubic coefficients are divisible by \(p^2\). Thus 120 Newton nodes determine the exact packet. The replay reconstructs the unique rank-zero sixth-layer chart and its three-dimensional seventh-layer coarse family \(t=T(w)\), \(w\in\mathbb F_p^3\).

Write the remaining displacements as \(pLu+p^2eb\), with \(L\) a six-column tangent frame and \(e\) its complement. If \(A=DG(T(w))\) and \(B\) is the homogeneous quadratic part of \(G\), the exact shifted packet is
\[
K_w(u,b)=
\frac{G(T(w))}{p^2}+\frac{AL}{p}u+Ae\,b+B(Lu+peb)
\pmod{p^2}.
\]
The quadratic coefficients of \(K_w\) are divisible by \(p\). Its affine reduction modulo \(p\) has rank two and is consistent in every coarse class. After a rank-two affine section and projection onto the left kernel, the eighth-layer carry is an exact quadratic in five field variables.

**Original row 15 alone excludes every class.** It is one of the actual projected rows, and its normalized carry is \(\nu_\alpha L_0^2+\delta_\alpha\), with \(L_0\) affine. In order \(\alpha=0,\ldots,10\), the pairs are
\[
(9,3),(3,9),(5,3),(3,9),(9,3),(4,1),(5,4),(1,9),(1,9),(5,4),(4,1).
\]
In each pair, \(-\delta_\alpha/\nu_\alpha\) is a nonsquare. The checker verifies the square identity by coefficients in all 14,641 coarse classes. Each coarse class contributes \(p^{25}\) seventh-layer roots. A field root of its eighth-layer gate would also have weight \(p^{25}\), from three top digits in each of the two pivots, four in each of the four remaining \(u\) variables after fixing its field digit, and three in \(b\). There are no such gate roots.

### \(q=4\) at the ninth layer

This calculation starts with the previously verified eighth-layer line of 11 coarse classes per parent. The new packet \(G\bmod p^5\) has degree at most four, with cubic coefficients divisible by \(p^2\) and quartic coefficients by \(p^4\). At each live \(t_0\), its shift by \(pz\), divided by \(p\), is exactly \(g+Az+pB_{t_0}(z)\bmod p^4\). Here the quadratic Hasse part \(B_{t_0}\bmod p^3\) retains the cubic source contribution.

Two successive unit eliminations give a five-variable packet modulo \(p^2\) of degree at most three. In the first elimination the leading quadratic vanishes on the tangent frame, so the first pivot correction is affine modulo \(p\). Expanding through the next two digits gives a cubic reduced packet modulo \(p^3\), with cubic coefficients divisible by \(p^2\). In the second elimination, the only new nonlinear feedback after division is the derivative of a quadratic times a quadratic correction, so the carry still has degree at most three.

On the eighth-layer hyperplane, let \(w\in\mathbb F_p^4\) denote the four old free digits and \(\eta\) the next normal digit. The ninth-layer gate in the original rows reduces exactly to
\[
C_{15}(w)=0,\qquad C_{14}(w)+M_{14}(w)\eta=0.
\]
The quadratic \(C_{15}\) and the affine slope \(M_{14}\) share a two-coordinate quotient. In all 121 coarse classes, \(C_{15}\) has exactly 12 zeros in that quotient, and \(M_{14}\) is nonzero at all 12. Thus row 15 excludes every class off its zero set, and row 14 fixes a unique normal digit on the zero set. Each accepted \((w,\eta)\) has weight \(p^{29}\), giving \(11\cdot12p^2\cdot p^{29}=12p^{32}\). The original Jacobian has rank 25, so each actual eighth-layer root has either zero or \(p^7\) children.

### Original-coordinate controls

The listed values are coordinates \(25,\ldots,31\), with the other 25 recovered by the original unit equations.

| \((q,\alpha)\) | Free coordinates | Result |
|---|---|---|
| \((7,0)\) | \((214302747,214291086,3636,79565,744,88,88)\) | Root mod \(11^7\). Row 15 divided by \(11^7\) is \(4\bmod11\), and its coarse class has no eighth-layer lift. |
| \((4,0)\) | \((18154487,327116,1722,34498,1206,99,231)\) | Root mod \(11^9\). |
| \((4,0)\) | \((15421944,1574263,1722,26512,1206,99,1562)\) | Root mod \(11^8\). Row 15 divided by \(11^8\) is \(10\bmod11\) for every normal correction, so it cannot lift. |

### Replay

Save as `native_transition.py`. With `BASE` set to the pinned directory above, run `PYTHONPATH="$BASE" python -B native_transition.py "$BASE/frozen"`. The verified ledger digest is `d18ed3dc25793b46f3e58b6a76d2cb95a15cad061190cfe2d53ba7fadf13f0dc`.


The independent all-22 replay matches the stated digest and all original-coordinate witnesses. There are no eighth roots in q=7; q=4 has exact ninth-layer counts, not a tenth-layer result.
