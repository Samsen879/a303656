# Synchronized refinement for the even chart (274,15874)

This source delta transfers the #3568 Lean Std kernel to the distinct even
chart (274,15874) from #3563. The frozen main is
21ca85cc4eb2058ea165ceedabeb60425532a54d. SOURCE_PINS.txt pins both drafts and
the exact imported modules. DEPENDENCIES.sha256 validates their bytes before
compilation.

## Parameterized adapter

ChartAdapter.Mask takes two positive moduli and a list of synchronized pairs
in absolute exponent coordinates. Mask.initial translates them to (a−8,b−3)
and attaches the unconstrained initial shift modulus 1. The two residue
translations are inverse modulo the positive moduli. For a canonical mask,
initial_exact proves exact membership in both directions. Every full-state
period certificate names the ordered seed (S₀,S₁). The imported arithmetic
checks that the whole pair returns, with S₍ⱼ₊₂₎=62S₍ⱼ₊₁₎−Sⱼ−1080. The
power base and tail offsets remain those of #3563 (3,8) and (5,3).

Given the initial exponent mask, the two-coordinate state and the finite
list of moduli and period witnesses, excludes combines validity of the
periods with an empty final trace. It rules out a,b,j satisfying a≥8, b≥3,
the supplied mask and the exact integer equation 3^a+5^b=Sⱼ. A trace row
is a necessary residue condition. The original reduction from the square
test to this chart, other charts, and the low-exponent cases are external.

## Exact native controls

The native mask is a≡2 mod 4, b≡2 mod 60. All sixteen layers use the #3563
panel. The counts are 2,2,2,2,2,2,2,1,1,1,1,1,1,2,1,0. At modulus 37 the
ledger splits again into two rows. After modulus 151 only the published
absolute row (6,2,526678) remains, with moduli (831600,831600,526680).
The terminal modulus 125 removes it. Omitting that layer fails the
empty-ledger requirement.

The period mutation changes 19 to 9 at modulus 37. The first shift
coordinate returns to 15, while the full pair changes from (15,1) to
(15,34). The finite checker rejects the forged witness.

## Cold replay

From the extracted delta, with Lean 4.28.0 installed:

```sh
bash replay.sh /path/to/A303656LeanSyncResidues3563.zip
```

An extracted #3568 source directory containing SyncResidues.lean and
Chart3563.lean works in place of the ZIP. The script verifies the two
dependency files against the published #3568 manifest. It cold-builds
both imported modules and the two new ones in an isolated temp directory.
The new declaration-level axiom log must match byte for byte. The finite
checks use kernel decide. The exact Linux x86-64 release commit is
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. The audit lists at most propext,
Classical.choice and Quot.sound.
