# Exact CRT transfer of the fixed-U D13 j=9 unit covers

This package extends the signed-window certificate at immutable
[#3016, 1a43c693](https://github.com/Samsen879/a303656/commit/1a43c693f52966548e453250017e3fd3d3be2db7).
Its scope is the 74 previously pinned low-s signed keys with receiver
tag 1694572635. The verifier reads the completed (1,17) handoff and
checks the recorded covers. It runs no native product engine and
visits no individual factor addresses.

| Disposition | Count |
|---|---:|
| Previously sealed by #3016 | 1 |
| Empty in the original signed projection | 5 |
| Excluded by cross-key cover transfer | 14 |
| Open after this transfer | 54 |

Seven new keys close via block 31 alone. The other seven close using
the block-30 and block-33 covers. Among the open keys, 43 have fewer
projected addresses. The transfer removes 74,837,153,510,987 projected
addresses from the 68 previously nonempty, unsealed keys. These counts
refer to necessary projection addresses.

`scope.json` gives every key's before and after counts, original allocation
labels, remaining orientations and their geometric control where present.
A removed orientation is recorded with the blocks that exclude it on
one or more bands. When a label occurs in both the removed and surviving
lists, the exclusion only applies on its recorded CRT bands. Whole-key
closure requires the surviving count to vanish on every band.

## Replay

Collect the ten immutable public files in [INPUTS.md](INPUTS.md) into a
separate flat directory using the specified names. The package itself
contains the transfer source, output and documentation. Python 3.11+
with its standard library. Paths and all input bytes are checked.

```sh
sha256sum -c SHA256SUMS
python3 -B replay.py --inputs /path/to/public-inputs | cmp scope.json -
```

The same command checks all 74 keys and the fixed controls. In particular:

- **(6529,1)** has 4,204,474,310,867 original projected addresses and zero
  after transfer. The two allocations containing block 30 are caught
  in its complete hull. In the other two, block 33 has a partner of
  order divisible by 17 and all active mod-17 states select its covered
  lanes.
- **(55777,1)** is a required open control. It retains exactly
  246,078,247,088 of 492,156,494,172 projected addresses, with
  (u) mod 17 in `{7,8,9,10}). Those residues are outside the old
  block-33 lane cover. Its reported in-height point is a projection
  control.
- **(1,1)** is a separate phase-transplant control. Its block-31
  class is (4) mod 9 and (1) mod 32, so the old block-31 class
  does not carry over. This replay leaves its projected count unchanged.
- **(633313,17)** retains the block-31 singleton and block-31 pair.
  The singleton occupies one necessary signed AP of 387,009,786
  addresses. The paired result is the four exact smaller-factor
  classes in [PROOF.md](PROOF.md). These are different coordinates.
  The two counts do not add.

Higher-(s) sectors, other (j=9) factor families, and the general
D13 problem are outside this certificate.

## Optional singleton shortcut

The block-31 singleton at (633313,17) admits the separate congruence
refinement in `singleton.py`. The 11 gate gives 140,730,832 addresses.
Joining the 41 gate leaves **68,649,185 necessary singleton addresses**.
The result has the same exact signed height. The 7,447,280
smaller-factor addresses in the paired control refer to a different
coordinate and use the original paired proof.

For a singleton (u=a+Dn), the base denominator in the published
square gate uses (e/F=su). When (FsD) is invertible mod a gate
prime (p), its allowed residues (v mod p) give
(n=(v-sa)(sD)^{-1} mod p). This transfer is independent of the
old phase. For a genuine integer quotient, the local trace at a unit
denominator is (gN e^{-1}-13He mod p), which depends only on (e).
The 4 mod-11 classes and 20 mod-41 classes give 80 disjoint
classes mod 451. Two floor operations per class count their finite
interval intersections. The original divisibility and exact
square checks still apply.

```sh
python3 -B singleton.py --scope scope.json --route /path/to/public-inputs/signed-route.json | cmp singleton.json -
```
