# Native index-1 rank-one lifts through 11^9

**Seven of the 22 specified parents reach $11^9$.** The other 15 first fail there. On $i=9$, original row 30 leaves exactly $w=1$. On $i=4$, original row 29 excludes both discriminant-vertex families, including points where the row-28 carry already vanishes. The regular branches give the remaining six survivors.

Set $p=11$. Counts are per literal mod-$121$ parent.

| $i$ | $w$ | $N_8$ | $N_9$ |
|---:|---|---:|---:|
| 4 | $0,1,3$ | $10p^{18}$ | $2p^{20}$ |
| 4 | $8,10$ | $10p^{18}$ | $p^{20}$ |
| 4 | $9$ | $21p^{18}$ | $3p^{20}$ |
| 4 | $4$ | $21p^{18}$ | 0 |
| 4 | $2,5,6,7$ | $10p^{18}$ | 0 |
| 9 | $1$ | $p^{17}$ | $p^{18}$ |
| 9 | all other $w$ | $p^{17}$ | 0 |

The literal parent map is $X(i,w)=[y+pKA(i,w)]_{p^2}$, where $A(i,w)=(20-i+7w,75-5i+4w,10-i,w,0)$, $y$ is the pinned graph base, and $K$ is the kernel frame with identity on original coordinates $27,\ldots,31$. The calculation certifies level nine for these 22 parents only. [Pinned evaluator, catalog, and helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

### Two exact lift calculations

The 27 original unit rows give a unique graph in five free coordinates. On each fixed $i$-line I used **294 weighted Newton nodes**, with weights $(1,2,2,2,2,2)$ on $(w,h)$ and cutoff eight, to recover the graph residual mod $p^9$. Its remaining rows $14,15,28,29,30,31$ are coefficientwise divisible by $p^3,\ldots,p^8$, respectively. Denote their normalized polynomials by $R_0,\ldots,R_5$.

**$i=9$, simple scalar carry.** The surviving simple sheet has three unit normal directions. After eliminating them, let $g=(g_1,g_2)$ be its free coordinates. The old row-29 function $R_3/p\bmod p$ is $7g_1+\kappa_w$. On its zero line the new tests are
$
 (R_4/p,\ R_5)\equiv(4(w-1),0)\pmod p.
$
This is a coefficient identity in $g_2$, checked at seven degree-six nodes. The leading $R_4$ vanishes on the whole two-dimensional affine sheet, so its ambient gradient annihilates both free directions. Its divided carry therefore survives all free-digit changes after the normal solve. At $w=1$, the unit slope $7$ allows the next row-29 digit to be solved. The three normal coordinates have $p^6$ free top choices in total, and the two free coordinates have $p^{14-2}$ choices after the two row-29 digits, giving $p^{18}$.

**$i=4$, ramified conic.** Use two regular normal directions, two free coordinates $g$, and a singular direction entered at $pz$. After the normal solve the complete test is
$
 U=R_2/p^2\equiv0\pmod{p^2},\qquad
 (T,R_4/p,R_5)\equiv0\pmod p,\qquad T=R_3/p^2.
$
A **120-node** packet at weights $(1,1,3)$ and cutoff ten recovers it. A reusable degree bound comes from $\deg_h(R_j\bmod p^k)\le\lfloor(3+j+k-1)/2\rfloor$. In the triangular normal section, the three correction digits have weighted degrees at most $3,6,9$; substitution in $R_2\bmod p^4$ gives cutoff ten. The packet certifies $R_4/p=R_5=0\bmod p$ throughout this chart.

Here $\bar U=3z^2+\beta(g)z+\alpha(g)$, with $\beta$ affine and discriminant $\Delta(g_1)=5g_1^2+b_wg_1+c_w$. The verifier counts on the conic by taking $Y^2=\Delta(g_1)$ and $z=(Y-\beta(g))/6$, then evaluating the scalar polynomial $T$ on the resulting leading lines. For a conic point $v$, the last condition is
$
 U(v)/p+\nabla\bar U(v)\cdot\eta=0\pmod p .
$
A regular point passing $T=0$ has weight $p^{19}$. A critical point passing both scalar carries would have weight $p^{20}$. Indeed, $g_1,g_2,z$ have lengths $7,7,6$ in base $p$, and the two regular normal rows leave three free top digits in total. Fixing the three leading digits leaves weight $p^{20}$ before imposing the ambient lift equation.

The two vertex lines are:

| $w$ | Leading vertex line | Full $\nabla\bar U$ | $U/p\bmod p$ | $T\bmod p$ |
|---:|---|---|---|---:|
| 4 | $g_1=2,\ z=1+3g_2$ | zero | $1+4g_2$ | 3 |
| 9 | $g_1=3,\ z=10+4g_2$ | zero | $2+7g_2$ | 8 |

Thus even the exceptional $g_2=8$ and $g_2=6$, respectively, where $U/p$ vanishes, have no child. The regular conic point counts passing $T=0$, in $w=0,\ldots,10$ order, are $22,22,0,22,0,0,0,0,11,33,11$.

### Original-coordinate controls

At the **same literal parent $X(4,9)$**, the replay constructs a genuine ninth-layer child on a regular branch and a vertex representative whose sole nonzero original residual mod $11^9$ is $F_{29}=8\cdot11^8$. The original $33\times32$ Jacobian computed by forward differences from its mod-$11^8$ reduction has zero row 29, so the vertex has no child.

| Control | Outcome | SHA-256 of the printed mod-$11^9$ vector |
|---|---|---|
| $X(4,9)$, regular | All original rows zero | `e500a1a771998638588dff1da8740e1fad90954e88f306a6f2685f975e106a59` |
| $X(4,9)$, vertex | Only row 29 fails | `ed9a6cc13c05538f2153efb776ccfdb0c1a5bebba6a2f1be3ec5dbaaebc1e0f2` |
| $X(9,0)$, simple | Only row 30 fails, carry $7$ | `c2ec9f575ce700c4f1f1b8e86f8b4d14682a936aa58f9d6f8d43b59910bc2df5` |
| $X(9,1)$, simple | All original rows zero | `7c448b1cc7b74245da4195eb836d6a1e8c931aa9b7060a65caff1c40a82f6c1d` |


Use `analysis/r11_seventh_native_rankzero` from commit `8efc05583b5128af699a9a5e2e4b63e417edf0ac` as the base directory. Run `PYTHONPATH="$base" python -B rank_one_ninth.py "$base/frozen"`. No conclusion at higher levels is claimed.
