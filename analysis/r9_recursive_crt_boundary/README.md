# Exact recursive CRT boundary tables

This extends the two-block count in #171 to binary trees. It gives exact counts for fixed target vectors, not all-target positivity.

Let $U$ be the full panel. For any row subset $S$, let $P(S)$ be the componentwise LCM of its true row orders, taking $P(\varnothing)=(1,1)$. Each table $F_S$ counts allowed pairs on the full period $P(S)$, projected to the boundary
$$
D(S)=\gcd(P(S),P(U\setminus S)).
$$
All operations on pairs are componentwise.

Split $S$ into disjoint children $A,B$. Enumerate $z$ modulo $M=\operatorname{lcm}(D(A),D(B))$ on both axes and accumulate
$$
F_S[z\bmod D(S)]\mathrel{+}=
F_A[z\bmod D(A)]F_B[z\bmod D(B)].
$$
The key is $M=\operatorname{lcm}(D(S),\gcd(P(A),P(B)))$, as witnessed prime-power by prime-power. To see this, with inside exponents $a\ge b$ and outside exponent $c$, the exponent of $M$ is $\min(a,\max(b,c))=\max(b,\min(a,c))$. The overlap $\gcd(P(A),P(B))$ divides both child boundaries. Thus a compatible pair of full child residues determines exactly one $z$, and every pair counted at a fixed $z$ is compatible and has exactly one full parent residue by CRT. The root output is a single exact count.

At a leaf fill each boundary cell with the same total period/boundary ratio before the exclusion. The two scaled power cycles are injective on their **actual** periods; an eventual constant axis has period one. Build the inverse of one cycle and scan the other, subtracting one in the corresponding boundary cell for each matching hit. This costs $O(P_x+P_y+D_xD_y)$ instead of scanning the leaf rectangle.

## Reproduction and limitation

Run `python3 plans.py` (standard library). The exact subset planner minimizes the sum of leaf lengths, written leaf cells and join-grid visits. It is exponential in row count (approximately $3^n$ bipartition evaluations). Planning time is reported separately and is not included in the work figures below.

* Native 14-row panel: global period $34,459,425\times1,276,275$ (43,979,702,641,875 points). The cheapest plain two-rectangle scan visits 55,078,092 cells. The recursive plan has 20,419 post-planning visits by the specified cost model, peak table 4,225 entries and peak join grid 12,675. This comparison includes the improvement from the leaf shortcut and is not a wall-clock claim. The exact survivor counts at phase $(0,0)$ are 18,251,869,825,602 for target 20470 and 21,044,302,901,853 for target 6624.
* Mixed-modulus holdout with moduli 7,169,11,19: all 36 phases times three distinct targets agree with literal full-period enumeration, including #171's 36,608 count.
* The code independently regenerates the 51-row non-$W$ core at cutoff 12251. The best of the included simple heuristic plans has a peak join of 924,392,503,125 and is rejected before allocating the dense arrays. No recursive count is claimed for this larger core. This exclusion is about the tried heuristic, not a lower bound on every tree or every algorithm.
