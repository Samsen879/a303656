# Original Q4: pointwise partial payment of the positive wide-layer angular spectrum

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This is a partial payment for the literal $g=6$ smooth positive wide layer with full original Brun support and both physical endpoints in each of the two phases. For every literal start and hard $q$ upper cut in the stated range, the proof pays (1) nonstationary exterior and both narrow transition bands with relative saving $13/4000$, and (2) the high-gcd stationary interior with relative saving $23/4000$. Sum these estimates only over disjoint parts. The remaining low-gcd stationary interior is not paid, and the every-start Boolean statement is not proved.

[Exterior and exact transitions](exterior.md) · [High-gcd stationary interior, including partial prime powers](interior.md)

The original angular/depth row weights are fixed across each actual height integral. The proofs may truncate a fixed row set by the declared hard boundaries, but do not silently insert a moving discontinuous mask. Both signed endpoint atoms are accounted for separately; a spectral partial payment is not already an all-layer or all-window claim.

Run `python3 -I -B replay_exterior.py` and `python3 -I -B replay_interior.py` with the standard library. The finite exterior checks include shared powers of 2, 3, 5 and 13, short shift phase exchange, lower-vs-upper hard boundary and a non-squarefree negative control. The high-gcd checks reproduce actual interior gate counts for both phases, zero and nonzero Ramanujan modes, vanishing at a partial-power mismatch and the exact seven-term coefficient vector at a matching partial power. These finite controls verify the exact local mechanisms, not the asymptotic estimates by themselves.
