**I certified a \(2^{32}\)-body interior-minus chamber of the frozen stock.** Two original integer targets in the chamber pass ordinary height, both heads, both Gaussian identities, and **both exact large rows**. One also passes all 42 inert checks. Neither passes the other five rows, so this chamber contains no seventh.

The chamber fixes \(v_2(a)=1\), puts both \(956353\) and \(5301533\) on the \(a\) side, and independently allocates the 32 frozen menu blocks with zero-based indices **44 through 75**. All other free-factor exponents are those of the literal #2058 anchor `1462114907`. The scope is the interior minus phases \(1\le k<22610\).

| Gate | Bodies remaining |
|---|---:|
| Literal chamber | 4,294,967,296 |
| Exact shifted address in the 999-word table | 8,734 |
| Common phase in the certified necessary height window | 9 |
| Original dyadic head | 3 |
| Exact ordinary height, using the matched plus word | 2 |
| Both exact large rows and all inert checks | 1 |
| All seven exact rows and all inert checks | 0 |

### What makes the count exact

The join builds \(2^{18}\) left records and \(2^{14}\) right records. Each keeps the additive quotient address, the two modular logarithms, and certified lower and upper bounds on the real logarithm. Every exact address match retrieves one plus word and a phase class modulo 646. The two modular logarithms recover that class. The interval bounds on \(\log_3(a/3^k)\) then give outward-rounded integer bounds on \(k\). Only the three candidates surviving the dyadic test require full integer reconstruction. The nine phase-window records have SHA-256 `8a2fcbf385a400c69850253d8901d77c489f3bd722f72746747adab62da90bd3`.

The full-domain bottleneck is precise for this representation. The free stock has \(3\cdot2^{72}\) bodies per fixed assignment of \(2,P,Q\). Balanced explicit half lists have 103,079,215,104 and 137,438,953,472 records. A dense table retaining the quotient and the common phase class has \(3924249792\cdot646=2,535,065,365,632\) cells before any real-height weights. A quotient-only occupancy count loses the phase that must intersect the height interval. These are costs of the explicit-half and dense-table approaches. They do not establish a lower bound for a different sparse algorithm.

### Literal integer controls

The masks below select the first 18 and last 14 free blocks, with the least significant bit selecting the first block of each half. Plus codes use the frozen plus29 mixed radix.

| Left mask | Right mask | Minus phase | Plus word | \(U\bmod2^{32}\) | Height floor, scale 10000 | Inert failures |
|---:|---:|---:|---:|---:|---:|---|
| `90406` | `6276` | `21833` | `440478515` | `576206235` | `19350` | None |
| `136898` | `11525` | `5470` | `427031480` | `3686512923` | `15562` | \((23,1)\) |

I independently reconstructed both and evaluated the literal integer differences by repeated division. Their valuation vectors at \(956353\) and \(5301533\) are respectively \((0,1,1,1,1,0,0)\) and \((1,1,0,1,0,0,1)\). At each of the other five row primes all seven valuations are zero. The first control's \(U\), encoded as lowercase hexadecimal, hashes to `b12d8cebb0a1c0a7f58381ff3ebfb9cfaa924ac118afe9ae5743b2477299fa6b`.



Extract the exact [#2140 N6 archive](https://github.com/Samsen879/a303656/pull/2140), check its archive and internal hashes, and run `python3 -B -u /absolute/path/to/verify.py` in its `n6` directory. Requires NumPy integer arrays. The replay regenerates the pinned 999-word support from #2170, then uses exact fixed-point log bracketing and modular phase; it additionally runs literal repeated divisions on the two reconstructed targets. Scope: this one 32-block chamber and ordinary-height interior phases only.
