# Exact eighth-layer transition for native q=4 and q=8

**The eighth-layer transition is complete in all eleven \(q=4\) parents and all eleven \(q=8\) parents**, where \(q=\beta-3\alpha\). Every \(q=4\) parent has exactly \(11^{30}\) roots modulo \(11^8\). Every \(q=8\) parent has exactly \(2\cdot11^{30}\), with contributions from both the regular and singular strata.

The counts are per literal mod-\(121\) parent of native index 76, with twist \(1\), constants \((1740,1722,1688,1362)\), and gauge \(x_0=1\).

| Slice and seventh-layer stratum | Roots mod \(11^7\) | Those that lift | Roots mod \(11^8\) |
|---|---:|---:|---:|
| \(q=4\), rank one | \(11^{27}\) | \(11^{23}\) | \(11^{30}\) |
| \(q=8\), rank one | \(10\cdot11^{26}\) | \(12\cdot11^{22}\) | \(12\cdot11^{29}\) |
| \(q=8\), rank zero | \(11^{27}\) | \(10\cdot11^{22}\) | \(10\cdot11^{29}\) |

### Coefficient contract and counts

Set \(p=11\). After solving the 25 original unit rows, write the free coordinates as \(X_{\rm free}+p^2t\). Let \(G(t)\) be the eight remaining original rows on this graph divided by \(p^4\). The exact packet \(G\bmod p^4\) has degree at most three, with cubic coefficients divisible by \(p^2\). The checker recovers it from 120 Newton nodes using the original evaluator. It then reconstructs the 121 compatible seventh-layer coarse classes per parent and reproduces the established seventh-layer weights.

At a fixed admissible first digit \(t_0\), write \(t=t_0+pz\). The exact shifted equation is
\[
G(t_0+pz)/p=g+Az+pB(z)\pmod{p^3}.
\]
Here \(g=G(t_0)/p\), \(A=DG(t_0)\), and \(B\) is the homogeneous quadratic part of \(G\). The cubic term contributes to \(g\) and \(A\) at their required precisions. Its contributions to the shifted quadratic and cubic terms vanish at this precision.

The rank-one block of \(A\bmod p\) gives an affine section \(z_0(u)\). Let \(\Pi\) be the corresponding exact linear Schur projection and let \(i,j\) be its pivot row and column. The first correction to the pivot coordinate is \(p b\), where \(b=-B_i(z_0)/A_{ij}\bmod p\). The six-variable reduced equation modulo \(p^2\) is
\[
f(u)=\Pi(g+Az_0)/p+\Pi B(z_0)+p\,\Pi\bigl(\partial_j B(z_0)b\bigr).
\]
The leading quadratic part vanishes on the six tangent directions, so \(b\) is affine and \(f\) has degree at most two. Its reduction modulo \(p\) is affine of rank \(\rho\). Substituting its affine root section, dividing by \(p\), and projecting off that rank-\(\rho\) image gives the exact eighth-layer quadratic gate. **Each gate root has weight \(p^{26-\rho}\)** in original coordinates. The first pivot has two unrestricted top digits, the \(\rho\) second pivots have three each, and the \(6-\rho\) free variables have four each after their gate digits are fixed.

- **\(q=4\).** In coarse coordinates \((i,j)\), original row 15 divided by \(11^7\) is \(5L^2+(j-j_\alpha)^2\), with \(L\) an affine form in the five gate variables. The values of \(j_\alpha\), in order, are \(1,0,6,8,6,0,1,9,2,2,9\). Since \(-1/5=2\) is a nonsquare modulo 11, precisely the 11 coarse classes on \(j=j_\alpha\) survive. On each, \(L=0\) makes the entire gate vanish and gives \(11^4\) field roots.
- **\(q=8\), rank one.** The exact gate reduces to two active field coordinates. Of the 110 coarse classes, 44 have no roots and 66 have two roots in that quotient, each with three free field coordinates.
- **\(q=8\), rank zero.** Original rows 15 and 27 give successive rank-one quadratic reductions. In each of the 11 singular coarse classes they leave ten three-variable fibres. Each remaining gate reduces to one active coordinate with one root, giving \(10\cdot11^2\) field roots per class.

The original Jacobian has rank 25 throughout these balls. Each actual seventh-layer root therefore has either zero or \(11^7\) children, which gives the middle column of the table.

### Original-coordinate controls

These are coordinates \(25,\ldots,31\). The replay reconstructs the other 25 and checks all 33 original equations.

| Parent \((q,\alpha)\) | Free coordinates | Result |
|---|---|---|
| \((4,0)\) | \((634776,10580,1117,2796,359,99,110)\) | Root mod \(11^7\). Its coarse class fails the completed-square test and has no eighth-layer lift. |
| \((4,0)\) | \((795585,104839,391,19857,1206,99,231)\) | Root mod \(11^8\). |
| \((8,0)\) | \((1590313,203014,160,12509,106,165,13189)\) | Rank-one root mod \(11^8\). |
| \((8,0)\) | \((437788,56846,3306,15413,106,1012,1210)\) | Rank-zero root mod \(11^8\). |

### Replay

Save as `eighth_transition.py`. Set `BASE` to the pinned directory and run `PYTHONPATH="$BASE" python -B eighth_transition.py "$BASE/frozen"`. The verified ledger digest is `2940de3fb9a1c21bf9251a90f21ab0de0894e7bd25900b99bdd4ca171c3042de`. [Frozen evaluator, catalog, and arithmetic helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)


The all-22 root replay matches the deterministic ledger digest in `replay_log.txt`. The coefficient contract and multiplicities apply to these two native slices; q=7 eighth transition and higher lifts remain separate.
