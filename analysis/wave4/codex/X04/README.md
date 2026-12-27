# X04 · UNK3

The three original finite instances are independently certified UNSAT. See
[results.md](results.md) for the exact scope, source pins, and the proof of
the symmetry reduction. [generated.sha256](generated.sha256) records the
plain and CRT CNFs and raw DRAT proof hashes.

## Replay

Build the pinned checker from
[drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985):

```bash
cc -D_GNU_SOURCE -std=c99 -O2 -o drat-trim drat-trim.c
cc -D_GNU_SOURCE -std=c99 -DLONGTYPE -O2 -o lrat-check lrat-check.c
```

From the repository root, with both source pins present in Git history:

```bash
bash analysis/wave4/codex/X04/verify.sh /path/to/drat-trim /path/to/lrat-check
```

To rerun the original CP-SAT cases in an environment installed with the
pinned X2 `requirements-c3.txt`, extract the producer packet to a scratch
directory. Invoke `original.py PACKET OUT ID` for each ID in `instances/`.
The script emits and solves the original CP-SAT model, and writes its
ordered inventory and proto hash to `OUT`. Compare those JSON files with the
committed copies. The three original limits are 60, 60, and 120 seconds.

```text
=== TASK CARD ===
Task: X04 · The three UNKNOWN finite instances (UNK3)
Result (one sentence): The three reconstructed CP-SAT encodings replayed as UNKNOWN at their original quick limits and are all independently certified UNSAT.
Exact scope computed or checked: Base-2 N=630 and N=6930 with the pinned toy inert-prime filter; alpha-line N=3465 over the pinned weights catalogue.
Certificates and independent checks: Three CaDiCaL DRAT proofs checked by drat-trim and lrat-check; separate checks of source inventories, original CNF clauses, CRT symmetry clauses and digit permutations; positive and adverse controls.
Mismatches / failures / UNKNOWN items: Original CP-SAT and translation-only CaDiCaL attempts timed out. The first CRT encoder mismatch was corrected and its outputs replaced. Formal referee review of the symmetry argument remains pending.
How to verify (one command): bash analysis/wave4/codex/X04/verify.sh /path/to/drat-trim /path/to/lrat-check
Cost (wall clock, peak memory): Original replays at most 122 s each. Final proof search at most 9 s per run, peak 310,124 KiB. Per-run telemetry in logs.
Out-of-scope leads (at most 3 lines): None pursued.
=== END CARD ===
```
