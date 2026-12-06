#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
exec python3 -I -B - "$@" <<'PY'
import csv
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import tarfile
import tempfile
import time
from fractions import Fraction
from pathlib import Path


def run(args, cwd, extra_env=None):
    result = subprocess.run(
        args, cwd=cwd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        env=environment | (extra_env or {}),
    )
    if result.returncode:
        details = "\n".join(part for part in (result.stdout, result.stderr) if part)
        raise RuntimeError(
            f"{shlex.join(map(str, args))} exited {result.returncode}\n{details}"
        )
    return result.stdout


def restore(source, repository, destination, archive):
    commit = source["commit"]
    resolved = run(["git", "rev-parse", "--verify", commit + "^{commit}"], repository).strip()
    if resolved != commit:
        raise RuntimeError(f"commit expected {commit}, observed {resolved}")

    paths = source["sha256"]
    args = ["git", "archive", "-o", str(archive), commit, "--", *paths]
    run(args, repository)
    with tarfile.open(archive) as tar:
        tar.extractall(destination, filter="data")

    for name, expected in paths.items():
        observed = hashlib.sha256((destination / name).read_bytes()).hexdigest()
        if observed != expected:
            raise RuntimeError(f"{commit}:{name} SHA-256 expected {expected}, observed {observed}")


def replay(target, repository, work):
    work.mkdir()
    sources = target["sources"]
    if not offline_repo:
        commits = [source["commit"] for source in sources]
        run(["git", "fetch", "--quiet", "--no-tags", "--depth=1",
             "--filter=blob:none", "origin", *commits], repository)
    for source in sources:
        restore(source, repository, work, work / "source.tar")

    start = time.monotonic()
    outputs = []
    for step in target["commands"]:
        args = [str(repository) if arg == "$REPO" else arg for arg in step["argv"]]
        if args[0] == "python3":
            args[:1] = [sys.executable, "-B"]
        outputs.append(run(args, work / step["cwd"], step.get("env")))
    return extract(target["target"], outputs), time.monotonic() - start


environment = os.environ.copy()
environment.pop("PYTHONOPTIMIZE", None)
environment["LC_ALL"] = "C"
environment["PYTHONHASHSEED"] = "0"
environment["GIT_TERMINAL_PROMPT"] = "0"
offline_repo = os.environ.get("X5_SOURCE_REPO")
config = json.loads(Path("inputs.lock").read_text(encoding="utf-8"))


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["target", "claimed", "observed", "match", "runtime_s"])
    sys.stdout.flush()

    with tempfile.TemporaryDirectory(prefix="x5-ppm-") as scratch:
        root = Path(scratch)
        repository = Path(offline_repo).resolve() if offline_repo else root / "repo"
        if not offline_repo:
            repository.mkdir()
            run(["git", "init", "--quiet", "--bare"], repository)
            run(["git", "remote", "add", "origin", config["repository"]], repository)

        for target in config["targets"]:
            name, claimed = target["target"], target["claimed"]
            work = root / name.removeprefix("#")
            print(f"Replaying {name} at {target['sources'][0]['commit']}", file=sys.stderr)
            start = time.monotonic()
            try:
                observed, seconds = replay(target, repository, work)
            except (OSError, RuntimeError, KeyError, ValueError, tarfile.TarError) as error:
                writer.writerow([name, claimed, "", "UNKNOWN", f"{time.monotonic() - start:.3f}"])
                sys.stdout.flush()
                print(f"{name} blocked. Expected {claimed}. {error}", file=sys.stderr)
                return 2
            match = observed == claimed
            writer.writerow([name, claimed, observed, "YES" if match else "NO", f"{seconds:.3f}"])
            sys.stdout.flush()
            if not match:
                print(f"{name} mismatch. Expected {claimed}, observed {observed}.", file=sys.stderr)
                return 1
    return 0

def output_integers(output, prefix, count):
    lines = [line.removeprefix(prefix).strip()
             for line in output.splitlines() if line.startswith(prefix)]
    if len(lines) != 1:
        raise ValueError(f"expected one line starting with {prefix!r}; stdout:\n{output}")
    tokens = lines[0].split()
    if len(tokens) != count or any(not token.isascii() or not token.isdecimal()
                                  for token in tokens):
        raise ValueError(f"expected {count} integer outputs after {prefix!r}; got {lines[0]!r}")
    return [int(token) for token in tokens]


def ppm(ticks):
    units, remainder = divmod(ticks, 10**12)
    return f"{units}.{remainder:012d} ppm"


def extract(target, outputs):
    if target == "#166":
        result = json.loads(outputs[0])
        upper = Fraction(result["exact_upper"])
        print(f"#166 exact upper = {upper}", file=sys.stderr)
        bound = -(-upper.numerator * 10**9 // upper.denominator)
        return f"{bound}/10^9"
    if target == "#238":
        ticks = output_integers(outputs[0], "global, worst at 10^18:", 2)
        return " ".join(f"{tick}/10^18" for tick in ticks)
    if target == "#1529":
        global_ticks, worst_ticks = output_integers(outputs[0], "bounds ", 2)
        print(f"#1529 worst fixed slice = {ppm(worst_ticks)}", file=sys.stderr)
        return ppm(global_ticks)
    if target == "#2056":
        output = outputs[-1].strip()
        match = re.fullmatch(
            r"216 physical refunds and strict asymptotic ceilings ([0-9]+) "
            r"\(([0-9]+), ([0-9]+), ([0-9]+)\)", output,
        )
        if match is None:
            raise ValueError(f"could not parse #2056 ceilings; stdout:\n{output}")
        even_count, global_ticks, even_ticks, odd_ticks = map(int, match.groups())
        print(f"#2056 even-phase winners = {even_count}; "
              f"even fixed-slice = {ppm(even_ticks)}; odd fixed-slice = {ppm(odd_ticks)}",
              file=sys.stderr)
        return ppm(global_ticks)
    raise ValueError(f"unknown target {target!r}")


sys.exit(main())
PY
