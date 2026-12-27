# R03 · X06 verification

The 381,701-byte attachment had SHA-256
`79e1c87c32b22957538aac8831d68b4ea8ffa38dcad7a1c03b1e7dc34f6eb39c`.
The archive audit checked 38 unique regular paths before writing. The
16 pre-existing entries, including the bundled references, dispatch
plan, dispatch manifest and prompts, matched the exact base
`32ed2395470ad4cf65fe8e19e0b98d7ddd9bf2b2` byte for byte. Only the
22 missing intake files were copied. All 15 originals, their intake
manifest, the six-entry dispatch manifest and the five valid cards
were preserved.

The attachment supplied evidence and proposed controls. The direct
R03 request set the execution scope and excluded held work. X06 read
the frozen protocol and runner instructions, inspected relevant author
source without executing it, and verified the S5 nested ZIP's 18
internal hashes. Only separately written checkers ran in the pinned
X06 sandbox, with no network, credentials or host mounts. Limits were
128 MiB, five CPU seconds, 20 wall seconds and 64 KiB per stream.
[Receipts](REPLAY.jsonl) record each exact command, source digest,
reviewer, image digest, UTC start, elapsed time, exit and streams.

| Scope | Independent bounded outcome | Open scope |
| --- | --- | --- |
| S1 D-INC witness | At 4051, orders 405 and 2025, same fixed target 6, both wide-coset types attain 2/125. Rebuilt the three double cells and the Haar second moment. Checked the 14-prime progression through 4051 and the 40 class/target-orbit representatives. | The stronger all-primes argument in the report is a pending candidate. The archived card retains its FINITE label. Other reported controls, including the p=1459 projection suite, were not rerun this round. |
| S1 algebraic certificates | Six exact order GCDs, 161 cyclotomic norm rows with 24 distinct magnitudes and screen (11,11), and the two 7×49 Sylvester determinants with gcd `2^26 * 5^13 * 7^144`. | These arithmetic checks do not constitute a referee decision on the reduction or its all-primes conclusion. |
| S2 D-ARITH order and entry | The three specified primes have the claimed exact orders; modular witnesses certify primality and the common zero target. Verified the three discrete-log pins and shortest relation radii 4,450 / 7,596 / 13,959,020 by exact modular floor sums. First entry scales are 45,991 / 132,861 / 87,538,746,639. | Other general entry reductions, generating-cofactor and tail arguments remain pending. |
| S2 bounded endpoints | Rebuilt 217 candidate pairs over 154 moduli, with three hits. Exact scales 741,504,677,411 and 12,005,313,824, and periodic upper-tail term 21529/27354695810095066140, matched. | Full coefficient, partition-asymptotic and other author sweeps were outside this bounded scope. The untruncated tail remains open. |
| S3 private covariance correction | Two fixed cases have equal conditional marginal means and different actual joints 193/2160900 and 223/2160900. Both conditional-product averages are 208/2160900. | Full D-CORR panel remains author evidence. |
| S3 whole bad-union cap correction | On the full lower product, the old union has mass 29/81 and conditional overlap 1/3. Actual joint 89/293625 exceeds Haar joint 1/3375 by factor 89/87, so the cap cannot use the zero label alone. | This is the scoped finite countercontrol and does not review the full global panel. |
| S4 removed-budget negative control | At p=86,093,443 and λ=2^31, the exact singleton remains in the remainder. Its mass 1/43046721 exceeds the removed-budget value 5/268435456. | General Z tail and the rest of the referee's replay suite remain open for X06. |
| S5 positive denominator and bounded minimality | For fixed labels (2,5,1) on (7,31,271), reconstructed support and checked positive denominators for n=2,10,1000, joint 1/[225(8n+1)] and ratio 8n+1. At δ=1/9 both marginals and the joint vanish. The bounded necessary-support scan over 30 primes, 166 configurations and 6,100 labels including zero leaves only (7,31,271). | The scan covers the three-prime natural-order setup through 271. Other claims, including larger families, smaller positive covariance comparisons, and all-history bounds, were not rerun. |

Two initial X06 assertions failed. One used the stricter zero short-radius
cutoff where the correct sufficient bound is at most one. The other
evaluated the S3 trace on a projected square rather than the full
lower product. Both exact original attempts remain in the log. Corrected
checks passed under the original limits. There were 11 successful
component checks and two recorded preliminary failures. No card-wide
independent replay is recorded.

S3 is the first scoped **ACCEPT WITH CORRECTIONS** on R02 S1. S4 is the
first scoped **ACCEPT** on R02 S2's removed-subfamily result. Both are
PENDING 1/2. S5 is red-team evidence with no vote. R03 S1 and S2 remain
pending. No A/S claim was accepted or promoted, no target status was
changed, and no external citation was independently verified here.
The held global extension and (N) remain open.

From the repository root:

```sh
d=analysis/wave4/rounds/R03/X06
python3 -I "$d/verify_receipts.py"
python3 -I "$d/audit_archives.py"
python3 -I "$d/run_checks.py" "$d/review.json" "$d" s3_union_corrected
python3 -I analysis/wave4/codex/X06/round_tools.py verify-seal analysis/wave4/rounds/R03
```

=== TASK CARD ===
Task: X06 · Round integration
Result (one sentence): R03 preserves the pinned intake and records bounded controls, first referee votes and an independently verifiable seal.
Exact scope computed or checked: 38 archive entries, 16 pinned comparisons, 22 intake files, 15 originals, five cards and 11 successful component checks.
Certificates and independent checks: 2/125 witness and finite order certificates, three top-3 entry witnesses, two D-CORR corrections, removed-budget countercontrol and the 7/31/271 support scan.
Mismatches / failures / UNKNOWN items: Two initial X06 assertions failed and corrected reruns passed. The all-primes proof, heavy panels and general tail remain unreplayed. Both R02 claims have one of two votes. S5 supplies no vote.
How to verify (one command): python3 -I analysis/wave4/rounds/R03/X06/verify_receipts.py
Cost (wall clock, peak memory): 3m03s through the last bounded run, including intake setup. Peak memory unmeasured. Sandbox caps were 128 MiB, five CPU seconds and 20 wall seconds.
Out-of-scope leads (at most 3 lines): Held global extension, general effective tail and (N) remain open.
=== END CARD ===
