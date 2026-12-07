"""Capture and replay only the three pinned toy_1d CP-SAT instances."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

from ortools.sat.python import cp_model

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("packet", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("instance", choices=("a_630", "a_6930", "b_h3_3465"))
args = parser.parse_args()
sys.path.insert(0, str(args.packet.resolve() / "src"))
import toy_1d

key = args.instance
n = int(key.split("_")[-1])
certs = args.packet / "certs"
if key.startswith("a_"):
    moduli = [(p, toy_1d.order_by_iteration(2, p))
              for p in toy_1d.sieve(3 * 10**6) if p % 4 == 3 and pow(2, n, p) == 1]
    frozen = json.loads((certs / "toy_1d.json").read_text())[key]["available"]
    assert [list(row) for row in moduli] == frozen
    limit = 60
else:
    rows = toy_1d.load_weights(certs / "weights_B32768.json")
    moduli = [(row["p"], row["h3"]) for row in rows if n % row["h3"] == 0]
    limit = 120

original_solve = cp_model.CpSolver.Solve

def capture(solver, model):
    proto = model.Proto().SerializeToString(deterministic=True)
    instance = dict(N=n, moduli=moduli, proto_sha256=hashlib.sha256(proto).hexdigest(),
                    variables=len(model.Proto().variables),
                    constraints=len(model.Proto().constraints),
                    cp_sat_seconds=limit, cp_sat_workers=2)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / f"{key}.json").write_text(json.dumps(instance, indent=2) + "\n")
    print(json.dumps(instance), flush=True)
    result = original_solve(solver, model)
    print(solver.ResponseStats(), flush=True)
    return result

cp_model.CpSolver.Solve = capture
print(toy_1d.solve_cover(n, moduli, tlimit=limit), flush=True)
