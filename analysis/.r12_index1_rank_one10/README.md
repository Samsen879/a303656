**Five of the seven specified parents reach \(11^{10}\).** The parents \((4,0)\) and \((9,1)\) first fail there. In the exceptional rank-one branch of \((4,9)\), the combined leading equation has zero ambient gradient, and its **divided carry has slope \(4\)** along the leading line. Exactly one point on that line passes the new carry.

Set \(p=11\). These are counts of roots in the original 32 coordinates, per literal mod-\(121\) parent.

| \((i,w)\) | \(N_9\) | \(N_{10}\) |
|---|---:|---:|
| \((4,0)\) | \(2p^{20}\) | 0 |
| \((4,1)\) | \(2p^{20}\) | \(p^{21}\) |
| \((4,3)\) | \(2p^{20}\) | \(2p^{21}\) |
| \((4,8)\) | \(p^{20}\) | \(p^{21}\) |
| \((4,9)\) | \(3p^{20}\) | \(2p^{21}\) |
| \((4,10)\) | \(p^{20}\) | \(p^{21}\) |
| \((9,1)\) | \(p^{18}\) | 0 |

The parent map is \(X(i,w)=[y+pKA(i,w)]_{p^2}\), with \(A=(20-i+7w,75-5i+4w,10-i,w,0)\) and the pinned unit-graph base and kernel frame \(y,K\). The audit ends at level ten for these seven parents. [Pinned original evaluator, catalog, and helpers](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

### Precision, carries, and weights

At each fixed parent the five physical free-coordinate shifts are \(p^2h\). **126 Newton nodes** recover the original unit-graph residual mod \(p^{10}\), because the degree in \(h\) is at most four. Its six rows \(14,15,28,29,30,31\) have coefficient divisibilities \(p^3,\ldots,p^8\); write \(R_0,\ldots,R_5\) for the quotients.

On \(i=4\), solve the two regular normal equations and use the three coordinates \(v=(g_1,g_2,z)\), with the singular direction entered at \(pz\). The tenth conditions on this graph are
\[
 U=R_2/p^2=0\bmod p^3,\qquad
 T=R_3/p^2=0\bmod p^2,\qquad
 A=R_4/p^2=B=R_5/p=0\bmod p.
\]
The lower 120-node coefficient packet recovers \(U\bmod p^2\) and \(\bar T\), and certifies that the preceding normalized \(R_4/p\) and \(R_5\) are coefficientwise zero mod \(p\). Hence \(A,B\bmod p\) depend only on \(v\bmod p\). The higher carries use the exact normal section through \(p^5\), evaluated only on the retained ninth-layer leading conic.

For each retained leading \(v\), set \(J_v=D(\bar U,\bar T)(v)\) and \(c_v=(U(v)/p,T(v)/p)\bmod p\). The first correction must solve \(J_v\eta=-c_v\). Each compatible \(\eta\) leaves one more unit equation for \(U\), because \(D\bar U(v)\ne0\) on all the retained points. Thus, if the two scalar tests pass, the weight is \(p^{22-\operatorname{rank}J_v}\). The three free coordinates have lengths \(8,8,7\); fixing their leading digits leaves \(20\) digits. The two linear steps constrain \(\operatorname{rank}J_v+1\) of those digits, and the two normal coordinates contribute three free top digits.

The exceptional line at \((4,9)\) is \(v=(2,g_2,8+4g_2)\). In the full three-coordinate ambient space on this line,
\[
 D\bar U=(3,6,4),\qquad
 D\bar T=(1,2,5)=4D\bar U,\qquad
 (T-4U)/p=1+4g_2\pmod p.
\]
The first two are coefficient identities on the line. The last is the exact **residue function** on its eleven leading points. The ambient identity makes the divided carry invariant under every shift \(v\mapsto v+p\eta\). Its slope concerns changes of the *leading* \(g_2\). Only \(g_2=8\) passes. The rank-two and rank-one contributions at this parent are \(11p^{20}\) and \(p^{21}\), respectively.

On \((9,1)\), solve the three regular rows and then \(S=R_3/p\) along its unit \(g_1\)-pivot of slope \(7\). Before the \(S\)-solve, the coefficient identities for the two lower scalar tests are \((R_4/p,R_5)\equiv(1+3g_1,0)\bmod p\); the leading \(S\)-root is \(g_1=7\). A change of \(g_2\) by a multiple of \(p\) preserves the solved \(g_1\bmod p^2\), so it preserves the two new scalar residues. On all eleven leading \(g_2\) values the exact result is
\[
 (R_4/p^2,R_5/p)\equiv(9+4g_2,10)\pmod p.
\]
The ambient \(h\)-gradients of \(R_4,R_5\) at the chosen leading representative are \((0,8,4,1,6)\) and \((3,7,6,6,1)\). The residual slope and constant arise after the normal solve. Even at \(g_2=6\), where row 30 passes, original row 31 rules out the lift.

### Original-coordinate controls

The first two representatives share the same literal parent \(X(4,9)\). Both reduce to genuine roots mod \(11^9\). The verifier independently forms the full original \(33\times32\) Jacobian by forward differences at that precision. It finds a child for the live point, and a zero original Jacobian row with nonzero carry for each dead point.

```text
X(4,9), g2=8, genuine mod-11^10 child
(6640667946,7223197553,1,11024031139,12450808174,21386214977,25496145312,
 9149187036,3047631793,4319519571,3170965722,18827781122,11214302305,
 5555532820,17074157705,590900596,12772028595,18818643221,25934340910,
 3542261608,2136379114,25273773198,25873173623,4488099572,21050402564,
 7787146517,6082552951,2106079199,105864748,2357330423,1067,9801)

X(4,9), g2=0, only original row 29 fails, with F29 = 11^9 mod 11^10
(18016638431,3830985664,1,2759409521,25764171611,5343420660,19341631199,
 2535827371,19148382085,19118458088,16315205039,2255733652,1185145310,
 3968663679,17887631388,2651691889,9933305070,20760706289,5444779895,
 13280013698,20791492283,22857222,7358003609,4902087157,11501249544,
 473533474,2736245195,1492305731,111612127,25937275845,99,11132)

X(9,1), g2=6, only original row 31 fails, with F31 = 10·11^9 mod 11^10
(17199553657,3288392140,1,7239200122,16807672697,678675311,25723327905,
 12185262287,15079779371,4201347605,20551524786,17537528301,9600110286,
 17107768328,22084480143,12382251376,6828476211,11921778807,10965160882,
 23652865869,19120232506,17287901755,17931081487,18620691815,6672273392,
 17618828707,21862588728,954220601,71908859,25936403259,737,5457826)
```


Use the pinned evaluator directory from #373, then run `PYTHONPATH="$base" python -B rank_one_tenth.py "$base/frozen"`.
