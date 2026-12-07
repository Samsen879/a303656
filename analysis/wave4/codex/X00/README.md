# X00 · Fibrekit Part 1

The CLI and definitions are documented in [TOOLKIT.md](../../tools/TOOLKIT.md).

- `periods_10000000.tsv` contains 332,397 rows in increasing prime order, with columns `p h3 h5 top top_pp H`.
- `round_masses_10000000.tsv` gives the exact aggregates as reduced fractions for each round `q = top`. Its columns are `top n M_w M_m`, where `n` is the prime count, `M_w = Σ 1/H` and `M_m = Σ 1/p` over the primes in the round. The overall totals, heads and tail second moments are represented exactly by the sums `Σ_q M(q)`, `Σ_{q≤L} M(q)` and `Σ_{q>L} M(q)^2` of these fractions. The weight used here is the dossier upper bound `1/H`.
- `reproduce.py` verifies every frozen JSON field at its recorded precision. It uses exact round masses, exact squaring and directed integer bounds in units of `10^-24` for sums, and checks that both endpoints round to the same value. The reported totals at seed precision are `total_w=2.6982` and `total_m=1.1049`.

From the repository root, reproduce the tests and both tables with one command:

```sh
bash -ec '
x00=analysis/wave4/codex/X00
tmp=$(mktemp -d)
trap '\''rm -rf "$tmp"'\'' EXIT
python3 -ISB analysis/wave4/tools/test_fibrekit.py
python3 -ISB "$x00/test_part1.py"
python3 -ISB analysis/wave4/tools/fk_batch.py 10000000 --output-dir "$tmp"
cmp "$x00/periods_10000000.tsv" "$tmp/periods_10000000.tsv"
cmp "$x00/round_masses_10000000.tsv" "$tmp/round_masses_10000000.tsv"
python3 -ISB "$x00/reproduce.py" --directory "$tmp"
'
```

Measured on Python 3.12.14 in Codex Cloud, the batch took 5.39 s and 74,044 KiB peak RSS. Frozen census comparison took 2.56 s and 54,984 KiB peak RSS. The frozen suite took 70.38 s and 22,408 KiB peak RSS. The working copies match the frozen tools byte for byte, and the full seed manifest verifies.

=== TASK CARD ===
Task: X00 · Fibrekit Part 1  
Result (one sentence): The five-command CLI and exact period census through 10^7 reproduce the frozen crude round-mass JSON.  
Exact scope computed or checked: All 332,397 inert primes through 10^7, their periods and round masses, plus every frozen crude census field at recorded precision.  
Certificates and independent checks: Frozen fibrekit suite, 4,807 reference period rows through 10^5, direct congruence enumeration on the CLI cover control, and full table replay.  
Mismatches / failures / UNKNOWN items: None in the completed checks.  
How to verify (one command): Run the shell block above from the repository root.  
Cost (wall clock, peak memory): Batch 5.39 s, 74,044 KiB. Census comparison 2.56 s, 54,984 KiB. Frozen suite 70.38 s, 22,408 KiB.  
Out-of-scope leads (at most 3 lines): Part 2 and R1 remain outside this card.  
=== END CARD ===
