# Wave 4 · Codex common rules

These apply to every X-card.

1. **Branch and paths.**
   - Work on a branch `wave4/X0n-<short>` cut from `wave4/integration`.
   - Write only under `analysis/wave4/` (code in `analysis/wave4/tools/` or
     `analysis/wave4/codex/X0n/`, outputs in `analysis/wave4/codex/X0n/`).
   - Never touch `STATUS.md`, `README.md`, `docs/`, `.github/`, `scripts/` or
     `main`.
2. **Definitions.**
   - Import `analysis/wave4/tools/fibrekit.py`, or reproduce its results on
     `test_fibrekit.py` before using your own implementation.
   - Report any disagreement with fibrekit at once; do not silently "fix" a
     definition.
3. **Languages.**
   - Python 3 (standard library, plus numpy if needed).
   - C, C++ or Rust for heavy loops, with a one-command build
     (`make` or `cargo build --release`) and a Python cross-check on small
     inputs.
   - SAT: CaDiCaL or Kissat, with DRAT/LRAT proofs checked by `drat-trim` or
     `cake_lpr`.
   - Big integers: GMP / gmpy2; factorization: gmp-ecm.
   - Pin versions in `tool_versions.json`.
4. **Exactness.**
   - Every published number is exact (integers or Fractions), or carries
     directed-rounding bounds.
   - Floating point is allowed only for exploration, and must be labelled.
5. **Independent verification.**
   - Every certificate (cover or non-cover) gets a second checker written
     separately, sharing no code with the search.
   - Record both outputs.
6. **Budgets and checkpoints.**
   - State an estimate before any run longer than 30 minutes.
   - Checkpoint at least hourly.
   - Stop and report if a run exceeds twice its estimate, or 24 hours (kill
     rule K5).
7. **Commits.**
   - Identity: GitHub noreply only.
   - Before pushing, run the repo checks listed in `04_ROUND_PROTOCOL.md` §11.
   - No force-push.
8. **Network.** Only package registries and GitHub. Do not fetch other sites;
   ask the owner to attach missing files.
9. **Task card.** End every PR description, and `analysis/wave4/codex/X0n/README.md`,
   with:

```
=== TASK CARD ===
Task: X0n · <title>
Result (one sentence):
Exact scope computed or checked:
Certificates and independent checks:
Mismatches / failures / UNKNOWN items:
How to verify (one command):
Cost (wall clock, peak memory):
Out-of-scope leads (at most 3 lines):
=== END CARD ===
```
