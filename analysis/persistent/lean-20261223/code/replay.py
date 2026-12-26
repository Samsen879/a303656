"""Run at the Lake root after lake build with python3 -I -B code/replay.py.

Use the two executables shipped with this Lean release. This is an additional
kernel replay, separate from code/audit.py and the numerical comparisons.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import re
import subprocess
import time


here = Path(__file__).resolve().parent.parent
rows = json.loads((here / "code/theorems.json").read_text(encoding="utf-8"))
audited = {"AC." + name for row in rows for name in [row["name"], *row["examples"]]}


def explicit_theorems():
    # Our modules use named namespace/section scopes, and one declaration per line.
    for f in sorted((here / "A303656lean").rglob("*.lean")):
        stack = []
        for line in f.read_text(encoding="utf-8").splitlines():
            scope = re.fullmatch(r"(namespace|section|end) ([\w.']+)", line)
            if scope:
                kind, label = scope.groups()
                if kind != "end":
                    stack.append((kind, label))
                elif not stack or stack.pop()[1] != label:
                    raise SystemExit(f"Invalid scope in {f}")
            decl = re.match(r"^(?:@\[[^\]]+\] )?(?:theorem|lemma) ([\w.']+)(?=\s|$|\(|\[)", line)
            if decl:
                yield ".".join([label for kind, label in stack if kind == "namespace"] + [decl[1]])
            elif re.search(r"\b(theorem|lemma) ", line) and not line.startswith(("/-", "--")):
                raise SystemExit(f"Unrecognized theorem in {f}: {line}")
        if stack:
            raise SystemExit(f"Unclosed scope in {f}")


targets = sorted(explicit_theorems())
if not targets or not audited or not audited.issubset(targets) or len(targets) != len(set(targets)):
    raise SystemExit("Check for missing or duplicate project theorems")
print(f"Selected all {len(targets)} named project theorems including {len(audited)} audited names.",
      flush=True)
bin_dir = Path(subprocess.check_output(["lean", "--print-prefix"], cwd=here, text=True).strip()) / "bin"
lean_path = subprocess.check_output(["lake", "env", "printenv", "LEAN_PATH"], cwd=here, text=True).strip()
env = dict(os.environ, LEAN_PATH=lean_path)


def run(executable, args, output=None):
    start = time.monotonic()
    peak = 0
    with subprocess.Popen([bin_dir / executable, *args], cwd=here, env=env,
                          stdout=output) as proc:
        try:
            while proc.poll() is None:
                # These executables run directly, without a child process.
                status = Path(f"/proc/{proc.pid}/status")
                try:
                    for line in status.read_text().splitlines():
                        if line.startswith("VmHWM:"):
                            peak = max(peak, int(line.split()[1]))
                except (FileNotFoundError, ProcessLookupError):
                    pass
                if peak >= 7 * 1024**2 or time.monotonic() - start >= 3600:
                    raise SystemExit(f"{executable} exceeded the resource budget")
                try:
                    proc.wait(timeout=0.5)
                except subprocess.TimeoutExpired:
                    pass
        finally:
            if proc.poll() is None:
                proc.terminate()
        if proc.returncode:
            raise SystemExit(f"{executable} failed with exit code {proc.returncode}")
    print(f"{executable} succeeded in {time.monotonic() - start:.1f}s, "
          f"sampled peak RSS {peak // 1024} MiB", flush=True)


def inspect_export(export):
    names = {0: ""}
    axioms, thms = set(), set()
    with export.open("rb") as src:
        for line in src:
            if not line.startswith((b'{"in":', b'{"axiom":', b'{"thm":')):
                continue
            obj = json.loads(line)
            if "in" in obj:
                part = obj["str"] if "str" in obj else obj["num"]
                child = part["str"] if "str" in part else str(part["i"])
                parent = names[part["pre"]]
                names[obj["in"]] = (parent + "." if parent else "") + child
            elif "axiom" in obj:
                axioms.add(names[obj["axiom"]["name"]])
            else:
                thm = obj["thm"]
                if "value" not in thm:
                    raise SystemExit("Exported theorem without a proof")
                thms.add(names[thm["name"]])
    if axioms != {"propext", "Quot.sound", "Classical.choice"}:
        raise SystemExit(f"Unexpected exported axioms {sorted(axioms)}")
    missing = set(targets) - thms
    if missing:
        raise SystemExit(f"Missing theorem bodies {sorted(missing)}")
    print(f"Export verified: {len(targets)} requested theorem bodies in a closure of "
          f"{len(thms)} theorems, axioms {sorted(axioms)}.", flush=True)


with TemporaryDirectory(prefix="kernel-replay-", dir=here / ".lake") as temp:
    export = Path(temp) / "proofs.jsonl"
    with export.open("wb") as out:
        run("leanexport", ["A303656lean", "--", *targets], out)
    print(f"Temporary export size {export.stat().st_size} bytes.", flush=True)
    inspect_export(export)
    run("leanchecker-paranoid", ["--from-export", str(export)])
