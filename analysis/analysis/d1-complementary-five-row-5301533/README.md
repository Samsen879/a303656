# Certify the first literal D=1 five-row witness using 5301533

**The independent \(5301533\) route now has a literal \(D=1\) five-row witness.** Target `465571739` has complete physical profile **\(\{73,1181,29,53,5301533\}\)**. It passes both heads, all 42 inert checks, and both original integer Gaussian norm identities. Its ordinary height is \(1.3016\le n/H<1.3017\). The \(956353\) row is absent, and no sixth row was found.

The witness uses minus chamber **0**, half-addresses **`4946561, 2897952`**, and the following actual plus divisor:
\[
d_{\mathrm{new}}
 = \frac{d_{\mathrm{old}}}{3^{20534}}\,
   \frac{6529}{40801}\,3^{20535},
\qquad
d_{\mathrm{old}}=\operatorname{seed}(\texttt{right},34308075221).
\]
The old plus address comes from the literal two-large-row control `3249125339`. The new divisor is outside the old 21-block plus catalog. The old catalog assigns a 394-bit block containing 40801 as a unit. This move transfers **40801 alone** and leaves the rest of that block on its original side. The \(U\bmod p^2\) reads, in the order \(73,1181,29,53,5301533\), are **`(4235, 1216431, 726, 425, 7743673573383)`**.

### Refined stock and exact search scope

Eight actual prime splits refine the plus stock from 21 blocks to 29. Each occurs to valuation one. Their respective orders of 3 are:

| Prime | 16417 | 40801 | 149873 | 205633 | 651169 | 1155169 | 1326817 | 2084833 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Order | 8208 | 816 | 5168 | 816 | 2736 | 432 | 2448 | 8208 |

The three earlier large-overlap minus controls have the same fixed cut after stripping the 48 active factors and the two large primes. On the plus side, I started from four literal overlap divisors and allowed one block out, one block in, and every interior \(3\)-phase, with at least one of the eight prime splits exchanged. After reciprocal identification and exact local feasibility at the five requested rows, **37** plus shelves remained. The highest-ranked eight were joined against the full 48-factor minus menu in chambers 0 and 2. Ranking used the product of the five local root counts times the outward log-height width.

| Indexed rows | Minus chamber | Projected pairs | At least five base rows | Five physical rows, all inert checks |
|---|---:|---:|---:|---:|
| \(5301533,1181\) | 0 | 3,379 | 8 | **1** |
| \(5301533,1181\) | 2 | 3,207 | 4 | 0 |
| \(5301533,956353\) | 0 | 4 | 0 | 0 |
| \(5301533,956353\) | 2 | 1 | 0 | 0 |

All five projected records in the two-large-row joins had exactly those two base rows. That obstruction applies to the eight tested shelves and the two tested chambers.

Two controls on the winning plus shelf distinguish the physical and inert gates:

- `455738715` has the same five physical rows and both integer norms, but fails the inert screen at 7 and 23.
- `3693759963` passes all inert checks and has \(U\equiv1\bmod29\), but its label-6 remainder is zero modulo \(29^2\). Its complete physical profile is \(\{73,1181,53,5301533\}\).


### Replay

Run `python3 -I -B q7.py controls`. The standalone wrapper uses the included joint replay's seed_a identifier. Positive control passes actual rows 73/1181/29/53/5301533 and all exact norms, height, heads, and 42 inert tests. The 956353 row is absent; no sixth. Search counts supplied separately from the root-replayed literal controls.
