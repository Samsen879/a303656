# Seed summary

Frozen input for the consolidation ledger. Built on 2026-12-05 from a full clone of the repository with every PR head
(`refs/pr/*`, plus #1389, #2380 and #2815 fetched by SHA) and a REST snapshot of all PRs taken at 2026-12-05 11:06 UTC.

## Contents

| file | content |
|---|---|
| `ledger_seed.jsonl.xz` | one row per PR: the read-only seed fields of the ledger, `seed_route`, `seed_method`, `batch_id` |
| `digests.jsonl.xz` | one digest per PR: metadata, changed-path summary, PR body (first 600 characters), main document lines 1–60 (at most 4,000 characters), up to 30 claim-marker lines (`path:line: text`, verbatim), direct `#N` references |
| `batches.json` | the 40 batches of pass 1 |

## Snapshot

- PRs: 3734 (numbers 1–3737 except #1, #2 and #4, which are not PRs)
- open draft 3664, open ready 3, merged 66, closed unmerged 1
- base branches: `main` for 3,717 PRs, `wave3/integration` for 17
- `main` @ `21ca85cc4eb2058ea165ceedabeb60425532a54d`; `wave3/integration` @ `b8c83cdd85da440eb3ee5064b83f94a16f4ab3fa`

## How it was built

```bash
git fetch origin '+refs/pull/*/head:refs/pr/*'       # plus the three heads missing from the advertisement, by SHA
for p in $(seq 1 38); do gh api "repos/Samsen879/a303656/pulls?state=all&per_page=100&page=$p&sort=created&direction=asc" > pulls_p$p.json; done
python3 tools/pr_paths.py --repo <clone> --pulls 'pulls_p*.json' --out pr_paths.json
python3 tools/build_seed.py --repo <clone> --pulls 'pulls_p*.json' --paths pr_paths.json --taxonomy schema/route_taxonomy.json --out seed/
xz -9 seed/digests.jsonl seed/ledger_seed.jsonl
```

Changed paths come from `git diff --no-renames <merge-base(base.sha, head.sha)> <head.sha>` with the REST `base.sha`, as in wave 3 X1.

## Seed routes (heuristic, for batching only)

| seed_route | PRs |
|---|---|
| NATIVE_MISC | 662 |
| TRANSFER_DENSITY | 409 |
| H91 | 393 |
| D13 | 378 |
| PELL_JR | 303 |
| OTHER | 260 |
| RANK7 | 239 |
| PADIC_LIFTS | 187 |
| LEAN | 185 |
| BOOLEAN_SIEVE | 159 |
| GAP24 | 139 |
| META | 132 |
| ALGEBRAIC | 105 |
| CLASS8_Q4 | 63 |
| N_SERIES | 37 |
| LOCAL_POSITIVITY | 33 |
| WAVE3 | 18 |
| TOOLING | 17 |
| EARLY_PHASES | 10 |
| POINTWISE | 5 |

`seed_method`: pattern 3446, propagated from direct references 28, none 260.

Wave 3 X1 (#3721) showed that citation closure does not isolate a small spine (closures of 3,713 PRs), so the seed
does not rely on citations; the ledger classifies each PR from its own text.

## Batches

| batch | PRs | routes | first PR | last PR |
|---|---|---|---|---|
| B01 | 18 | WAVE3 | #3719 | #3736 |
| B02 | 132 | META | #3 | #3737 |
| B03 | 93 | LEAN | #2239 | #2950 |
| B04 | 92 | LEAN | #2960 | #3715 |
| B05 | 33 | LOCAL_POSITIVITY | #158 | #2949 |
| B06 | 59 | TRANSFER_DENSITY | #63 | #501 |
| B07 | 59 | TRANSFER_DENSITY | #568 | #1548 |
| B08 | 59 | TRANSFER_DENSITY | #1554 | #2022 |
| B09 | 59 | TRANSFER_DENSITY | #2031 | #2263 |
| B10 | 59 | TRANSFER_DENSITY | #2267 | #2556 |
| B11 | 59 | TRANSFER_DENSITY | #2565 | #2885 |
| B12 | 55 | TRANSFER_DENSITY | #2889 | #3701 |
| B13 | 101 | PELL_JR | #213 | #889 |
| B14 | 101 | PELL_JR | #891 | #1648 |
| B15 | 101 | PELL_JR | #1758 | #3714 |
| B16 | 131 | H91 | #189 | #1955 |
| B17 | 131 | H91 | #1959 | #2626 |
| B18 | 131 | H91 | #2639 | #3549 |
| B19 | 126 | D13 | #1672 | #2838 |
| B20 | 126 | D13 | #2841 | #3236 |
| B21 | 126 | D13 | #3238 | #3716 |
| B22 | 70 | GAP24 | #2303 | #3362 |
| B23 | 69 | GAP24 | #3366 | #3717 |
| B24 | 120 | RANK7 | #174 | #1577 |
| B25 | 119 | RANK7 | #1581 | #2381 |
| B26 | 94 | PADIC_LIFTS | #150 | #648 |
| B27 | 93 | PADIC_LIFTS | #652 | #3260 |
| B28 | 80 | BOOLEAN_SIEVE | #266 | #890 |
| B29 | 79 | BOOLEAN_SIEVE | #894 | #2552 |
| B30 | 63 | CLASS8_Q4 | #2414 | #2985 |
| B31 | 105 | ALGEBRAIC | #117 | #3526 |
| B32 | 111 | NATIVE_MISC | #73 | #341 |
| B33 | 111 | NATIVE_MISC | #342 | #847 |
| B34 | 111 | NATIVE_MISC | #852 | #1202 |
| B35 | 111 | NATIVE_MISC | #1204 | #1640 |
| B36 | 111 | NATIVE_MISC | #1644 | #2080 |
| B37 | 107 | NATIVE_MISC | #2090 | #3521 |
| B38 | 130 | OTHER | #47 | #535 |
| B39 | 130 | OTHER | #538 | #3499 |
| B40 | 69 | EARLY_PHASES, N_SERIES, POINTWISE, TOOLING | #10 | #3491 |

Focus routes (WAVE3, LOCAL_POSITIVITY, TRANSFER_DENSITY) use batches of about 60 PRs; other routes about 120.
Inside a batch PRs are in number order, which keeps work from the same days together.

## Caveats

- `seed_route` is a regular-expression pre-sort on directory, branch, title and the start of the main document. Expect errors; the classifier sets `route`.
- 260 PRs matched no pattern and sit in the OTHER batches; many will belong to named routes.
- The digest shows only the start of the main document. When the claim is not visible there, open the PR files at `head_sha`.
