"""Run from the Lake root with python3 -B code/build_mathlib.py after lake update."""
import os
from pathlib import Path
import re
import signal
import subprocess
import time

root = Path(".lake/packages/mathlib")
logs = Path(".lake/source-build")
logs.mkdir(exist_ok=True)
# Build the modules used by the finite arguments first, then all remaining modules.
source = {"Mathlib." + ".".join(p.relative_to(root / "Mathlib").with_suffix("").parts): p
          for p in (root / "Mathlib").rglob("*.lean")}
imports = re.compile(r"^(?:(?:public|private|meta|all) +)*import +(?:all +)?(Mathlib\.[\w.]+)", re.M)
seen = set()
queue = []
visiting = set()

def add(name):
    if name in seen or name in visiting or name not in source:
        return
    visiting.add(name)
    for child in imports.findall(source[name].read_text()):
        add(child)
    visiting.remove(name)
    queue.append(name)
    seen.add(name)

stages = {
    "base": """Mathlib.Basic.Real.Basic Mathlib.Algebra.Order.BigOperators.Ring.Finset
        Mathlib.Algebra.BigOperators.Group.Finset.Pi Mathlib.Data.Fintype.BigOperators
        Mathlib.Data.Fintype.Pi Mathlib.Data.Fintype.Prod Mathlib.Data.Finset.Sort
        Mathlib.Tactic.FieldSimp Mathlib.Tactic.Linarith Mathlib.Tactic.Ring
        Mathlib.Tactic.Positivity Mathlib.Tactic.NormNum Mathlib.Tactic.GCongr
        Mathlib.Tactic.LinearCombination Mathlib.Tactic.FinCases
        Mathlib.Logic.Function.DependsOn""",
    "crt": """Mathlib.Data.ZMod.Basic Mathlib.Data.Nat.ChineseRemainder
        Mathlib.Data.Nat.Factorization.LCM Mathlib.Data.Nat.Factorization.Divisors
        Mathlib.GroupTheory.OrderOfElement Mathlib.FieldTheory.Finite.Basic
        Mathlib.Data.ZMod.Coprime Mathlib.Tactic.Zify Mathlib.Tactic.ModCases""",
    "energy": """Mathlib.NumberTheory.ArithmeticFunction.Moebius
        Mathlib.Analysis.Real.Sqrt Mathlib.RingTheory.Polynomial.Cyclotomic.Roots
        Mathlib.RingTheory.Polynomial.Cyclotomic.Eval Mathlib.NumberTheory.SumTwoSquares
        Mathlib.NumberTheory.Padics.PadicVal.Basic Mathlib.RingTheory.ZMod.UnitsCyclic
        Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic""",
    "rest": sorted(source)
}
batches = []
for stage, targets in stages.items():
    for name in targets.split() if isinstance(targets, str) else targets:
        if name not in source:
            print("Not an available root", name)
        add(name)
    print(stage, len(queue), flush=True)
    for i in range(0, len(queue), 320):
        batches.append((f"{stage}-{i//320:02d}", queue[i:i+320]))
    queue.clear()
batches.append(("all", ["Mathlib"]))
if os.environ.get("PLAN_ONLY"):
    raise SystemExit(0)

# Batches are separate Lake invocations. The Lake trace controls re-use of existing builds.
def built(name):
    return (root / ".lake/build/lib/lean" / (name.replace(".", "/") + ".olean")).exists()

def mem_kib(pgid):
    kib = 0
    for stat in Path("/proc").glob("[0-9]*/stat"):
        try:
            if int(stat.read_text().split(") ", 1)[1].split()[2]) != pgid:
                continue
            for line in stat.with_name("smaps_rollup").read_text().splitlines():
                if line.startswith("Pss:"):
                    kib += int(line.split()[1])
                    break
        except (FileNotFoundError, ProcessLookupError, PermissionError):
            continue
    return kib

for batch, targets in batches:
    todo = [x for x in targets if not built(x) or x == "Mathlib"]
    if not todo:
        continue
    print(time.strftime("%F %T", time.gmtime()), batch, len(todo), "targets", flush=True)
    with (logs / (batch + ".log")).open("w") as out:
        start = time.monotonic()
        peak = 0
        proc = subprocess.Popen(["lake", "--fail-fast", "build", *todo], stdout=out,
                                stderr=subprocess.STDOUT, start_new_session=True,
                                env={**os.environ, "LEAN_NUM_THREADS": "3"})
        try:
            while proc.poll() is None:
                peak = max(peak, mem_kib(proc.pid))
                if peak >= 7 * 1024**2 or time.monotonic() - start > 7200:
                    raise RuntimeError("Source build reached its resource limit")
                try:
                    proc.wait(timeout=4)
                except subprocess.TimeoutExpired:
                    pass
        finally:
            if proc.poll() is None:
                os.killpg(proc.pid, signal.SIGTERM)
                proc.wait()
        print(batch, "exit", proc.returncode, "peak PSS MiB", peak // 1024,
              "seconds", int(time.monotonic() - start), flush=True)
        if proc.returncode:
            raise SystemExit(proc.returncode)
