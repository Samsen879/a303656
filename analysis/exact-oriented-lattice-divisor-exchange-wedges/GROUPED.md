# Coarse projected wedges with exact full-address checks

**One projected lattice certificate replaced 1,009 full-address certificates** in the synthetic replay. The grouped join returned the same exact oriented candidates as both separate-address replay and an independent integer enumeration.

| Work on the positive control | Separate addresses | Shared projection |
|---|---:|---:|
| Lattice setups | 1,009 | 1 |
| Affine runs | 482 | 1 |
| Raw points unranked | 43 | 43 |
| Exact quotient divisions | 23 | 13 |

For \(D\mid M\), every exchange at full address \(c\bmod M\) belongs to the projected wedge \(u\equiv(c\bmod D)v\pmod D\). The verifier covers each occupied projected class by its determinant-one lattice certificate. After unranking, it checks primitiveness and reconstructs the **full** address \(uv^{-1}\bmod M\). The inverse exists because any prime dividing both \(v\) and \(M\) would also divide \(u\) at a valid full-address hit. Only then does it check the two exact divisibilities, caching them by denominator and numerator respectively. The physical read uses the exact quotients and the original orientation.

The positive control reconstructs \((u,v,a,b,U)=(5,4,60,796,68650)\). Vetoing **full address 3785** removes that witness while leaving the projected certificate unchanged. Address 4205 still passes both divisibility tests and fails the oriented read. A separate sparse-address control shows the tradeoff: coarsening increases raw points from **0 to 560**. The implementation enforces a raw-point cap and rejects an oversized projection.

For complete lift classes with finitely many vetoes, the address set can be represented implicitly. On this fixed wedge, increasing the lift factor gives a growing family with one geometric certificate and the same bounded raw-point work. Explicit address lists still require reading the list. The checker also matched 120 independent rectangle controls. No D13 row search or GitHub write was performed.


Run `python3 -B -O shared_wedge.py --verify shared_fixture.json` beside the original lattice checker. The case is synthetic; no broader native D=13 result. The original verifier and its exact marks remain unchanged.
