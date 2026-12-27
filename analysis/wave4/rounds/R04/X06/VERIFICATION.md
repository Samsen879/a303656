# R04 · X06 verification

The 16,905,901-byte attachment matched SHA-256
`bfd09c4d22f1010fb996023c409da43edb3c3899b7286fab9a5c307043489de5`.
The audit checked 38 unique regular paths and an aggregate outer
uncompressed size of 17,206,256 bytes. The 16 comparison entries,
including references, prompts, dispatch plan and its manifest, matched
base `f9886034b7f5a0f8a2282a2d24aea95d4af0feec` byte for byte.
Only missing R04 intake paths were materialized. The five cards validated,
all six dispatch hashes passed, and all 15 originals matched the unchanged
intake manifest before the opaque evidence exclusion below.

## Opaque S4 evidence

The public branch contains 14 of the 15 originals. The fifteenth,
`S4-C-EQBASE/original/W4-R04-S4-verifiers.zip`, is preserved byte-exact
inside the supplied outer attachment and as a separate workspace copy.
It is **16,626,136 bytes**, SHA-256
`683984e18328fbf24188bfb15ef0a2e27b68402654fd6bb1f04d4483477ca453`.
The prescribed host privacy scanner recursively decompresses nested ZIP
members. Running it on this member would violate the opaque-evidence
constraint, and the member exceeds the documented runner's 4 MiB staging
limit. The member was therefore excluded before pre-push scanning. It was
hashed as opaque bytes and its contents were never opened. The untouched
intake manifest continues to list the member; the public round seal lists
the files actually present. `verify_custody.py` can verify the public
14 originals and the optional separate opaque ZIP against the same pins.

## Bounded replay

The attachment supplied mathematical inputs and reported checks. The
direct request set the execution scope. X06 inspected the relevant author
sources for the selected controls. All launches used separately written
checkers and the documented pinned X06 sandbox. Network, credentials and
host mounts were absent. Caps were 128 MiB, 5 CPU seconds, 20 wall seconds
and 64 KiB per output stream. [Per-check receipts](REPLAY.jsonl) record
reviewer, exact command, input hash, pinned image, UTC start, elapsed time,
exit status and streams.

| Scope | Reproduced | Open or blocked |
| --- | --- | --- |
| S1 D-INC | Direct native 4051 enumeration at fixed target 6: orders 405 and 2025, histogram 6360/198/3, threshold 2/125 attained in both wide-coset types. The six low three-power GCDs are (56,56), (56,56), (1064,1064). | The all-primes argument, large certificate suites and full referee proof are outside the independent replay. |
| S2 D-ARITH | Three prime/order pins, modular logs and cell certificates, depths 1/0/2 and strict entry-price endpoints 45,991 / 132,861 / 87,538,746,639. Exact arithmetic reproduced the scoped scales 741,504,677,411 and 12,005,313,824, the necessary bridge cells for k through 18, the k=18 threshold equality, the k=19 strict comparison, and the reported component sums below 1/3150 and 1/3500. | Both mixed G6 exact equality attempts exited 137 under the original caps. A smaller check verified scalar G6 = 13,431,978,358,904 and divisibility of both mixed pairs. Exact mixed equality, the full integral/analytic proof and general remainder stay open. |
| S3 D-ARITH rounding | At k=11 and λ=1, outward rational log bounds give integer radii 1 and 4, with cubed ratio 1/64. The real cubed ratio is strictly larger. The /512 rounded lower bound passes on this instance. | This finite control does not complete the correction recheck or referee the general radius argument. |
| S4 EQBASE | Rebuilt the four stride-collision rows, including their periods, units, unequal native pairs and common labels. They exclude step sizes below 315 for the specified property. On the same fixed 11-head table, a direct 144-unit scan leaves 54/0 survivors; the second slope has hit multiplicities 79/56/9. | No unsealing of the opaque verifier suite, million-combination scans, all-direction extrema, global EQBASE inference, or proof of archive provenance. |
| S5 D-CORR | Rebuilt the three original singleton fibres and the complete 81-state table, evaluating δ=1/18, 1/10, 111/1000, 1/9 and 1/2 for both named target triples. At δ=1/10 both have marginals 1/405 and 1/3645 and independent fresh-draw joint 1/18225. The shared fresh-draw joints are 1/3645 and zero respectively. At and above 1/9 both marginals and both joints vanish in the checked table. | Other referee controls and bounded minimality were not re-enumerated in R04. The finite calculations count as X06 checks only. |

S1, S3 and S5 supplied first votes on the corresponding exact R03 claims
only. R03 S1 received scoped ACCEPT, R03 S2 received ACCEPT WITH
CORRECTIONS with recheck pending, and R03 S5 received scoped ACCEPT.
Each remains at 1/2. R04 S2 remains Tier A 0/2, and R04 S4 remains
Tier B 0/1. No card-wide independent replay, acceptance, promotion or
target wording/status change is recorded. Existing owner holds remain.

From the repository root:

```sh
d=analysis/wave4/rounds/R04/X06
python3 -I "$d/verify_receipts.py"
python3 -I "$d/verify_custody.py"
python3 -I "$d/run_checks.py" "$d/review.json" "$d" s5_fresh
python3 -I analysis/wave4/codex/X06/round_tools.py verify-seal analysis/wave4/rounds/R04
```

=== TASK CARD ===
Task: X06 · Round integration
Result (one sentence): R04 records bounded exact controls, preserves original custody and first referee votes, and seals the public round.
Exact scope computed or checked: 38 outer entries, 16 pinned comparisons, five valid cards, 15 original hashes and nine successful component checks.
Certificates and independent checks: 4051 witness and low GCDs, three depth controls and bridge arithmetic, k=11 rounded radii, four stride collisions and 54/0 head, and full 81-state fresh-draw control.
Mismatches / failures / UNKNOWN items: Two mixed G6 attempts exited 137. Scalar G6 and both divisibilities passed. The opaque S4 ZIP is preserved separately. Heavy scopes remain unreplayed and the S3 correction is pending recheck.
How to verify (one command): python3 -I analysis/wave4/rounds/R04/X06/verify_receipts.py
Cost (wall clock, peak memory): 2m47s through the last bounded run, including intake. Peak memory unmeasured. Caps were 128 MiB, five CPU seconds and 20 wall seconds per run.
Out-of-scope leads (at most 3 lines): Held global work, the general remainder and (N) remain open.
=== END CARD ===
