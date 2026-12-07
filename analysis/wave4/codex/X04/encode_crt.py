"""Add first-use symmetry constraints to the original pairwise DIMACS."""
import argparse
import json
from pathlib import Path
import shutil
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("instance", type=Path)
parser.add_argument("plain_cnf", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
problem = json.loads(args.instance.read_text())
rows = problem["moduli"]
bases = {}
top = 0
for prime, order in rows:
    bases[prime] = top + 1
    top += order

# For each q-adic prefix, enumerate labels by increasing (order, prime).
# The auxiliary atom for a prefix says that the label chose a residue there.
with tempfile.TemporaryFile(mode="w+") as extra:
    count = 0

    def clause(*literals):
        global count
        print(*literals, 0, file=extra)
        count += 1

    for q in (2, 3, 5, 7, 11):
        d = q
        while problem["N"] % d == 0:
            previous = [[] for _ in range(d)]
            for prime, order in sorted(rows, key=lambda row: (row[1], row[0])):
                if order % d:
                    continue
                atoms = []
                for x in range(d):
                    lits = list(range(bases[prime] + x, bases[prime] + order, d))
                    if len(lits) == 1:
                        atom = lits[0]
                    else:
                        top += 1
                        atom = top
                        clause(-atom, *lits)
                        for lit in lits:
                            clause(-lit, atom)
                    if x >= d // q:
                        clause(-atom, *previous[x - d // q])
                    atoms.append(atom)
                for x, atom in enumerate(atoms):
                    previous[x].append(atom)
            d *= q

    with args.plain_cnf.open() as original, args.output.open("w") as result:
        _, _, original_vars, original_clauses = original.readline().split()
        if int(original_vars) != sum(m for _, m in rows):
            raise ValueError("unexpected source DIMACS variable count")
        print(f"p cnf {top} {int(original_clauses) + count}", file=result)
        shutil.copyfileobj(original, result)
        extra.seek(0)
        shutil.copyfileobj(extra, result)
