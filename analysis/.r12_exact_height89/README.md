# Certify the least representable shift at n=16105990

For the fixed target **$n=16{,}105{,}990$**, the least shift $3^c+5^d$ that leaves a sum of two squares is **$531{,}446$**. The witness is
$
16{,}105{,}990=1340^2+3712^2+3^{12}+5.
$
The certificate excludes **all 108 lower-shift exponent pairs**, across 18 occupied phases. A separate integer-square enumeration verifies every exclusion.

### What the planner certifies

Start with every $c,d\ge0$ such that $3^c+5^d<531446$. All remainders are positive. The following counts are in exponent pairs, so equal shifts retain both labels.

| Exclusion step | Labels excluded | Remaining |
|---|---:|---:|
| Odd part of the remainder is $3\bmod4$ | 54 | 54 |
| Exact odd valuation in the frozen panel, outside the four planned rows | 23 | 31 |
| Exact odd valuation at $11,43,7,31$ | 10 | 21 |
| Omitted prime $3$ | 19 | 2 |
| Omitted primes $59,383$ | 2 | 0 |

On the 31-label packet, R88 uses separators $11,43$ and lobes $7,31$. The ranked menus have sizes $4,3$. Budget zero uses **12** local profiles. Budget one uses **zero** local profiles and one fixed-label solve for $10\bmod11$. The ordinary branch caps at 8, and the fixed-label branch gives the exact global cap **10**. The oracle checks ranked-menu equality pointwise. Exact odd valuations at the prescribed target attain the cap.

The planner operates on relaxed divisibility masks. A rejection requires the actual odd valuation. At shift 82, for example, $v_7=4$ and $v_{43}=1$, so the rejection belongs to 43. A separate true norm at the same target, $n-3^{13}-5^{10}=651^2+2079^2$, has $v_7=2$.

**Three omitted primes are necessary and sufficient for this closure method.** After the 2-adic and complete frozen-panel tests, the shifts $4,15628,78206$ have pairwise disjoint sets of possible odd inert blockers:
$
\{3,22943\},\qquad \{59,139\},\qquad \{383,5231\}.
$
The choice $3,59,383$ closes all 21 labels. At shift 4, the exact valuation is $v_3=3$, so a mod-$9$ test alone would miss the rejection.

### A certified congruence extension

Keep the complete 2-adic and 3-adic gates fixed using $2^{11}$ and $3^4$. The remaining 13 labels have only valuation-one inert obstructions. Each extra prime $p$ therefore costs a factor $p^2$ in the congruence modulus and covers its actual incidence set. An exact set-cover recursion branches on a chosen uncovered label and charges each prime only once.

Under a budget of **three omitted primes total**, the smallest modulus in this certificate class is
$
U=230572235359486925395338874721414233545922480128.
$
With the budget removed, the optimum replaces 379 by the additional omitted prime 83 and reduces the modulus by a factor $(379/83)^2$. Both optimality statements keep the complete 2-adic and 3-adic gates fixed.

For every $n'>531446$ with $n'\equiv16105990\pmod U$, the same lower-shift window is excluded. The explicit subsequence $531446+(1340+Ut)^2+3712^2$, $t\ge0$, also has a witness at the endpoint, hence the same exact minimum. These quantifiers concern the certified progression and subsequence.


Run `python3 -B height89.py`, then run `python3 -B verify_panel.py` with the pinned catalogue, `cut87.py` from #416, and `plan88.py` from #421 on PYTHONPATH. No uniform bound across targets is asserted.
