# Provenance

Original frozen main: 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The Q6c fixtures were published separately in
[PR #2691](https://github.com/Samsen879/a303656/pull/2691)
at 34e9a45740dab59c18303239e30d568f2b555aa5. The source archive
D13_fixed_U_mixed_q_order_caps.zip has SHA-256
0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957.

The independently audited R7-02 archive
A303656_R7-02_research_bundle.zip has SHA-256
d165db3a1449c8cb004e291588f171a4cd290e95fd4ae90c8a4d4b531e49e6b1.
The three fixed input files were compared byte for byte with that archive.

The compact certificate.json carries these immutable extracts from R7-02.

| Extract | R7-02 member | SHA-256 |
|---|---|---|
| Five by ten odd-prime witnesses | verify_odd_saturation.py, literal WITNESSES only | 9f35512984037f4ad4cd3fe11530f00f1b802986b9517662fcafd2e9190db464 |
| 2P bit lengths and numerator/denominator digests, elliptic torsion count pairs | receipts/portable_replay/height.json | 242b7fea7920548511c29ac07c60b39a5337b216346285eaaa11c8befa013590 |
| Finite field Jacobian count controls | receipts/portable_replay/genus2_torsion.json | ed2edfa8e5c483aaf7f80667d9298c4d9e7212eb33aa24d0d1933bc92a8c25d6 |
| Original L-derived X endpoint digests | receipts/portable_replay/integral_genus2.json | 2b6fe7226a0b6cfe766d7f3ebb29f2ba41c770fef13dda0425a31890e61e64a6 |
| Original t endpoint digests | receipts/portable_replay/phase.json | af472e12a18a75f9fcbfbe666ba83a03e970c8c171f9e79199c1ca702688df52 |

The selected residue witnesses are replayed on the actual shifted
models. The tangent replay independently matches each recorded 2P pair.
The rounded-t X interval, its two reductions, and its adjacent endpoint
checks are computed directly from the pinned bridge and full receiver.
The synchronized subgroup interface follows from the two-primary
preimage argument in README.md. This bundle neither evaluates other
R7-02 claims nor uses Lean CRT or R8-02 coset evidence.
