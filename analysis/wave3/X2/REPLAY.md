# Replay X2 from fresh detached checkouts

Run the commands below from the X2 deliverable directory. The observed toolchain is recorded in `versions.txt`. Use Python 3.12.16 to match this run, plus Bash, Git and GNU coreutils. C2 requires Python 3.11 or newer. Keep assertions enabled. The C3 environment uses the captured dependency versions in `requirements-c3.txt`. The work path must contain no spaces because the pinned C3 shell script expands `$AUDIT` unquoted.

```bash
sha256sum -c SHA256SUMS
X2=$(pwd -P)
WORK=$(mktemp -d "${TMPDIR:-/tmp}/wave3-x2.XXXXXXXX")
git init --bare -q "$WORK/pins.git"
git --git-dir="$WORK/pins.git" fetch --no-tags --depth=1 https://github.com/Samsen879/a303656.git \
  '+refs/heads/wave3/integration:refs/pinned/base' \
  '+refs/pull/50/head:refs/pinned/50' \
  '+refs/pull/197/head:refs/pinned/197' \
  '+refs/pull/208/head:refs/pinned/208' \
  '+refs/pull/212/head:refs/pinned/212' \
  '+refs/pull/166/head:refs/pinned/166'

git --git-dir="$WORK/pins.git" show-ref
for item in 'C1 base' 'C2 base' 'C3 50' 'C4 197' 'C5 208' 'C6 212' 'C7 166'; do
    set -- $item
    git --git-dir="$WORK/pins.git" -c core.hooksPath=/dev/null -c core.autocrlf=false \
      worktree add -q --detach "$WORK/$1" "refs/pinned/$2"
done
python3 -m venv "$WORK/venv"
"$WORK/venv/bin/python3" -m pip install --no-cache-dir -r "$X2/requirements-c3.txt"
```

`replay.sh` checks each actual HEAD against its full pinned SHA before running any verifier. If a remote ref has moved, fetch the required immutable commit into that local ref and check it again. The expected SHAs are in `README.md` and `replay.sh`.

```bash
mkdir -p "$WORK/harness"
pids=()
for component in C1 C2 C3 C4 C5 C6 C7; do
    bash "$X2/replay.sh" "$WORK" "$component" > "$WORK/harness/$component.log" 2>&1 &
    pids+=("$!")
done
failed=0
for pid in "${pids[@]}"; do
    wait "$pid" || failed=1
done
test "$failed" -eq 0

# The observed quick run exited at step 5 with Killed. Use the same recovery
# steps if the producer exits nonzero after the completed catalogue checks.
if [[ $(cut -f1 "$WORK/output/C3/producer.status") != 0 ]]; then
    bash "$X2/remaining_c3.sh" "$WORK" &
    resume_pid=$!
    cd "$X2"
    out=$WORK/output/C3
    record() {
        local label=$1 begin rc=0
        shift
        begin=$(date +%s%N)
        printf '%s\n' "$@" > "$out/$label.argv"
        pwd > "$out/$label.cwd"
        "$@" > "$out/$label.log" 2>&1 || rc=$?
        printf '%s\t%s\n' "$rc" "$(( $(date +%s%N) - begin ))" > "$out/$label.status"
        return "$rc"
    }
    record build-exact-a g++ -O3 -std=c++17 -Wall -Wextra -Wpedantic \
      -o "$WORK/exact-acp-histogram" acp_exact_histogram.cpp
    record exact-theorem-a python3 acp_theorem_a.py \
      "$WORK/C3/analysis/acp_wave2_2026_11_16/source/acp_packet/certs" \
      "$WORK/exact-acp-histogram" "$WORK/tmp/C3/acp/exact-a"
    wait "$resume_pid"
fi

cd "$X2"
for component in C2 C3 C7; do
    out=$WORK/output/$component
    begin=$(date +%s%N)
    rc=0
    python3 compare.py "$WORK" "$component" > "$out/comparison.log" 2>&1 || rc=$?
    printf '%s\t%s\n' "$rc" "$(( $(date +%s%N) - begin ))" > "$out/comparison.status"
    printf '%s\n' python3 compare.py "$WORK" "$component" > "$out/comparison.argv"
    pwd > "$out/comparison.cwd"
done
python3 collect.py "$WORK" "$WORK/reassembled"
cat "$WORK/reassembled/results.csv"
```

Each `replay.sh` invocation expects unused scratch paths for that component. Allocate a new `WORK` directory for a fresh replay. The script captures each command’s complete stdout and stderr in its own raw log and writes the exit code and wall time for CSV collection. The combined logs preserve the command heading and output. C3’s `run_all.sh` pipes several child commands through `tee`, `tail`, `grep` or `cut`. The additional `C3-producer` logs preserve the quick replay’s completed `tee` captures. On a failed quick replay, `remaining_c3.sh` calls the unreached unchanged scripts for Theorem R, horizon, frontier and CP-SAT. `acp_theorem_a.py` and `acp_exact_histogram.cpp` are a standalone exact Theorem A certificate verifier. They use the pinned weights and measures with an integer histogram for each prime and parity. Recovery outputs are recorded separately from the failed quick run in the CSV, log headings and `evidence/C3` folder.

Expected wall times on the observed machine are about 8 seconds for C1, 2 seconds for the C2 component commands, 5 minutes for C3 independent, 25 minutes as the producer’s conservative quick-mode estimate, 5 seconds for C4 including the exact companion, under 1 second for C5, 3 seconds for C6, and about 1 minute for C7. C3’s two initial paths run concurrently. The observed quick replay stopped at 684.492 s. If the same stage is killed, the separate exact check uses a C++17 compiler and the later pinned commands run directly. `results.csv` gives observed wall times, including the recovery. Timings, generated hashes that include timings, and CP-SAT witness choices can vary.

To compare the new clean-checkout input hashes with the retained run:

```bash
gzip -dc "$X2/inputs/C1.sha256.gz" | cmp - "$WORK/output/C1/inputs.sha256"
for component in C2 C3 C4 C5 C6 C7; do
    cmp "$X2/inputs/$component.sha256" "$WORK/output/$component/inputs.sha256"
done
for component in C1 C2 C3 C4 C5 C6 C7; do
    cmp "$WORK/output/$component/git-before.log" "$WORK/output/$component/git-after.log"
    test "$(wc -l < "$WORK/output/$component/git-after.log")" -eq 2
done
```

Check `logs/C2.log`, `logs/C3.log`, and `logs/C7.log` for the exact comparisons. Independent verification of the replayed C3 covering witnesses and local tiling is in `compare.py`, without importing producer or solver code. C7’s `compare.py` calculation consumes the two regenerated tail outputs and compares their enclosure to both published thresholds. The retained mathematical JSON includes exact rational strings where the upstream verifier emits them.
