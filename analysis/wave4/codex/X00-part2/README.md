# X00 · Fibrekit Part 2

## Build and use

From the repository root, run `make -C analysis/wave4/codex/X00-part2`. The default build directory is `/tmp/x00p2-build`. Override it with `BUILD=/absolute/path`.

| Entry point | Inputs and output |
| --- | --- |
| `x00p2_periods X [LOW]` | Inclusive `[LOW,X]` with `X ≤ 10^9`. Streams the Part 1 TSV header and sorted inert-prime rows. `LOW` defaults to 7. Each shard has its own header. |
| `x00p2_direct P C1 C2` | Inert prime `P ≤ 10^6` and two class bits. Prints integer counts in target order `0,...,P−1`. |
| `python3 -ISB analysis/wave4/tools/x00p2_fft.py P C` | Exact FFT counts in the same format. Class `C` is one of `00,01,10,11`. |
| `python3 -ISB analysis/wave4/tools/x00p2_cnf.py C P ... --map targets.json > instance.cnf` | Full native ACP DIMACS. The optional JSON map associates each prime and attainable target with a decision variable. |
| `python3 -ISB analysis/wave4/tools/x00p2_verify_cover.py C certificate.json` | Independently checks a JSON object with `T` (the prime pool) and `chosen` (a list of `[p,z]` pairs). Success prints the verified torus shape. Failure reports the first uncovered cell or invalid input. |

The period kernel sieves 65,536 candidates of the form `4k+3` per segment. It uses the same base primes to strip every factor of each surviving `m=(p−1)/2`. Any leftover factor is prime because all primes up to the segment's square-root bound for `m` were tried. For each factor `q`, it strips `q` from either order as long as the reduced exponent still gives 1 modulo `p`. The surviving valuations determine `top` and `top_pp`. The permanent buffers and base-prime array occupy 1,505,036 bytes on the measured build, plus the base sieve's temporary stack array and C runtime. All modular products fit in unsigned 64 bits.

The C count kernel scans the smaller coset for each target-orbit representative. The common subgroup of order `d=gcd(h3,h5)` multiplies each coset bijectively, so counts are constant along its target orbits. Zero is a separate orbit. The kernel uses `O(p)` storage and `O(p + (1+(p−1)/d) min(h3,h5))` work, including output. It obtains periods by modular cycling.

### Exact FFT

The FFT is a radix-two number-theoretic transform over the prime field of order `998244353 = 119·2^23+1`, with primitive root 3. Zero padding to the next power of two at least `2p−1` yields linear convolution of the two coset indicators, and folding coefficients at indices `z+p` gives cyclic counts. Every linear and folded coefficient is at most `min(h3,h5) ≤ (p−1)/2 < 998244353`. Thus each residue recovers its unique integer count. The implementation uses integer arithmetic throughout. Time is `O(p log p)`, with `O(p)` storage. Full-vector tests cover all four classes at every inert prime through 2000.

### CNF and independent verifier

The encoder allocates a decision variable for each attainable `(p,z)`. A sequential at-most-one counter per prime permits abstention. A group of size two uses its single binary clause after eliminating the prefix variable. A group of size one requires no counter. The encoder streams one clause per torus cell with one target literal per prime. An empty pool produces an empty clause. Clause generation defaults to 1,000,000 cells and 10,000,000 local cells and cover incidences, configurable with `--max-cells` and `--max-literals`.

The verifier has no imports from the encoder, FFT, or frozen toolkit. It checks prime admission and uniqueness, derives the orders by modular cycles, then evaluates the original congruences at every native torus cell. Its default limit is 5,000,000 cells. For the historical X4 fixtures it verifies the full quotient of the chosen primes and confirms that all their periods divide the declared ambient period. This gives coverage of the declared torus by periodicity. The X4 replay preserves both its fixed axes and its calibration policies, including 2 under `all`. Native ACP uses only inert primes greater than 3.

## Historical replay and separate certificates

