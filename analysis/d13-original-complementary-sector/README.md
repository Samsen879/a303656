# D13 original sign-1 candidate sector and split recovery

This increment isolates the complementary sector for the original fixed-U
D13 j=10 sign-1 row. The pinned mixed-phase proof has H = f[34] f[36] and
places both blocks outside the complementary quotient k. The precise
prime-support condition is `k.Coprime H` when the source writes `t = C*k),
where `C = 3^22610`.

## What Lean checks

The fixed identity is `S = H*(C*originalN)` with
`H.Coprime (C*originalN)`. For any original axis product `d*t = S`,
`native_axis_sector_iff` proves `H divides d` iff `t.Coprime H`.
`native_quotient_sector_iff` gives the equivalent test on k when
`t = C*k` is supplied.

Let `e = d/H`. Given the sector test on t, the mandatory factor
`F divides e`, the original closed physical endpoints, and the full
j=10 sign-1 residue, Lean recovers the row index and the exact split

```text
d = H*(F*rowU i)
t = C*(t/C)
(t/C)*(F*rowU i) = originalN.
```

The inverse-row proof cancels the scale modulo the native step, and
uses the out-of-cut predecessor to handle the lower endpoint. The
signature `e % 96 = 1` follows from the full signed residue and is enough
to invoke the established exact signed quotient lemma. A read-only
Python replay independently reconstructs H and N from the compact
stock, checks the original saved axis product, and recomputes the
j=10 residue 290568067681 and step 334731302496 by the archived simple
root formula. It reads only pinned literal data and source text.

The optional attachment reuses the prior stock equivalence to give

```text
rowU i divides stockR1  iff  topBlock*knownP divides t/C.
```

The requirement `topBlock*knownP divides t/C` is still the complementary
allocation premise for stock support. Connecting an arbitrary eligible
candidate to the sector, mandatory factor, physical interval and
phase inputs remains external. Terminal capture, authentic receipt
products and classification of arbitrary candidates are outside the
proof.

## Controls

- The archived Gaussian anchor with tag 1694572635 has the exact corner
  product and positive head. Its t is outside the H-free sector and
  H fails to divide d.
- A synthetic high-t example has the exact axis product and t = C*k
  while k shares H. A second choice on the same product gives the
  positive sector.
- The actual immediate predecessor has the full signed residue
  and the correct scale, and falls below the original lower bound.
  The first genuine row address is inside both physical bounds.
- A small shared-factor control exhibits why the fixed stock must be
  coprime to H for the reverse sector implication.

## Portable replay

Use Lean 4.28.0 Std at commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, Bash and Python.
Use the external historical order-caps ZIP and the ordinary stock,
assembled floors, and Gaussian directories named in the
[exact #2926 source allocation](https://github.com/Samsen879/a303656/tree/a6671c2b794c0ddfdb9c33e4f697ff60b6f7df00/analysis/d13-sign1-source-stock-allocation).
Pass that precise #2926 directory fifth.

```bash
bash replay.sh ORDER_CAPS_ZIP STOCK_DIR ASSEMBLED_FLOORS GAUSSIAN_DIR SOURCE_ALLOCATION_DIR
```

The optional sixth parameter is a retained compiled #2926 build
containing StockAllocation.olean. Its corresponding source must match
the pinned bytes. That form checks the stock-equivalence attachment.
All prior text dependencies are verified; no raw evidence is bundled.
