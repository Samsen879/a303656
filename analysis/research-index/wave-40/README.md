# A303656 theorem index · Wave 40

This addendum starts at [#787 `48c369357876`](https://github.com/Samsen879/a303656/tree/48c3693578766af15d75e18408e24916dbb3b71f). The materials audited here are open drafts. Exact PR heads, checked Git comparisons, source blobs and file SHA-256s are in [pr-metadata.json](pr-metadata.json), [source-map.json](source-map.json) and [manifest.json](manifest.json).

## Fixed (K_5) family at (p^{14})

For (p=11), index 14, (j=9), twist 1, (x_0=1), (alpha=(1,47,9,0)) and labels ((1740,1722,1688,1362)), the 11 keys with (e=5) and (i+j'=7mod 11) have **(31cdot11^{37}=10541224061708899368764613351478621596101)** original-coordinate roots in total. This is the aggregate for this family and this level. Other families, family-wide (p^{15}) and integral lifting remain open here.

| Physical key (vmod 11) | Source for (p^{14}) | Replay evidence |
|---|---|---|
| ((0,7,2,2,5)) | [#1061](https://github.com/Samsen879/a303656/pull/1061) | Wave 32 frozen count digest, 46 actual chart rows, raw controls |
| ((1,6,9,10,5)) | [#1074](https://github.com/Samsen879/a303656/pull/1074) | Wave 33 frozen chart rejoin and raw controls |
| ((2,5,5,7,5)) | [#1081](https://github.com/Samsen879/a303656/pull/1081) | Wave 35 frozen 211 chart and 176 screen rejoin, raw controls |
| ((3,4,1,4,5)) | [#1092](https://github.com/Samsen879/a303656/pull/1092) | Wave 36 frozen 211 chart and 176 screen rejoin, original and carry controls |
| ((4,3,8,1,5)), ((6,1,0,6,5)) | [#1111](https://github.com/Samsen879/a303656/pull/1111) | Both full coefficient replays in Wave 40, then six separate original-coordinate checks |
| ((8,10,3,0,5)) | [#1106](https://github.com/Samsen879/a303656/pull/1106) | Wave 39 complete coefficient replay, disjoint 200 #928 and 11 #911 chart union |
| ((5,2,4,9,5)), ((7,0,7,3,5)), ((9,9,10,8,5)), ((10,8,6,5,5)) | [#1106](https://github.com/Samsen879/a303656/pull/1106) | Frozen full count receipts and Wave 39 original-equation controls |

[The key ledger](keys.json) carries all integer centers and exact old/new fingerprints. Its (p^{13}) fingerprints have three explicit serializations. #972 includes **all 1,221** charts for each of ten keys. #1061/#1074/#1081/#1092 pin the live `(ancestor, q0, coefficient SHA)` triples, while #1106/#1111 pin the six-field live rows. The `K5(8)` all-candidate count and old shape come from #893, with #928's 211-row projected digest and the full live digest checked in Wave 39. The Wave 40 single-key #972 replay regenerated all 1,221 K5(6) candidates, matched the #972 candidate digest, and independently matched #1111’s six-field live digest for all 211 live charts. The optional all-eleven old-chart regeneration hit its 400-second cap at the 5,200-chart progress line. The aggregate uses the frozen old receipts on the other keys. Matching the integer centers and their distinct physical residues is the disjointness check. The checker also independently sums the old shape and current weights.

All 2,321 live old charts consist of the same per-key split of 176 m8, 33 m9, and 2 quartic charts. Per key, the (p^{14}) expansion passes (165cdot11+11cdot121+33cdot11+2cdot121=3751) old blocks. Each contributes (11^{11}) reduced roots and (11^{23}) original-coordinate tail weight, giving (31cdot11^{36}) per key. The gauge is part of the physical identity. The #771 theorem has a separate index-12 scope even though its assembled replay stack supplies source files.

### #1111 carry and original equations

Both complete runs returned exit 0 and matched both count/atlas digests. On 422 charts the frozen generator checks one shared tangent restriction per chart. It checks 48,642 old blocks at the scalar level, using integer differences of the actual block representatives and one common tangent matrix for each chart. The replay uses fixed #1074, #1049 and its #979 adapter, and the #771 stack. Git comparisons turn up divergent heads for #1074 and #972 against #1111. These are respectively input and partition dependencies.

With (R) read modulo (p^9), set (J=Pi(E(U+p^6e)-E(U))/p^9), read modulo (p). The key condition is the unit (p^8) normal slope and (Rin p^8). The normal digit (t=-R/p^8mod p) changes the projection by (p^9tJ=-pRJmod p^{10}). The next normal digit has no projected effect at this precision, and the quadratic increment is divisible by (p^{12}).

| First chart | Coefficient in (Pi E) | Integer (RJ) representative | Corrected coefficient mod (p^{10}) |
|---|---:|---:|---:|
| K5(4) | (4p^9) | (4p^8) | 0 |
| K5(6) | (5p^9) | (5p^8+p^9) | 0 |

The exact (RJ) representative for K5(6) is 3429742096. Reducing (RJ) modulo (p^8) prematurely drops the needed digit. The fresh K5(4) log adds the mixed-coefficient line to the older frozen output. K5(6) matches the frozen output byte for byte.

On the same K5(6) chart with (q_0=(7,0,ldots,0)), the ordinary screen is (1+10lambda_1+4lambda_2mod 11). The independent convolution evaluator rechecked all 32 equations plus the gauge and all 32 final-digit directions. At ((0,0)) original zero-based row 28 has digit 1 and the original/augmented ranks are 27/28. At ((6,4)) all rows vanish and the ranks are 27/27. Both points reduce to roots at (p^{13}). The checker tests these and the other four printed original controls, including physical key extraction.

## Actual two-large-inert-prime correction

- [#1114](https://github.com/Samsen879/a303656/pull/1114) gives the exact (D_2 b_{sqrt X}=b) identity for the even actual remainders with odd part at most (X). At (z^3>X), (D_2b_z-b) is the sum over distinct inert (z<p<q) with true two-square quotient (m/(pq)), with at most one contributing pair per remainder. A large inert square stays in the true count. The parity correction changes the actual projected energy by (o((log X)^3)) for every fixed (0<	heta<2/3) in (z=sqrt X e^{-(log X)^	heta}), uniformly in projection modulus. Pairing across an extra weight gives single or double finite differences. A hard lcm cutoff can leave these differences nonzero.
- [#1117](https://github.com/Samsen879/a303656/pull/1117) gives (mathbb E_r T_z^3ll(log X)^{9/2}) for true finite truncation throughout (X^{1/4}le zlesqrt X), retaining all actual label multiplicities. Application to the correction retains the separate (z^3>X) condition. Interpolation gives squared-error exponent (3/4) in ((1+V)/log X), with (V=log(X/z^2)); the cross-term exponent is (3/8). This extends the uniform energy comparison to each fixed (0<	heta<1). At fixed (alphain(1/3,1/2)), (z=X^alpha) has correction mean of order ((log X)^{3/2}) on both actual slices. A centered lower bound and the low-prime orthogonal residual remain open, as do long-lcm signed contributions.
- For the claim immediately after #1117 (2), the Selberg denominator factor is (g_j(p)=j(p-1)/(p^2-j(p-1))) for a good inert prime when one throws out the (j(p-1)) residues with valuation one. For (j=2,3), (g_j(p)ge j/p). For (j=1), (g_1(p)=(1/p)(1-1/(p^2-p+1))<1/p). The product of the corrective factors is positive uniformly in the range of primes, which repairs the termwise comparison on squarefree (d) and preserves (2). [Nowak, Lemma 1](https://arxiv.org/pdf/math/0410010)

The independent small control constructs true sums of squares by direct square addition, marks forbidden valuations by prime-power sieving and counts corrections by enumerating prime pairs and true quotients. At (X=4096,z=32), it recovers the two frozen finite outputs, including full-label (sum T_z^3=155210,282015) on the two slices. It checks the actual finite fibers for four moduli and the local Selberg fractions separately.

## Reproduction and continuity

Run `python3 -I -S -B check.py` from this directory. [receipts/runs.json](receipts/runs.json) records actual commands, timings and digests separately from the frozen evidence. For full #1111 generation, use the command templates in that receipt and the physically bundled inputs. The (p^{13}) wrapper can run a chosen key with `python3 -I -S -B p13_atlas.py inputs/generator/771 6`. Its generated identity rows use the same six-field serialization as #1111.

Priority claims retain their previously audited scope. #367 remains (224885250841757/10^{18}), with (227577731963248/10^{18}) in the fixed mod-216 comparison. The #356 denominators and quantifiers remain (348499/348511), (4788/4788), finite joint (5/29) and its admissible wings. #693 retains the fixed index-76, twist-1, (x_0=1) extinction and the prior #345 replay scope. The ten original #765–774 entries retain their separate scopes.

Publication bundles the pinned C source, not a compiled shared library from the runner. If a full generator requires the library, rebuild it locally with `cc -O3 -fPIC -shared inputs/generator/771/base205/native.c -o inputs/generator/771/base205/native.so` from this directory. The published manifest pins the portable source and receipts.
