# Close the five remaining level-ten native rank-one parents at level eleven

**All five specified parents first fail at $11^{11}$.** Original row 31 has a nonzero carry on every tenth-layer branch. This includes the rank-one branch of $(4,9)$, where the next divided row-29 carry has slope $1$. I verified that slope and constructed original-coordinate representatives from both ranks for which **row 31 is the sole failing equation** mod $11^{11}$.

Set $p=11$. Counts are per literal mod-$121$ parent.

| $(i,w)$ | Roots mod $p^{10}$ | Roots mod $p^{11}$ | Children satisfying the other 32 rows mod $p^{11}$ |
|---|---:|---:|---:|
| $(4,1)$ | $p^{21}$ | 0 | $p^{21}$ |
| $(4,3)$ | $2p^{21}$ | 0 | $2p^{21}$ |
| $(4,8)$ | $p^{21}$ | 0 | $p^{21}$ |
| $(4,9)$ | $2p^{21}$ | 0 | $2p^{21}$ |
| $(4,10)$ | $p^{21}$ | 0 | $p^{21}$ |

The last column counts children of the full tenth-layer roots when testing all original equations except row 31. The scope is the five literal parents $X(4,w)=[y+pK A(4,w)]_{p^2}$, where $A(i,w)=(20-i+7w,75-5i+4w,10-i,w,0)$, with twist $1$ and gauge $x_2=1$. [Pinned original evaluator, catalog, and helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

### Coefficient and precision contract

The 27-unit-row graph has physical free shifts $p^2h$ within each fixed parent. **252 Newton nodes** recover its residual mod $p^{11}$, since the degree in $h$ is at most five. The six remaining original rows $14,15,28,29,30,31$ have coefficient divisibilities $p^3,\ldots,p^8$. Write $R_0,\ldots,R_5$ for their respective quotients.

Solve the two regular normal directions on the ramified chart $v=(g_1,g_2,z)$, where the singular direction is entered at $pz$. The four remaining tests and their required precisions are
$
 U=R_2/p^2\bmod p^4,\quad
 T=R_3/p^2\bmod p^3,\quad
 A=R_4/p^2\bmod p^2,\quad
 B=R_5/p\bmod p^2.
$
A normal section through $p^6$ supplies all four. The separate row-31 packet needs a section only through $p^3$. With weights $(1,1,3)$ on $v$, its cutoff is nine. Indeed, the first two normal corrections have weighted degrees at most three and six, and the leading gradient of $R_5$ has degree at most three. **94 nodes** certify that $B\equiv0\bmod p$ coefficientwise on the whole chart, and that $B/p\bmod p$ is quadratic. Consequently the ambient gradient of $\bar B$ vanishes, and the eleventh carry $B/p$ is invariant under every $v\mapsto v+p\eta$.

The resulting row-31 values and the separate row-30 compatibility tests are:

| $w$ | Retained leading $g_1$ | Rank of $D(\bar U,\bar T)$ | Projected row-30 carry on the leading line | $B/p\bmod p$ |
|---:|---:|---:|---|---:|
| 1 | 1 | 2 | $8+5g_2$ | 7 |
| 3 | 0 | 2 | $9+6g_2$ | 8 |
| 3 | 7 | 2 | $9+9g_2$ | 7 |
| 8 | 9 | 2 | $7+8g_2$ | 6 |
| 9 | 5 | 2 | $5+2g_2$ | 10 |
| 10 | 4 | 2 | $1+g_2$ | 2 |
| 9 | 2, with $g_2=8,z=7$ | 1 | Adds an independent correction equation | 8 |

For the rank-two lines, if $D\bar A=\lambda D\bar U+\mu D\bar T$, the projected carry is $(A-\lambda U-\mu T)/p\bmod p$. The replay checks its values as a residue function on all eleven leading points of each line, and verifies the row-31 constants as quadratic coefficient identities. Each nonzero slope selects one leading $g_2$. This slope acts on the leading residue; the ambient derivative of the combined lower equation vanishes on the line.

For the rank-one point $v=(2,8,7)$, the old carry $1+4g_2$ has already selected $g_2=8$. The ambient rows are
$
 D\bar U=(3,6,4),\qquad D\bar T=4D\bar U,\qquad D\bar A=(6,0,0).
$
After imposing $U,T,A$ on the first correction, the allowed digits are $\eta=(0,10,0)+\tau(0,3,1)$. The next exact compatibility is
$
 (T-4U)(v+p\eta)/p^2=3+\tau\pmod p.
$
This is a coefficient identity in $\tau$, checked at three nodes using the quadratic Taylor bound. It selects $\tau=8$. Original row 31 still has carry $8$.

For the weight, fix $v$ and an allowed first correction. The free coordinates have digit lengths $9,9,8$, so 20 digits remain. The next $U,T$ correction imposes $d=\operatorname{rank}D(\bar U,\bar T)$ constraints and the final $U$ correction imposes one. The two normal coordinates add three free top digits. The weight is $p^{22-d}$. A successful rank-two leading point has $p$ allowed first corrections, and the successful rank-one point has one. Both contribute $p^{21}$ with row 31 omitted.

### Original-coordinate controls

The replay verifies the previous genuine $X(4,9)$ tenth-layer witness independently in the original evaluator. Its original Jacobian has zero row 31 and carry $8$. It also prints two new complete 32-coordinate representatives over that same parent:

| Branch | Sole nonzero original residual mod $11^{11}$ | SHA-256 |
|---|---|---|
| Rank one | $F_{31}=8\cdot11^{10}$ | `00299cd333ed517575f19972de97101c496a3e00a914ed20e7641a56905cdf78` |
| Rank two | $F_{31}=10\cdot11^{10}$ | `005cbb3ceabd3dbce212ff2b641843a77b449d26e671dede0166b2d7c18ffeb5` |

For both, direct forward differences in the original $33\times32$ system from the mod-$11^{10}$ reduction verify that no eleventh-layer child exists.


Use the pinned evaluator directory from [#377](https://github.com/Samsen879/a303656/pull/377), then run `PYTHONPATH="$base" python -B rank_one_eleventh.py "$base/frozen"`. This closes the specified 110 native rank-one parents reaching level four, not every native stratum or the integer conjecture.

Combined with #370, #373 and #377, the first-failure counts for the pinned 110 parents are 55,22,11,15,2,5 at levels 6,7,8,9,10,11.
