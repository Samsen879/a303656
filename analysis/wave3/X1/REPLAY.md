# X1 replay

Run from a clean repository checkout containing the candidate at `analysis/wave3/X1/`. If you have the standalone candidate, run from its parent and set `X1=X1`. Python uses only the standard library. The recorded run used Python 3.12.16, Git 2.56.1 and curl 8.14.1. It used no external solver or compiler.

```bash
set -euo pipefail
X1=analysis/wave3/X1
bash "$X1/unpack.sh"
python3 "$X1/prepare_repo.py"
python3 "$X1/build_graph.py" --output "$X1/.work/replayed"
cmp <(gzip -dc "$X1/graph.json.gz") <(gzip -dc "$X1/.work/replayed/graph.json.gz")
for file in closure_A.txt closure_B.txt closure_C.txt labels_proposed.csv summary.json; do
  cmp "$X1/$file" "$X1/.work/replayed/$file"
done
python3 "$X1/check_graph.py" --output "$X1/.work/replayed"
```

The bare replay store is local scratch under `.work/repo.git`. Only files listed in `SHA256SUMS` and the manifest itself are part of the portable candidate. The first preparation fetches the public PR refs and reads any remaining pinned commit by its full SHA. The runner checks every frozen base and head SHA before proceeding. It does not use current REST metadata when replaying. It needs network access for the first fetch and roughly 110 MB of space for Git objects. You can pass `--repo /path/to/existing/git/store` to each script to reuse a store with all the pins. The build took 70–167 seconds in two runs. The clean Git fetch took 22 seconds. Independent verification timing is recorded in `verification.log`.

The acceptance check is `bash analysis/wave3/X1/unpack.sh && python3 analysis/wave3/X1/check_graph.py`. It prepares the default Git store if absent, verifies the frozen input and re-parses the five seeded PRs, seven anchor PRs, the C packet and the B baseline witness path with code independent of the graph builder. The expected check output and the timings from the runs are in `verification.log`.

The uncompressed graph is 71,270,422 bytes. The delivered `graph.json.gz` expands to the requested `graph.json`.

```bash
gzip -dc "$X1/graph.json.gz" > "$X1/.work/graph.json"
```

Each entry in `edges` is `[source_pr, target_pr, evidence_ids]`. The entries in `c_tree.edges` are `[target_pr, evidence_ids]`; their source is the pinned tree. Evidence IDs are zero-based offsets in `evidence`, whose rows are `[kind, source_path, line, column, matched_text]`. Lines and Unicode character columns are one-based. Anchors belong to their closures. Counts use exact integer arithmetic.

## Capture details

The portable input is the captured `inputs.json.gz`. The verifier reconstructs and checks the SHA-256 of each normalized REST page from that input, and checks the ref advertisement hash independently. Git stores and authenticates the exact base and head object IDs used in the computation. If a formerly advertised object cannot be fetched by its pinned SHA and no local copy remains, preparation reports the missing pin and the replay is UNKNOWN.

For a new capture, the original read-only calls were the following. Reissuing them now produces live data, which can differ from the frozen snapshot. The original `gh api` probe reported no configured CLI authentication. The REST request used the unauthenticated public endpoint.

```bash
git ls-remote https://github.com/Samsen879/a303656.git \
  refs/heads/main refs/heads/wave3/integration 'refs/pull/*/head'
curl -fsS -H 'Accept: application/vnd.github+json' \
  -H 'X-GitHub-Api-Version: 2022-11-28' \
  'https://api.github.com/repos/Samsen879/a303656/pulls?state=all&sort=created&direction=asc&per_page=100&page=1'
```

The capture followed pagination through page 38 and retained the fields used by X1. `freeze_inputs.py .work` compiles the recorded `refs.tsv`, normalized `page-NN.json` arrays and HTTP `page-NN.headers` receipts into the frozen payload. The captured page dates span 16:20:07–16:21:03 UTC on 2026-12-04. The normalized arrays and header receipts are acquisition scratch; the portable input carries the rows, dates, and input hashes required for replay.
