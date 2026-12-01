# A native two-label split-minus H91 control

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is a certified actual split-minus prime with two different spectral labels, neither the native order. It rules out a general single-label assertion on this stratum, not the global H91 problem. Numerical minimality is not claimed.

**I found and verified an actual two-label split-minus prime**
$
p=67{,}763{,}063{,}787{,}851{,}521.
$
It survives both dual symbol tests and has two distinct primitive spectral labels. Neither equals the native physical label, so the prime gives **no frozen hit**. This is the first example I located. Numerical minimality is unverified.

| Quantity | Exact order | Cofactor after dividing by $9$ |
|---|---:|---:|
| Native $\beta^g$ | $12{,}435{,}962{,}787$ | $1{,}381{,}773{,}643$ |
| Spectral root at trace $39{,}045{,}915{,}238{,}913{,}418$ | $29{,}411{,}051{,}991{,}255$ | $3{,}267{,}894{,}665{,}695$ |
| Spectral root at trace $28{,}717{,}148{,}548{,}937{,}747$ | $5{,}882{,}210{,}398{,}251$ | $653{,}578{,}933{,}139$ |

All three cofactors divide the literal $C$. The minus period and each primitive spectral norm have exact $p$-depth one. The plus period is a unit. The frozen $F(T_E)\equiv23928454705157372\pmod p$ is also a unit. No comparison origin is used.

**The frozen ternary test passes, but the linked test rejects.** The frozen order-nine trace $14729422618754565$ agrees with the second spectral branch. In the linked formula, take $v=25\cdot11\cdot43$ and $u=C/v$. The second row’s native target has order $9$, while both spectral branches retain their $11$ and $43$ factors under the $u$-power. The row norm is $42228749115178320\bmod p$, a unit. The order mismatch also rules out every origin with the same $g$.

This establishes genuine multiple spectral support on the split-minus branch. Here the labels are nested and the period caps the contracted depth at one, so this example does not refute gcd-intersection propagation.


Run `python3 -I -B replay.py` for exact prime/order, p² valuation and frozen linked-read checks. The root also independently recomputed these arithmetic controls using BigInt. Dependencies: #2420, #2438, #2445.
