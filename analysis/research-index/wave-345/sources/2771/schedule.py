#!/usr/bin/env python3
"""Plan and execute one two-worker, memory-bounded, disjoint non-s=1 batch."""
from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
import resource
import signal
from subprocess import Popen, run
import sys
from time import monotonic, sleep
from zipfile import ZipFile

CAP = 40 * 1024**2
OLD_MERGE_SHA = "c99d4247c43151a766bbbb475e97054fd49cd6026b005763425907d077372e45"
BUDGET_SHA = "0acab91312e4fb7a5622a459c51ac16b94ededa2d67779c8326d502444733008"
RANK_SHA = "5c5c56c0a47667ddd36ce32460e1443bd13d1fdfb87d5799c6b85bac73c1f7f2"
OLD_BATCH = {(1649, 1), (3281, 17), (6529, 1), (13073, 17)}


def encode(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()


def read(path):
    return json.loads(path.read_bytes())


def digest(data):
    return sha256(data).hexdigest()


def publish(path, data):
    if path.exists():
        assert path.read_bytes() == data
    else:
        with path.open("xb") as stream:
            stream.write(data)


def pinned_rank(budget):
    if budget.is_dir():
        raw = (budget / "exact.json").read_bytes()
    else:
        assert digest(budget.read_bytes()) == BUDGET_SHA
        with ZipFile(budget) as z:
            raw = z.read("exact.json")
    assert digest(raw) == RANK_SHA
    return json.loads(raw)


def pending_plan(budget):
    old_bench = pinned_rank(budget)
    complete_controls = {tuple(c["key"]) for c in old_bench["controls"]
                         if c["complete_window"] and c["gcd"] == "1"}
    assert complete_controls == {(40801, 1), (1326817, 1)}
    prior = complete_controls | OLD_BATCH
    rows = [r for r in old_bench["windows"] if r["key"][0] != 1
            and r["terminal_rank"] and tuple(r["key"]) not in prior]
    assert len(rows) == 61 and sum(r["clips"] for r in rows) == 876
    groups = [[], []]
    weights = [0, 0]
    for r in sorted(rows, key=lambda z: (-z["visits"][0], z["key"])):
        i = min(range(2), key=lambda j: (weights[j], j))
        groups[i].append(r)
        weights[i] += r["visits"][0] + 450000000 * r["clips"]
    routed = []
    for i, group in enumerate(groups):
        routed.append(dict(spool=f"spool_{i}", clips=sum(r["clips"] for r in group),
                           prefix=sum(r["visits"][0] for r in group),
                           terminal=sum(r["terminal_rank"] for r in group),
                           keys=sorted(r["key"] for r in group)))
    return dict(budget_sha256=BUDGET_SHA, rank_sha256=RANK_SHA,
                prior_merge_sha256=OLD_MERGE_SHA, excluded_prior=sorted(map(list, prior)),
                excluded_s1=True, jobs=routed)


def rss_tree(pid, seen):
    if pid in seen:
        return 0
    seen.add(pid)
    try:
        status = Path(f"/proc/{pid}/status").read_text()
        amount = next((int(l.split()[1]) for l in status.splitlines() if l.startswith("VmRSS:")), 0)
        children = Path(f"/proc/{pid}/task/{pid}/children").read_text().split()
    except (FileNotFoundError, ProcessLookupError):
        return 0
    return amount + sum(rss_tree(int(c), seen) for c in children)


def assign(cpu):
    os.sched_setaffinity(0, {cpu})


def interrupt(signum, frame):
    raise InterruptedError(signum)


def compact_summary(out, expected=None):
    full = read(out / "merged.json")
    selection = read(out / "selection.json")
    fixed = [dict(key=w["key"], clips=w["clips"], expected_clips=w["expected_clips"],
                 missing=w["missing"], status=w["status"], terminal=w["terminal"],
                 expected_terminal=w["expected_terminal"], whole_gcd=w["whole_gcd"],
                 cover=w["cover"], bits=w["modulus_bits"], visits=w["visits"],
                 clip_sha256=w["clip_commitment_sha256"],
                 exact_record_sha256=digest(encode(w))) for w in full["windows"]]
    summary = dict(plan_sha256=full["plan_sha256"], merged_sha256=digest((out/"merged.json").read_bytes()),
                   selection_sha256=digest(encode(selection)), unique_clips=full["unique_clips"],
                   whole_windows=sum(w["status"] == "excluded" for w in fixed),
                   complete_nonunit=sum(w["status"] == "nonunit_requires_localization" for w in fixed),
                   windows=fixed)
    byte_form = encode(summary)
    if expected:
        assert expected.read_bytes() == byte_form
    publish(out/"compact.json", byte_form)
    print("J11_WIDE_COMPACT", digest(byte_form), summary["whole_windows"], summary["unique_clips"],
          sum(w["terminal"] for w in fixed if w["status"]=="excluded"), flush=True)
    for w in fixed:
        if w["status"] != "excluded":
            print("J11_WIDE_OPEN", w["key"], w["status"], w["clips"], w["missing"], w["whole_gcd"], flush=True)


def main():
    assert __debug__
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--budget", type=Path, required=True)
    ap.add_argument("--prior", type=Path, help="verify the already completed publication keys against its receipt")
    ap.add_argument("--native", type=Path, required=True)
    ap.add_argument("--legacy", type=Path, required=True)
    ap.add_argument("--packed", type=Path, required=True)
    ap.add_argument("--wheel", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--expected", type=Path)
    args = ap.parse_args()
    t0 = monotonic()
    resource.setrlimit(resource.RLIMIT_AS, (CAP, resource.getrlimit(resource.RLIMIT_AS)[1]))
    signal.signal(signal.SIGTERM, interrupt)
    signal.signal(signal.SIGINT, interrupt)
    if args.prior:
        raw = args.prior.read_bytes()
        assert digest(raw) == OLD_MERGE_SHA
        assert {tuple(w["key"]) for w in json.loads(raw)["windows"] if w["status"] == "excluded"} == OLD_BATCH
    selection = pending_plan(args.budget)
    args.out.mkdir(exist_ok=True)
    publish(args.out/"selection.json", encode(selection))
    print("J11_WIDE_SELECTION", digest(encode(selection)), selection["jobs"], flush=True)

    cmd = [sys.executable, "-IB", str(Path(__file__).with_name("bounded_worker.py")),
           "--budget", str(args.budget)]
    setup = ["--native", str(args.native), "--legacy", str(args.legacy)]
    plan_path = args.out/"plan.json"
    keys = sorted(k for job in selection["jobs"] for k in job["keys"])
    flag = [v for s, sign in keys for v in ("--window", f"{s}:{sign}")]
    run(cmd + ["plan", str(plan_path)] + setup + flag, check=True, timeout=60)

    out = args.out
    jobs = selection["jobs"]
    allowed = sorted(os.sched_getaffinity(0))
    assert len(allowed) >= 2
    entries = []
    next_progress = 0.0
    peak = 0
    deadline = t0 + 678
    timed = False
    try:
        for i, job in enumerate(jobs):
            sdir = out / job["spool"]
            sdir.mkdir(exist_ok=True)
            shard = []
            rank = {tuple(r["key"]): r for r in pinned_rank(args.budget)["windows"]}
            for s, sign in job["keys"]:
                shard.extend(["--shard", f"{s}:{sign}:0:{rank[s,sign]['clips']}"])
            argv = cmd + ["run", str(plan_path), str(sdir)] + setup + [
                "--packed", str(args.packed), "--wheel", str(args.wheel),
                "--seconds", "665"] + shard
            log = (out/f"worker_{i}.log").open("a")
            try:
                p = Popen(argv, stdout=log, stderr=log, start_new_session=True,
                          preexec_fn=lambda i=i: assign(allowed[i]))
            finally:
                log.close()
            entries.append(p)
        while any(p.poll() is None for p in entries):
            now = monotonic()
            peak = max(peak, rss_tree(os.getpid(), set()))
            assert peak <= 512 * 1024
            if now >= next_progress:
                done = [sum(1 for _ in (out/j["spool"]).glob("*.clip.json")) for j in jobs]
                print("J11_WIDE_PROGRESS", round(now-t0,1), done, peak, flush=True)
                next_progress = now + 25
            if now >= deadline:
                timed = True
                break
            sleep(0.25)
    finally:
        for p in entries:
            if p.poll() is None:
                try:
                    os.killpg(p.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
        for p in entries:
            try:
                p.wait(timeout=3)
            except TimeoutError:
                os.killpg(p.pid, signal.SIGKILL)
                p.wait()
            except Exception:
                if p.poll() is None:
                    try:
                        os.killpg(p.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    p.wait()
    statuses = [p.returncode for p in entries]
    print("J11_WIDE_WORKER_EXIT", statuses, timed, flush=True)
    run(cmd+["merge", str(plan_path), *(str(out/j["spool"]) for j in jobs),
             "--out", str(out/"merged.json")], timeout=18, check=True)
    compact_summary(out,args.expected)
    stats = dict(wall=monotonic()-t0, sampled_peak_rss_kib=peak, worker_statuses=statuses,
                 deadline_reached=timed, hard_as_cap_mib=488)
    publish(out/"measured.json", encode(stats))
    print("J11_WIDE_RESOURCES", stats, flush=True)


if __name__ == "__main__":
    main()
