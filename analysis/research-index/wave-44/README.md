# A303656 theorem index · Wave 44

Base [#787 at 4f8c81f5bfa1](https://github.com/Samsen879/a303656/tree/4f8c81f5bfa1334b6710184ffdb9b5a67c1d6681). This audit pins [#1148 at 69fab42a1184](https://github.com/Samsen879/a303656/tree/69fab42a1184b9f56f61fe4a5c09f734438ef55a). [Source map](source-map.json) binds the input blobs. [PR metadata](pr-metadata.json) records actual Git comparisons separately from mathematical and replay dependencies.

## Two physical keys, with separate level-15 counts

The fixed original gauge has index 14, \(j=9\), twist 1, \(x_0=1\), \(\alpha=(1,47,9,0)\), and labels \((1740,1722,1688,1362)\). Put \(p=11\).

| Key | Residue of the free coordinate | Integer center | Nonempty old charts | Row-29 extinct | Full final gate | Original roots mod \(p^{15}\) |
|---|---|---|---:|---:|---:|---:|
| \(K_5(0)\) | \((0,7,2,2,5)\) | \((143,84,13,2,5)\) | 211 | 200 | 11 | \(21\cdot11^{38}\) |
| \(K_5(1)\) | \((1,6,9,10,5)\) | \((551,292,53,10,5)\) | 211 | 200 | 11 | \(21\cdot11^{38}\) |

The published count for each key is **78549121234024379167245989812631018990301**. The two physical address sets are disjoint because their center residues differ; the audit also checks complete chart addresses and coefficient fingerprints against the independently regenerated #972 old-key records, 1,221 candidates per key and 211 live per key. The 211 triples \((\mathrm{ancestor},q_0,h)\) per key match the respective #1061 and #1074 digest used by #1148. These are distinct certificates from \(K_5(5)\) at #1134 and \(K_5(8)\) at #1118. The whole eleven-key \(p^{14}\) total stays \(31\cdot11^{37}\). The other key counts at \(p^{15}\), deeper lifts of the two keys, and integral Gram points are outside this result. [#972](https://github.com/Samsen879/a303656/pull/972) · [#1061](https://github.com/Samsen879/a303656/pull/1061) · [#1074](https://github.com/Samsen879/a303656/pull/1074) · [#1118](https://github.com/Samsen879/a303656/pull/1118) · [#1134](https://github.com/Samsen879/a303656/pull/1134)

## Independent regeneration coverage

| Key | Main charts | Main terminal charts | Extra unique selected terminal | Verified distinct | Still unreplayed | Full published stdout SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| K5(0) | 159 | 3 | 1 | 160 | 51 | full log unavailable locally |
| K5(1) | 164 | 11 | 0 | 164 | 47 | full log unavailable locally |

The bounded runs reached their timeout on K5(0) after 1100.009 s, K5(1) after 1100.009 s.

For each key the separate selector took the smallest independently regenerated coefficient fingerprint in its exceptional ancestor, after excluding the published named chart. Both selected chart runs passed the complete terminal gate and their new original positive and negative controls. Whenever selection overlaps the main run, the checker tests equality of the chart records.

The two original PR blobs and published checksums were read in full. The associated repository workflow had no archived stdout artifacts. A capped local prefix provides verified chart checkpoints. The published whole-key count still relies on the upstream full run for the missing charts. [Exact unreplayed chart identities](unreplayed-p15.json) · [Artifact availability](receipts/archive-availability.json)

## Row 29 and the terminal gate

In each key, the 200 ordinary charts have one nonzero digit in the original row 29 on their genuine \(p^{14}\) roots. The same five digits \(2,6,7,8,10\) each cover 484 old passing representatives, for 2,420 ordinary representatives per key. The exceptional ancestor contributes 11 charts of 121 such representatives each. For these 11 charts the row-29 coefficient package is identically zero after the normal correction, already before restriction. The remaining four projected rows still matter.

The replay computes \(R=Q_{29}/p^{10}\) after the normal correction at precision \(p^{11}\), for \(Q=F_{\rm tail}/p^4\). On the tangent coordinates of the actual old representatives it checks \(C=C_0+C_1z\), \(R=R_0+R_1z\), and \(R_1=\rho C_1\). When \(C_1\ne0\), the digit on the compatible set is \(R_0-\rho C_0\). When \(C_1=0\), it first requires \(C_0=0\). These tests concern actual old root blocks. The replay also checks vanishing variation along the next free and normal directions, so a nonzero \(R\) veto cannot be repaired by a child.

Each exceptional chart tests 1,331 subblocks with the full projected gate. Exactly 1,100 are empty and 231 pass. Each passing subblock contributes \(11^{13}\) reduced roots with \(11^{23}\) original-coordinate weight, giving \(21\cdot11^{37}\) per exceptional chart. Ordinary and exceptional groups partition the old set by full physical identity. At the preceding level these same 3,751 passing representatives per key each contribute \(11^{11}\) reduced roots with \(11^{23}\) weight, yielding \(31\cdot11^{36}\) per key.

The separate convolution evaluator rechecked the four named controls in the pinned README, including all 33 original equations and 32 highest-digit directions. The two negatives share the respective named chart with each positive and fail with ranks \(27/28\). Their zero-based nonzero digit lists are \(\{(14,7),(15,1),(28,7)\}\) and \(\{(14,9),(28,8)\}\). Row 29 is zero in both. The positives have \(27/27\) and no nonzero digits. [Original controls](receipts/named-controls.json)

## Local evidence

The pinned driver, published SHA-256s, and prior chart sources are bundled. The capture wrapper only mirrors each completed chart to a separate side ledger and flushes the same stdout bytes. The standalone checker joins those side records to the independent #972 census and recomputes the scalar, terminal, and published stdout hashes when the bounded run completes. It separately evaluates the original controls, independent of the printed reduced gates. The published PR contains the source and frozen hashes; the logs in this local bundle are fresh outputs.

Run within this directory:

    python3 -I -S -B check.py

[Run receipts](receipts/runs.json) record the exact local status for both keys. The existing Wave 43 proof and the priority #367/#356/#693/#765–774 evidence retain their prior scope.

The publication includes portable C source, not an executable from the runner. If needed, rebuild from this directory with `cc -O3 -fPIC -shared inputs/771/base205/native.c -o inputs/771/base205/native.so`.
