# Exhaust the lifted 5301533 component lock using shuffled phase cosets

**The \(5301533\) five-row witness survives, and two enlarged exact families give zero sixth-row repairs.** The stronger obstruction covers the full 29-block plus catalog paired with a 49-factor minus cut under one lifted component lock. A separate unlocked exchange search found actual targets retaining \(5301533\) and either proposed sixth row, with both norms and all 42 inert checks. Those targets lose other rows.

| Exact family | Result |
|---|---|
| Full 29-block plus catalog, first 49 minus factors, all four large-prime placements, winning minus trace fixed modulo \(5301533^2\) | 45 reciprocal plus pairs and 2 minus allocations. Of their 90 combinations, 63 have ordinary height and 38 also pass both heads and the physical \(5301533\) row. The only inert-passing five-row target is the original `465571739`. |
| Unlocked exchanges, up to two of the eight newly split plus primes reassigned, every interior 3-phase, full 48-factor minus stock, all four large-prime placements | 42 height-feasible reciprocal plus representatives. Three have local support for the six-row request adding 5501, and four for the request adding 956353. Neither exact join produces six. |

### Transferable phase-coset obstruction

At `465571739`, the minus trace \(L=a^2+(A/a)^2\) is
\[
L\equiv1791561\pmod{5301533},\qquad
L\equiv24911995484622\pmod{5301533^2}.
\]
Let \(p=5301533\) and write the plus divisor as \(d=z3^k\). With the base trace locked, the equation
\[
L+w+S^2/w=\pm2\pmod p,\qquad w=d^2
\]
has just two nonzero square roots in the variable \(w\), namely \(963945\) and \(2546025\). Both give \(2U=-2\bmod p\). Since \(\operatorname{ord}_p(9)=38\), a body \(z\) can reach a root \(w\) exactly when
\[
(z^2)^{38}=w^{38}\pmod p.
\]
This is an exact coset test. After it passes, \(w/z^2\) determines \(k\bmod38\). The test joins two half-catalogs of sizes 49,152 and 16,384, reducing **805,306,368** bodies to **23,640 root/body matches** before the phase and height checks. Exactly 90 plus divisors survive, giving 45 reciprocal pairs.

On the minus side, \(v_p(A)=1\), so one of the two squared factors vanishes modulo \(p^2\). The lifted component lock therefore fixes a single value of the squared active-factor product in each chamber. The exact 49-factor join finds two allocations, at addresses `(0,21723777,2897952)` and `(1,9049849,20992191)`. Direct integer replay of the 90 combinations gives physical profile sizes \(1,2,3,4,5,6,7\) with counts **\(28,7,2,0,1,0,0\)** after height and heads.

### Actual unlocked controls

| Added row | Projected pairs | Strongest relevant controls |
|---|---:|---|
| 5501 | 904 | Base-row size histogram \(2:679,\ 3:201,\ 4:23,\ 5:1\). The unique five-base target `826224027` has only four physical rows. Label 1 vanishes modulo \(53^2\), and inert 7 also fails. |
| 956353 | 8 | All eight have exact height and both large physical rows. The largest complete profile is \(\{53,956353,5301533\}\), on `1742680667`, with all inert checks. |

A literal joint repair retaining 5501 is **`822513563`**. Its complete profile is \(\{73,29,5501,5301533\}\), it passes every inert check, and \(1.3857\le n/H<1.3858\). It uses minus chamber 1, addresses `4510143,8938777`, and plus split mask 229 at phase 20559. Its physical reads in that row order are `(4819, 666, 8873114, 20412466002236)`. This is a four-row target.


### Replay

Compile batch.cpp with C++17 and run `python3 -I -B six7.py lock`. Root exact lock replay verifies 45 reciprocal plus pairs, two minus allocations, and no new five-row or sixth under the lifted anchor. Unlocked aggregate joins reported with full replay source but not rerun at root. The original complementary five-row remains.
