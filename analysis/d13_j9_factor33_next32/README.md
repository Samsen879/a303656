# Block-33 continuation from the exact round24 fold

This checkpoint starts at lane 3, index 201326592. The immediate
cumulative predecessor fold is
cfb82443ccc8a6cff36ded2214c84b13a4ef014d678ee4606a51ce7423cba571,
with 2080374784 covered and 8631454279 remaining. The rotated,
unchanged lane order is 3, 14, 2, 13, 12, 5, 4, 15.

All 32 degree-8192 tiles sealed with gcd 1, for four new disjoint
tiles per lane. Each primary modular product matched its four
degree-4096 interleaved retiles. Direct scalar multiplication
verified both endpoint groups of every primary and every retile.
The checkpoint adapter reuses the pinned round24 arithmetic and
lease functions without editing that source.

The 160 engine invocations used 244.806 seconds of engine time
and 255.958 elapsed tile seconds including verification. Peak
engine RSS was 141276 KiB. The batch was serial under the unchanged
900-second overall guard and the hard 384 MiB per-engine cap.
No nonunit, memory, guard or failed exact-check stop occurred.

## Sealed intervals and next cursor

The indices below are half-open and relative to the individual
CRT lane. The tile receipts also record the literal factor
endpoints and exact stride.

| x mod 17 | New sealed interval | Cumulative coverage | Remaining gap |
|---:|---|---|---|
| 2 | [335544320,603979776) | [0,603979776) | [603979776,1338978633) |
| 13 | [268435456,536870912) | [0,536870912) | [536870912,1338978633) |
| 12 | [268435456,536870912) | [0,536870912) | [536870912,1338978633) |
| 5 | [268435456,536870912) | [0,536870912) | [536870912,1338978633) |
| 4 | [268435456,536870912) | [0,536870912) | [536870912,1338978633) |
| 15 | [268435456,536870912) | [0,536870912) | [536870912,1338978633) |
| 3 | [201326592,469762048) | [0,469762048) | [469762048,1338978633) |
| 14 | [201326592,469762048) | [0,469762048) | [469762048,1338978632) |

The union adds 2147483648 addresses and reaches 4227858432 covered
with gcd 1. There are 6483970631 addresses remaining. The next
cursor is lane 3, index 469762048, round-robin slot 6. The
whole-branch gcd is null and the signed window remains open.

Omitting actual tile 00 reopens exactly lane 3 [201326592,268435456).
The other seven ledgers are unchanged. A duplicate receipt and
a changed scalar seam both reject. The accepted 17-tile resume
prefix answers with its exact next cursor. A cloned spool with
that same real prefix and an already expired deadline stops at
the cursor with no engine call and no lease renewal. The actual
completed-spool resume also performed no engine calls and left
the original lease unchanged.

- Schedule SHA-256
  ec0f5e368edae90c1888418ce0152cee925018458ec58929785a776f02340de9
- Full fold SHA-256
  0b8d7c53ffbc025756c1ecde0c1657e328bf4f19662b4c934b1cafac6b732443
- Omission fold SHA-256
  6441ee01148d8e904b8347a3efa91af55cc951014489680b164cc34201cb5d39
- Controls SHA-256
  bb7e5d9c9fd8c6d502303586b4b3ec5405567a718afd20f14c7c7422718adcaa
- Covered numeric product SHA-256
  87c57eaaea1e1b53526e1e279e4722726fe6258fd8816c40c4e57ee7c28b0b01

See DEPENDENCIES.md and REPLAY.md. This is a compact plain-text
delta. No original raw archive, private spool, binary or earlier
round24 receipt is bundled.
