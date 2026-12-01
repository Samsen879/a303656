# A sharper whole s=62 bound using native prime-power overlap

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. The complete root replay independently evaluates the prime-power groups and both exact physical-window scalers. This only improves the s=62 onset, not earlier or pointwise theorems.

The uniform cofactor bound improves both verified dyadic $s=62$ payments. **The tighter strict whole-window cap is $224.202659541226$ ppm** for every real $X\ge2^{2^{62}}$, with the original full modulus and exact integer denominator. Both physical scalers agree. The proof covers every retained terminal anchor and uses no short-relation test. [Pinned #2418 physical-window sources](https://github.com/Samsen879/a303656/tree/147a9b88e92c170be877ff265f33582a32a116a2)

| Moment input | New signed payment | Saving versus dyadic baseline | Total payment, rounded once | Strict cap |
|---|---:|---:|---:|---:|
| Safe $K_{42}<2/3$ | 779362893 | 244724 | 1177345991 | 224.202762352401 ppm |
| Tighter $K_{42}<.277$ | 676551717 | 351100 | 1074534816 | 224.202659541226 ppm |

### Retain the prime-power overlap

Use the existing positive periodic posterior comparison, after dropping the two old survival masks. Fix an anchor $p$, one axis $b=9$ or $5^{18}$, and $n=\operatorname{ord}_p b$. For a panel prime $q$, group it by the largest prime $r$ of $\operatorname{ord}_q b$, and retain the full valuation $e_q=\nu_r(\operatorname{ord}_q b)$. In the positive expansion $q$ is selected with formal probability $1/(q-1)$.

If the largest selected valuation in a group is $j$, and $v=\nu_r(n)$, the common residual exponent order contains $r^{(j-v)_+}$. This follows by fixing the other three exponent addresses: the anchor collision fixes one read modulo $n$, and the cofactor collision fixes at most one read modulo the selected lcm. Distinct group primes multiply in that same residual order. Hence the upper factor is
$
\prod_r F_{r,\nu_r(n)},\qquad
F_{r,v}=\mathbb E\,r^{-(J_r-v)_+},
$
where $J_r$ is the largest selected valuation in group $r$, or zero if none is selected. The product evaluates the formal selection weights on disjoint groups of columns. The actual exponent labels continue to use the shared clocks.

For example, the actual panel column $q=39367$ has $\operatorname{ord}_q9=3^9$. At the native anchor $p=1152921504606846307$, the base-9 anchor order contains exactly one factor of 3. The selected column therefore retains a $3^8$ residual clock. Its singleton group factor is $129136883/129140163$. Treating the entire group as absorbed when $3\mid n$ would charge one.

The directed knapsack uses cost $\lfloor32\log_2r\rfloor$ for each absorbed level and refund $\log(F_{r,v}/F_{r,v-1})$. The costs are exact bit lengths of $r^{32}$. The refunds are bounded above by rational logarithm series. Allowing the levels to be bought out of order is a positive relaxation. The sum of the costs of the actual levels remains at most $\lfloor32\log_2 n\rfloor$.

For $p\le Z$ and $2^j\le p<2^{j+1}$, the base-9 budget is $32j-1$. At $p>Z$, literal membership in the full $Q_I$ supplies either the base-3 or the base-5 order reservoir. Their respective budgets are $960$ and $904$. The resulting uniform factors for the terminal part are:

| Terminal class | Upper factor |
|---|---:|
| $2^{50}<p\le Z=2^{60}$ | $0.802131219569$ |
| $p>Z,\ p\mid L_3(H_3)$ | $0.798423334454$ |
| $p>Z,\ p\mid L_5(H_5)$ | $0.798364172054$ |

This covers the unresolved anchors, including ones with short relations. The improvement comes from retaining partial absorption and using the multiplicative order budget.

### Physical-window transfer

Let $A_j$ be the pinned upper bound on the common positive anchor tail at $2^j$, with the original $\lambda^{-2}$ convention. For $24\le j\le50$, sum the new nondecreasing dyadic factors by parts against that **same** positive tail:
$
C_j=g_jA_j+\sum_{t=j+1}^{50}(g_t-g_{t-1})A_t.
$
Here $g_{50}=0.802131219569$ bounds the entire part beyond $2^{50}$. For $20\le j<24$, use the $2^{20}$-panel factors through $j=23$ and then keep the $j=23$ factor as a bound on the later part. This avoids subtracting two independently certified upper tails. The resulting $C_j$ are nonincreasing, including at the change of panel.

I replaced only the cutoff function in the pinned window replay. The max-slope and adjacent-pool scalers agreed on both rows. The full $Q,Q_I$, raw charges, terminal divisor band, split marks and transients remain in their existing positions. The correction applies for every real $X\ge2^{2^{62}}$ with the same fixed parameters. For each literal label shift $\sigma$, the endpoints are $X-\sigma,2X-\sigma$, and the exact denominator is $\lfloor2X\rfloor-\lfloor X\rfloor$. The two reserve ticks and the final single rounding are included in the table.

### Exact replay core

This computes the new group tables from the actual panel orders. Feed the resulting cutoff function into the pinned [window replay](/workspace/scratch/dc076fb1d8af/a303656-codex-audit/updates/wave-295/sources/window.py) at its existing $s=62$ case.


## Replay

Use the original dependency files in the [immutable Wave 295 tree](https://github.com/Samsen879/a303656/tree/b754e803649e66853b1575b303769a31a875fd7d/analysis/research-index/wave-295/sources). Preserve its `wave290` subtree and `posterior.json`, then run `python3 -I -B replay.py PATH/sources/wave290/window.py PATH/sources/posterior.json`. The replay validates exact source hashes and both physical scalers' agreement. This release depends on #2398, #2418, #2421, #2436 and Wave 295. It leaves the original sharp endpoints, true integer denominator, signed terminal divisor band, old reserves and separate physical moment intact.