The original fixture is `analysis/wave3/X4` at `3403ac0d9853719195b6b9cd302eb435fedba40f`. The Part 2 replay matches all 58 recorded verdicts, allowed-prime counts, ambient cell counts, both CNF dimension records, and every local maximum and rational density for the 28 excluded instances. It solves the two line controls with CaDiCaL and independently checks their witnesses. It also checks the 32 frozen witnesses, which include the two pinned source controls. Like X4, it handles the 28 constant-fibre covers and 28 strict fibre-density exclusions by exact presolve. The replay builds CNFs only for the two line controls. The separate frozen verifier independently rechecks the historical census, 32 witnesses, and 28 exact bounds. See [the replay log](x4-results.jsonl).

PR #3817 at `52b47a0e8cd369716cb5ee2d290e2f1c071312e6` contains three further certificates `a_630`, `a_6930`, and `b_h3_3465`. Its pinned replay rebuilt and audited the original and symmetry-reduced encodings, checked their hashes and verified all three DRAT and LRAT proofs. The empty-proof adverse control failed verification as expected. These three finite results are additional to the original 58 and concern different one-dimensional models. See [the separate proof log](x04-proof-checks.txt).

### Reproduce

Install the pinned SAT wheel in a temporary directory. The native build and FFT checks require only a C compiler, Make and the Python standard library.

~~~sh
deps=$(mktemp -d)
python3 -m pip install --only-binary=:all: --target "$deps" \
  'python-sat==1.9.dev25' 'six==1.17.0'
PYTHONPATH="$deps" bash analysis/wave4/codex/X00-part2/replay.sh
~~~

For the separate PR #3817 replay, fetch `refs/pull/3817/head` if the pinned object is absent. Build `drat-trim` and `lrat-check` from the GitHub repository `marijnheule/drat-trim` at `2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, using `cc -std=gnu99 -O2 drat-trim.c -o drat-trim` and `cc -std=gnu99 -DLONGTYPE -O2 lrat-check.c -o lrat-check`. Then run the separate proof replay.

~~~sh
bash analysis/wave4/codex/X00-part2/replay_x04.sh /path/to/drat-trim /path/to/lrat-check
~~~

The original seed checksums and the untouched Part 1 suite are also verified independently of the new replay.

## Staging estimate for X05

[Benchmark data](periods-benchmark.tsv) record three disjoint 10-million-integer shards, including the top of the supported range, with buffered TSV output to a temporary file on cloud overlay storage. The AMD EPYC 9V74 build used a single process and one thread. Measured rates span about 36.1–44.1 million input integers/s, 1.00–1.20 million emitted rows/s, and 50.2–57.5 decimal MB/s. Maximum observed child RSS was 9,472 KiB.

Scaling the mean shard to `X=10^9` estimates about 25.1 s and 1.34 GB of TSV. Scaling the slowest measured shard and the largest measured output separately gives 27.7 s and 1.39 GB. These are empirical projections for periods and TSV output alone. A planning allowance on the measured host is 60 s, 32 MiB RSS, and 2 GB for the TSV. Downstream aggregation, compression, and export costs are separate. The benchmark script reruns only the three fixed shards.

=== TASK CARD ===
Task: X00 · Fibrekit Part 2
Result (one sentence): Staged the segmented period and exact fibre kernels, ACP CNF generator and independent cover verifier, and reproduced the original X4 results.
Exact scope computed or checked: 39,321 period rows through 10^6 and 6,480 in the upper boundary shard; byte-identical Part 1 table through 10^7; 616 full FFT and C count vectors through 2000, plus large C controls; 58 historical X4 verdicts.
Certificates and independent checks: 32 historical witnesses and 28 exact exclusions; two regenerated SAT witnesses; sequential-counter and witness mutations; three separate pinned X04 DRAT/LRAT proofs and an empty-proof adverse control.
Mismatches / failures / UNKNOWN items: No arithmetic or verdict mismatch. Full production census through 10^9 was outside this run.
How to verify (one command): With the pinned SAT wheel on PYTHONPATH, run bash analysis/wave4/codex/X00-part2/replay.sh.
Cost (wall clock, peak memory): Kernel checks 36.31 s, 191,356 KiB; Part 2 X4 replay 0.41 s, 31,056 KiB; separate X04 proof replay 10.30 s, 118,272 KiB. Period shards each under 0.28 s, 9,472 KiB observed.
Out-of-scope leads (at most 3 lines): X05 production remains a separate run.
=== END CARD ===
