# One uniform closure certificate for all eleven designated native graph charts

**All seven remaining designated charts \(\alpha=0,5,6,7,8,9,10\) have zero roots modulo \(11^{10}\).** One generator verifies the same pair of original-row formulas on all seven linear heads. I also ran it on all eleven labels as a regression against the earlier \(\alpha=1,2,3,4\) closures. Each newly checked chart has a selected native fibre with exactly \(11^{31}\) original ninth-layer roots and zero tenth lifts. [Pinned chart index](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template) · [Earlier \(\alpha=4\) closure](https://github.com/Samsen879/a303656/pull/298)

### Uniform source-row certificate

Set \(p=11\), and use zero-based original row numbers. The generator uses the pinned index‑76 evaluator at twist \(1\) and gauge \(x_0=1\). It retains the pinned raw head-coordinate swap at \(\alpha=7\).

Write the pinned raw head as \(h_0+U h_U+V h_V+A h_A\). The original eighth-layer row 27 is
\[
F_{27}\equiv p^7\kappa_\alpha
 \det(h_A,\eta_{0:2}-h_0-Uh_U-Vh_V)^2\pmod{p^8}.
\]
Each \(\kappa_\alpha\) is a unit. Thus every eighth-layer root lies on the linear head. The checker parametrizes it by adding \(pz\) in a coordinate complementary to \(h_A\).

Use the pinned \(A\) coordinate for row 15, and set \(a=A\) when \(\varepsilon=0\), \(a=U-A\) when \(\varepsilon=1\). On the **entire linear head**, the original normalized rows satisfy
\[
\begin{aligned}
F_{15}/p^7 &= A(A-U),\\
F_{27}/p^8 &= 7+7U^3+2U^2a+6\ell_\alpha^2,\\
F_{29}/p^9 &= 2+4U^3+9U^2a+8\ell_\alpha^2
\end{aligned}
\qquad\bmod p.
\]
Consequently,
\[
\boxed{F_{29}-55F_{27}\equiv p^9U^2(2U-a)\pmod{p^{10}}.}
\]
Row 15 forces \(a=0\) or \(U\). For \(U\ne0\), the boxed carry is nonzero in both cases. For \(U=0\), row 15 forces \(A=0\bmod p\), and row 27 at layer nine would require \(\ell_\alpha^2=8\), a nonsquare in \(\mathbf F_{11}\). Thus the collapsed head already fails at layer nine.

In the table, the tuple gives the coefficients of \(1,U,V,A,\binom U2,t_2,t_3,t_4,t_5\) in \(\ell_\alpha\). Every row also contains \(4UV+t_6\). The coefficient of the complementary high head digit \(z\) is zero.

| \(\alpha\) | \(\varepsilon\) | \(\kappa_\alpha\) | Coefficients of \(\ell_\alpha\) | Witness \(Z_4\) |
|---:|---:|---:|---|---:|
| 0 | 0 | 10 | `(0,4,0,7,3,6,1,1,9)` | 9 |
| 5 | 0 | 8 | `(4,4,2,5,4,1,10,6,0)` | 5 |
| 6 | 1 | 10 | `(9,9,4,10,2,0,3,7,7)` | 3 |
| 7 | 0 | 6 | `(3,9,2,6,0,10,7,8,3)` | 5 |
| 8 | 0 | 7 | `(10,10,2,9,9,9,0,9,10)` | 1 |
| 9 | 0 | 6 | `(1,4,3,10,7,8,4,10,6)` | 1 |
| 10 | 1 | 8 | `(4,6,8,10,5,7,8,0,2)` | 8 |

The witness fibres use \(U=3,V=0,A=3\varepsilon\), and \(Z=(0,0,0,0,Z_4)\) in the pinned normalization. The generator chooses \(Z_4\) by solving the scalar equation \(\ell_\alpha=2\), then checks a rank-three ninth-digit lift against all 33 original equations. Four free digits of weight \(11^{27}\) give \(11^{31}\) roots for each selected fibre. Each reconstructed root has original coordinate \(x_0=1\) and row-29 carry \(10\) at the next layer.

### Inline proof generator

Put the scripts from [#217](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero), [#219](https://github.com/Samsen879/a303656/tree/1e540aa0d8d5b344e9da94a7fadb301ee5cb3005/analysis/r11_eighth_one_parent), and the linked #223 directory on `PYTHONPATH`. Run `python -B close_remaining.py /path/to/frozen`. Add `--all` to include the four previously closed labels. The pinned setup checks the frozen original evaluator and catalogue hashes.

Each label uses 76 weighted nodes for the full-graph equation and 190 for all three linear-head identities. The weights are the valuations of the original free-coordinate increments. The regular implicit graph has integral Taylor coefficients, so monomials above the working weight vanish. The node sets are downward closed with unit interpolation factorials. In particular, the proposed square form is checked coefficientwise across the head.


The root replay in `replay_log.txt` rederived all eleven charts and used 3,324 exact graph evaluations. The original-coordinate witness bundle SHA-256 matches the all-eleven run. The complement in the full literal mod-121 balls is not certified by this result; nor does it imply integer nonexistence beyond the chart scope.
