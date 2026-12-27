# X05 · R1 staging

The scope is the registered HEAD-DATA target. See [SUMMARY.md](SUMMARY.md)
for the results and [stability.md](stability.md) for the cutoff gap.

## Provenance and replay

Base commit `52259f511eb1e1323778904c00b9b1cd2ab67e4b` on
`wave4/integration`.

| Pinned input | SHA-256 or Git blob |
| --- | --- |
| `analysis/wave4/codex/X00/periods_10000000.tsv` | SHA-256 `7c94c7a797a83574c09f9a090661590589db394baa9396d492583bee33eefc69` |
| `analysis/wave4/codex/X00/round_masses_10000000.tsv` | SHA-256 `8470d6fc3a5a90fa6555812525dc318326270d51eb4b29983a43c49a7c0b4083` |
| `analysis/acp_wave2_2026_11_16/source/acp_packet/certs/catalogue_B32768.json` | SHA-256 `43873dc15f9ca04d99c75f0851616d325a837de3535d93dbaf63fb09caec86a6` |
| `analysis/wave4/tools/fibrekit.py` | Git blob `bcba5e6aec8700fd8195ba85ee24e2e914dba92b` |

Install the pinned NumPy and gmpy2 versions in a Python 3 environment, then
run from the repository root. The existing ACP exact convolution expects a
little-endian host.

```sh
python3 -m pip install numpy==2.3.5 gmpy2==2.2.1
bash analysis/wave4/codex/X05/verify_x05.sh
```

`SHA256SUMS` covers the generated artifacts. X00's README gives the
separate full period-table replay command.

=== TASK CARD ===
Task: X05 · Round masses and head catalogues
Result (one sentence): R1 staging delivers the complete N=45045 head, four strict small-order lists and two 10^7 round-mass profiles for HEAD-DATA.
Exact scope computed or checked: All 332,397 inert primes through 10^7, exact four-class weights through 200,000, crude 1/H_p weights above, and exact head weights for 30 inert divisors of the N=45045 gcd.
Certificates and independent checks: Head gcd, factorization and orders; direct pair enumeration for all head weights and two mass rounds; ACP catalogue gcd and factorization; three malformed head controls; full X00 Part 1 replay and crude projection.
Mismatches / failures / UNKNOWN items: The 10^8 and 10^9 runs and cutoff stability require validated X00 Part 2; the 65536 catalogue extension requires a lane A A6 card.
How to verify (one command): bash analysis/wave4/codex/X05/verify_x05.sh
Cost (wall clock, peak memory): Stage 330.8 s, 423,160 KiB RSS. Independent data checker 30.5 s, 270,076 KiB. ACP product gcd replay 380.1 s, 1,454,232 KiB.
Out-of-scope leads (at most 3 lines): None.
=== END CARD ===
