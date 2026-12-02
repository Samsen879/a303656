# Degree-32768 block-30 calibration and four-tile prefix

This package covers only the original D-13 qp3 j=9 (1,17) smaller-factor
allocation in block 30. The tightened full progression is
p(i) = 296728551649 + 5472 i for 0 <= i < 68287915804.
The original signed interval, cofactor constraints, aligned projection
and stock pins are inherited from the tighter-bound certificate.
The authenticated carry-in is [0,268435456), with gcd 1.

## Memory admission

The independent memory-only test uses the same GMP library and performs
each of the 30 packed multiplication shapes of the degree-32768
algorithm on dense synthetic limbs. It evaluates no progression
terms. The largest product has 2818091 64-bit words, and the probe
measured 162412 KiB peak virtual memory and 146352 KiB peak RSS.

The admission model charges the full measured probe VmPeak, which
includes GMP multiplication scratch and packed buffers. It adds at
most 5*d+32 live coefficient slots for the two shift paths. Each slot
is charged 16 bytes for the GMP object, four rounded modulus limb
arrays and 64 bytes of allocation overhead. The model further adds
one full packed product and a 48 MiB reserve for remaining allocator,
framework and scheduling variance.

| Admission item | Bytes |
|---|---:|
| Dense packed-shape VmPeak, including GMP temporaries | 166309888 |
| Padded live coefficient objects | 133719552 |
| Extra largest packed buffer | 22544728 |
| Additional reserve | 50331648 |
| Total conservative prediction | 372905816 |
| Hard address-space limit | 402653184 |

This is a conservative measured admission estimate. The unchanged
per-process 384 MiB limit enforced the actual ceiling. Continuation
was conditional on the calibrated tile passing its scalar seams and
retile, staying below 300 MiB observed RSS and 45 seconds per tile,
and preserving at least the greater of 45 seconds and triple the
observed tile time plus another 30 seconds in the shared outer
lease. All numeric products ran serially inside one overall
900-second guard including the preflight memory probe.

## Exact results

All four admitted degree-32768 tiles returned gcd 1. Each used four
complete disjoint index classes modulo 4 at degree 16384, giving
exactly the same modular product. Every evaluation also checked its
first and last group by independent scalar multiplication. The
four-class decomposition uses the same exact interpolation engine.

| Tile | Half-open indices | Inclusive factor endpoints |
|---|---|---|
| 0 | [268435456,1342177280) | 1765607366881 to 7641122622337 |
| 1 | [1342177280,2415919104) | 7641122627809 to 13516637883265 |
| 2 | [2415919104,3489660928) | 13516637888737 to 19392153144193 |
| 3 | [3489660928,4563402752) | 19392153149665 to 25267668405121 |

The calibration primary took 3.831 seconds and the calibration tile
including retiles and verification took 9.981 seconds. All twenty
numeric engine calls took 35.550 seconds in total, with 37.452 total
elapsed tile seconds. Peak engine RSS was 190932 KiB.

The authenticated union is [0,4563402752) with covered gcd 1. Dropping
actual tile 1 opens exactly [1342177280,2415919104) in addition to the
original remaining [4563402752,68287915804). Both folds give null for
the branch gcd. Blocks 30 and 33 and the signed window remain open.
There was no degree-16384 fallback tile, no block-31 product replay,
and no block-33 or native clip scan.

- Full fold SHA-256
  ab6f2a7a7a35b47d0335751fef7f22f253c17e3347129d784591a2b53ac272d0
- Omission fold SHA-256
  9211fff1b1d83f989d482ea5bcbf6cc43770ddf7a18b26ceb67b95b8c2fd1df8

See REPLAY.md for exact source, receipt and memory-control commands.
