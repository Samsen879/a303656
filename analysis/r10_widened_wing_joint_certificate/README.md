# Joint finite-panel avoidance for the widened largest-order wing

At phase (c,d) with c=0,1 and 0≤d<18, the labels are 3^(c+2x)+5^(d+18y). For p≥5 use modulus p if p=3 mod 4, and p² if p=1 mod 4. Let a_p,b_p be the two true axis periods (use period one for the eventual constant term at 5, taking d+18y≥2). Let q=L(p) be the largest prime factor of lcm(a_p,b_p), with e its depth in that lcm.

Set H={p≤12251:p≥L(p)²} and W2={p:L(p) is odd and p<2L(p)^(e+1)}. For **every finite subset** of H ∪ {12323,12343} ∪ W2, every phase, and every assignment of one forbidden residue per row, there is the **same pair of nonnegative exponents** avoiding all the residues. There is no simultaneous conclusion for rows outside this panel. There is no height bound or positive infinite Haar mass conclusion.

## Locked base

Start from B=H ∪ {12323,12343} ∪ {p:q≤103,p<q²}, of size 347. Let E_q be the q-depth in lcm of its two full periods. A row of W2 with e≤E_q cannot be restored as a fresh level relative to this base. Such a p is below max_q 2q^(E_q+1)=29282, from the actual orders. Recompute every row below this cutoff: 205 are locked, of which 20 are outside B. Adding them gives 367 rows with the same axis periods as B. Exact digit peeling with strict fewer-than-q reader groups gives 35 nonempty reverse groups and the same 77-row terminal core. Each restored group keeps at least (q−k)/q of extensions if it reads the highest free q digit and has k rows. The code verifies each reverse group against its actual preceding periods and keeps all multiplicities.

## A positive core certificate with no assumption of independent row labels

Remove the 19 rows reading the depth-one 17 digit. The remaining 58 rows use the original axis periods (70945875,7882875). Their three disjoint anchor groups use only the 3, 5 and 11 prime-power coordinates respectively. For each phase let gamma_p be the largest atom of the true label distribution in row p and b_i=1−sum of gamma in anchor group i. The anchor survivor events are independent because their CRT supports are disjoint. A separate bad row reading a subset T of these supports is independent of the nonread anchor events. Its joint bad mass is at most gamma_p times the masses of those nonread anchors. Hence the survival lower bound is
```
prod_i b_i * (1 - sum_{p not in anchors} gamma_p / prod_{i in T_p} b_i).
```
To justify replacing true anchor masses by b_i, note that the bracket is nonnegative already at b_i, increases coordinatewise, and the prefactor is positive and also increases. The code uses exact cyclic-bitset histograms and computes the minimum over all phases as 320783061607/2959034203125.

For any fixed surviving old fiber, the 19 rows read a shared 17×17 grid. Two rows use only the y coordinate and forbid at most 34 grid points together. In each of the other 17 rows the two varying terms run through cosets of the order-17 subgroup of F_p*. For nonzero target divide by that target. The number of solutions is bounded by the largest bucket among (z^17,(1−z)^17), z≠0,1, since taking seventeenth powers identifies exactly the subgroup cosets. For zero target, raising the equation to (p−1)/17 forces a line in the common digit coordinates x mod 17 and y mod 17; if feasible it passes through the common center c+2x=d+18y=0. Both projected bases are nontrivial. There are eleven possible nonhorizontal directions. Any subset of nonempty zero lines has union of size 1 plus 16 times the number of chosen directions, or 0 for the empty subset. Combine this with the exact nonzero caps of the remaining rows. Maximizing over all subsets, even without phase restrictions on whether their lines are feasible, forbids at most 233 grid points, so every old fiber leaves at least 56/289. This is a deliberately phase-independent alternative to sharper phase-specific bounds.

Thus the rebuilt 367-row panel leaves a uniform mass at least 5064066118223970057584640/5145155919908434549086088245240259 > 9.8×10^−10.

## Extend each finite subpanel beyond the locked base

For the remaining W2 rows, order by largest prime q, then by q-depth e. Older rows cannot read a larger prime digit, or the next q-depth. In a layer first resolve the rows reading the next y digit but not the next x digit, then the rows reading the next x digit holding y fixed. For every nonphysical row p≠q, the order condition implies p=1+2tq^e with 1≤t≤q−1; this includes the split case since q≠p. If q=3 mod 4 there is no split physical p=q. If q=1 mod 4 (thus q≥5), one of t=1,2 is excluded by divisibility by 3, allowing the possible extra physical p=q at depth one. Hence a layer has fewer than q rows, so the same fresh-digit proof applies. The old root may contain locked rows rather than fresh ones; the finite root rebuild is what removes this obstruction. A held-out row p=131071 is now covered: it has q=257 and e=1, and moving by the old x period changes its label from 2 to 104694 at phase (0,0) without changing the base labels. A locked row such as 12451 cannot be repaired while keeping that same entire old fiber.

Run `python3 verify.py` with assertions enabled (standard library). Covers the wider W2 jointly with its true finite base, not the other excluded rows from [#193](https://github.com/Samsen879/a303656/pull/193) and not the original pointwise conjecture.

A [second checker](verify_phase_sharp.py) independently reproduces the anchors, adds phase-specific feasibility, and gives worst per-fiber survival 81/289. The resulting complete-base lower mass is 51273669447017696833044480/36016091439359041843602617716681813 > 1.42×10^−9. It also exercises exact frozen-step controls at (q,e)=(3,9),(73,2),(109,1),(257,1), including the split row at p=109. This changes no panel scope.
