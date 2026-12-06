# Exact square-to-Pell and high-exponent bridge

This Lean 4.28.0 Std source delta starts from the literal integer equation
r²=15(s−4)(s−32). SOURCE_PINS.txt binds #3558, #3562 and #3563 to fixed
source files and the frozen main 21ca85cc4eb2058ea165ceedabeb60425532a54d.

## Integral normalization and descent

PellReduction3558 proves that 15 divides the signed root r, and that
with x=s−18 and z=r/15 the exact norm equation is x²−15z²=196.
The equivalence uses integer division only after divisibility is established.
At s≥32 the proof orients z to be nonnegative while retaining both signs
of r. The zero root occurs exactly at s=32 in this region. The separate
reflection s↦36−s gives the opposite orientation, and a square is
impossible for 4<s<32.

For x≥14 and z≥0, when x≤4z the exact inverse
(4x−15z,4z−x) stays in the cone, preserves the norm, and strictly decreases
z. It also handles equality x=4z. A terminal state has x>4z and lies
in 14≤x<56, 0≤z<14. A kernel-checked finite rectangle has exactly
the three canonical seeds (14,0), (16,2), (34,8). The resulting forward
orbit has unique seed and step count. This replaces the real-number
normalization argument in #3558 with an integer descent.

## Chart routing and exclusion

PellPhases3558 splits the forward index exactly into its two parity
classes and proves the shift recurrence S_(j+2)=62S_(j+1)−S_j−1080.
The six ordered starts are (32,452), (74,3434), (34,754), (112,5812),
(52,2032) and (274,15874). A checked mod-360 gate excludes the (74,3434)
phase for 3^a+5^b with a≥8 and b≥3. It routes the other phases to their
required a mod 4 and b parity.

HighBridge3558 adds small synchronized prefix checks at the fixed
#3562 moduli. The (32,452) odd-b route empties after 275 and 61. For
the two even-a charts, 275, 61 and 16 force b≡2 mod 60. For the two
odd-a charts, 275, 63, 16 and 41 force b≡2 or 22 mod 60. The reusable
project_b lemma allows projection only when the requested modulus divides
the final b modulus. A countercontrol drops modulus 16 from the (34,754)
route and the final b modulus is then 30, so it rejects projection mod 60.

The final declaration original_high_excluded universally excludes
r²=15(s−4)(s−32) for s=3^a+5^b, a≥8, b≥3, r an integer. It composes the
unbounded square-to-chart bridge with the four earlier finite exclusions.
The lower slices a≤7 or b≤2, the separate height scan and the original
representation conjecture are outside this bundle. The signed/boundary
controls include r=0 at 32, r=±30 at 34, the native roots at 52 and 754,
the forged root −31 at 34, and the boundary inverse (56,14)↦(14,0).

## Cold replay

With Lean 4.28.0 installed, the two independent modules replay with
`bash replay.sh`. To replay the full high-exponent theorem, pass the three
previous source archives in this order:

```sh
bash replay.sh A303656LeanSyncResidues3563.zip A303656LeanSyncEven3563.zip A303656LeanSyncRemaining3563.zip
```

An extracted source directory can replace an archive. The script verifies
all bytes and compiles from a fresh source directory. It compares the checked
axiom output, whose union is propext, Classical.choice and Quot.sound.
The exact Linux x86-64 Lean release commit is
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. Set LEAN_BIN to select
a specific installed binary.
