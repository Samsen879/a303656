# Provenance and immutable mathematical inputs

Frozen repository baseline:
https://github.com/Samsen879/a303656/tree/21ca85cc4eb2058ea165ceedabeb60425532a54d

The research clone used no checkout. Its empty worktree is not evidence of
repository deletions; no checkout or GitHub mutation is part of this work.
Historical PR inputs below are separate immutable artifacts, not a claim
that all were merged into the frozen baseline.

| Input | Immutable commit |
|---|---|
| #2059 physical head | 60f7891f82f381e59958a003c8b7a4dad67c67da |
| #2138 analytic predecessor | 4bbe1026c11baefb0046abb09367da3cc0f48341 |
| #2214 M1-source.zip | 538f323a0cb45a67421905ebdae3b4b61383e5e6 |
| #2219 signed clipping and bands | 829974319f71a3ece53c681ed93c103d74a78942 |
| #2233 scalar source | f363fece565bd07130228401b0fe71b05705cacf |
| #2284 LCM and cofactor | 2652960b5d2ea8c730a7632e836ae50dcace2c75 |
| #2331 restricted coset comparison | e37f2624878d06e5f797431a24bd0d4d307bf843 |
| #2336 user's independently verified comparison | ab50c1b3cf5e90887d6a2f60f02d5d9183a65725 |

M1 source path at its pin:
analysis/actual-weighted-raw-m1-effective-s70/M1-source.zip

SHA256:
02be91f7e76103346812abc443721ae5b8983769c0c2aefc780e23940ee6ad55

Scalar source path at #2233:
analysis/s67-conditional-whole-5adic-tower-invoice/gates_68_69_67_corrected.py

The archive is included intact. prepare_inherited_source in replay.py
checks its hash and unpacks it locally. The new K42 checker additionally
authenticates every file it actually reads. Other proof dependencies are
identified in the source notes rather than inferred from scalar outputs.

The K42 reconstruction re-accumulates the authenticated226191 physical CSV
rows, rebuilds701 continuation factors, and takes a new exact maximum over
511 inherited cube histograms. It does not regenerate the original physical
addresses or cube histogram counts. Those finite enumerations remain frozen
inputs from the pinned M1 archive.

The user's latest verification status for #2336 supersedes the older
candidate wording in that immutable PR body. Its cap224202344484609/10^18
is used only as a comparison; no #2336 or P1/Sol audit was repeated here.
The final s64 cap improves that number by12784909 units of10^-18 and has
the earlier onset stated in the report, within the same density conclusion.

Public primary mathematical references:

- https://arxiv.org/abs/1302.3839 — shifted multiplicative subgroup method.
- https://arxiv.org/abs/1802.00085 — Theorem1.2 and Corollary1.7, actual ranges.
- https://doi.org/10.1215/ijm/1255631807 — explicit prime/Euler bounds.

No full copyrighted mathematical paper is redistributed in this bundle.
New local lemmas, relation-lattice capacities, quantile transfers, endpoint
bounds and native controls are proved in the delivered research notes.

MANIFEST.sha256 authenticates the final files, excluding itself and generated
replay_output. It does not by itself prove any mathematical statement.
