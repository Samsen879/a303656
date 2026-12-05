# K00 — Bootstrap the consolidation branch (root step)

Run by root once, before any other task. It can be a Codex task or done by hand.

## Goal

Create `consolidation/integration` with the frozen seed, check it, and tag it `consolidation-seed`.

## Steps

1. `git checkout -b consolidation/integration 21ca85cc4eb2058ea165ceedabeb60425532a54d`
2. Copy this whole package into `analysis/consolidation/_seed/` unchanged (README.md, manifest.json, SHA256SUMS, codex/, prompts/, schema/, seed/, tools/).
3. Check it:
   ```bash
   cd analysis/consolidation/_seed && sha256sum -c SHA256SUMS && cd -
   bash analysis/consolidation/_seed/tools/tests/selftest.sh
   python3 scripts/verify_public_repository.py
   ```
   All three must pass. If `SHA256SUMS` fails, stop and report; do not regenerate the seed.
4. Commit with the message `consolidation: frozen seed for the PR ledger (3,734 PRs, 40 batches)`, push the branch, then
   `git tag consolidation-seed && git push origin consolidation-seed`.
5. Do not open a PR to `main`.

## Acceptance

- The branch and the tag exist on GitHub and point to the same commit.
- The three checks above passed; paste their last lines into the root log.
