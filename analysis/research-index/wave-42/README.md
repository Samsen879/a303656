# A303656 theorem index · Wave 42

Baseline [#787 at 1fc22fd3abf8](https://github.com/Samsen879/a303656/tree/1fc22fd3abf88ec11282414dd94c3cb18e174a25). This addendum audits [#1134 at de33a22ddb62](https://github.com/Samsen879/a303656/tree/de33a22ddb62f4663a8c91adaef82e2bfb907404). The theorem, file inputs, and checked divergent Git heads are recorded in [scope.json](scope.json), [source-map.json](source-map.json) and [pr-metadata.json](pr-metadata.json).

## Full fixed \(K_5(5)\) at \(11^{15}\)

Under index 14, \(j=9\), twist 1, \(x_0=1\), \(\alpha=(1,47,9,0)\), labels \((1740,1722,1688,1362)\), key \((5,2,4,9,5)\), and integer center \((500,266,48,9,5)\), the exact original-coordinate count is **\(21\cdot11^{38}=78549121234024379167245989812631018990301\)** at \(p=11\), level 15. The whole key has \(31\cdot11^{36}\) roots at level 14. This count concerns this physical key. \(K_5(8)\) has a separate proof, and deeper lifts and integral Gram points remain open here.

| Old nonempty charts | Charts | Passing old blocks at \(p^{14}\) | \(p^{15}\) roots |
|---|---:|---:|---:|
| #1134 m8 | 154 | 1,694 | 0 |
| #1134 m9 | 33 | 363 | 0 |
| #1134 quartic | 2 | 242 | 0 |
| #1118 ordinary ancestor \((40,25)\) | 11 | 121 | 0 |
| #1118 exceptional ancestor \((33,9)\) | 11 | 1,331 | \(21\cdot11^{38}\) |
| Whole fixed key | 211 | 3,751 | \(21\cdot11^{38}\) |

The #972 single-key census replays all 1,221 old candidates and exports the 211 live charts with ancestor and original chart coordinates. Its all-candidate digest is **09c72d56f59bf8cad475c495960bf1082383effd80a2c694d503c0f6705830aa**. The checker intersects #1118's 22 full fingerprints with the 189 from #1134. Intersection is empty and the union equals the regenerated #972 live set, with matching addresses and per-chart old block shapes. It independently recomputes the two partition digests and the new scalar-ledger digest. [#972](https://github.com/Samsen879/a303656/pull/972) · [#1118](https://github.com/Samsen879/a303656/pull/1118)

The independent \(p^{14}\) replay follows #1106 and exports each actual surviving representative \(q\). On each new chart the checker pairs those \(q\)'s with the printed #1134 scalar, serializes the sorted \((q,c)\) list and matches that chart's through-block digest. Thus equality concerns the exact 2,299 representatives as well as their number. Each such old block gives \(11^{11}\) reduced \(p^{14}\) solutions and weight \(11^{23}\) per reduced solution. The new union therefore carries \(2299\cdot11^{34}=19\cdot11^{36}\) original-coordinate \(p^{14}\) roots. [#1106](https://github.com/Samsen879/a303656/pull/1106)

## Row 29 contract on true roots

In the fixed gauge, retain the actual integer block representatives and use the same tangent matrix for the second \(p^{14}\) equation \(C_0+C_1z\) and the normalized next row \(R_0+R_1z\), obtained as \(R=Q_{29}/p^{10}\) at \(Q=F_{\mathrm{tail}}/p^4\bmod p^{11}\). The frozen verifier checks \(R_1=\rho C_1\) in \(\mathbb F_{11}\), after the next normal section and coefficient divisibility are checked. On compatible blocks with \(C_1\ne0\), the digit is \(R_0-\rho C_0\). If \(C_1=0\), first require \(C_0=0\); the digit on those compatible blocks is \(R_0\). The first \(p^{14}\) projected equation has a unit direction in a new variable and can be solved on every block passing the second equation. The next free and normal directions preserve the original row. Mixed terms from two such increments are beyond the retained precision. The replay tests a single nonzero scalar per chart on the true \(p^{14}\) roots.

The ambient graph can vary. In ancestor \((40,14)\), chart \(u=(10,1,0,\ldots,0)\), the targeted coefficient readback finds eight terms with constant 5. A separate original-equation evaluator checks the ambient origin has row 29's digit 5 and fails original rows 15 and 28 of the \(p^{14}\) equations. The same chart has 11 genuine through-blocks and all have digit 8. The checker ties the representatives on this chart to #1106 and separately verifies ten original veto controls across the new charts, with original/augmented ranks \(27/28\) and zero slope in row 29.

The previous eleven exceptional charts each have an independently evaluated original \(p^{15}\) witness, including the published point digest beginning 6d982c33. The count \(21\cdot11^{37}\) per chart is the inherited #1118 full coefficient certificate, already independently replayed in Wave 41. The new original-equation positivity checks establish one witness per chart.

## Replay and text proposal

Run the portable checker from this directory:

    python3 -I -S -B check.py

The [run receipts](receipts/runs.json) give actual commands, timings, exits and hashes. The [manifest](manifest.json) pins the bundle. The unmodified #1134 replay reached its 620-second cap after 158 complete charts. A resumed pass verified the remaining 31 charts in 362.063 seconds and exited zero. The assembled exact full output matches published SHA-256 f60964f13588558edd01130674780ea7e81f737e9f07c5ef14fe6f5c5b0c02dd. The earlier prefix, resumed suffix and old-stage checks have separate receipts.

The [Wave 40 README replacement proposal](proposals/wave-40-README.md) restores the damaged math without modifying the reviewed README. Its [24 exact line replacements and SHA-256s](proposals/wave-40-math-lines.json) are also available. The relative links in the proposed replacement are written for its intended Wave 40 destination.

#367 retains \(224885250841757/10^{18}\), with \(227577731963248/10^{18}\) in the fixed mod-216 comparison. #356, #693 and each of #765–774 retain their previous evidence and scope.

The publication includes portable C source, not the runner's prebuilt binary. If a full generator requires it, run `cc -O3 -fPIC -shared inputs/771/base205/native.c -o inputs/771/base205/native.so` in this directory.
