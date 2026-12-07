"""Independently verify frozen instance rows, DIMACS clauses, and cover witnesses."""
import argparse
import json
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import fibrekit

def verify_cover(n, rows, witness, base):
    orders = dict(rows)
    labelled_targets = {}
    for p, m, r in witness:
        if p in labelled_targets or orders.get(p) != m or not 0 <= r < m:
            raise ValueError(f"invalid witness row {(p, m, r)}")
        labelled_targets[p] = pow(base, r, p)
    for cell in range(n):
        if not any(pow(base, cell, p) == z for p, z in labelled_targets.items()):
            raise ValueError(f"uncovered cell {cell}")

def verify_cnf(path, n, rows, anchors):
    index = {}
    offset = 1
    for p, m in rows:
        index[p] = offset
        offset += m
    clauses = n + len(anchors) + sum(m * (m - 1) // 2 for _, m in rows)
    with path.open() as dimacs:
        if dimacs.readline().split() != ["p", "cnf", str(offset - 1), str(clauses)]:
            raise ValueError("DIMACS header")
        for p, m in rows:
            start = index[p]
            for r in range(m):
                for s in range(r + 1, m):
                    if list(map(int, dimacs.readline().split())) != [-start-r, -start-s, 0]:
                        raise ValueError(f"at-most-one clause for {p}, {r}, {s}")
        for cell in range(n):
            expected = [index[p] + cell % m for p, m in rows]
            if list(map(int, dimacs.readline().split())) != expected + [0]:
                raise ValueError(f"coverage clause for {cell}")
        anchor_product = 1
        for p, m in rows:
            if p in anchors:
                if gcd(anchor_product, m) != 1:
                    raise ValueError("non-coprime translation anchors")
                anchor_product *= m
                if list(map(int, dimacs.readline().split())) != [index[p], 0]:
                    raise ValueError(f"anchor unit clause for {p}")
        if dimacs.read():
            raise ValueError("trailing DIMACS data")

def verify_crt(cnf, plain, n, rows):
    """Validate the full DIMACS and the residue-partition symmetry generators."""
    order_by_prime = dict(rows)
    primes = sorted(order_by_prime, key=lambda p: (order_by_prime[p], p))
    index = {}
    next_var = 1
    for p, m in rows:
        index[p] = next_var
        next_var += m
    with cnf.open() as candidate, plain.open() as baseline:
        header = candidate.readline().split()
        _, _, _, base_count = baseline.readline().split()
        for line in baseline:
            if candidate.readline() != line:
                raise ValueError("CRT formula changes an original clause")
        count = int(base_count)

        def check(*clause):
            nonlocal count
            actual = tuple(map(int, candidate.readline().split()))
            if actual != (*clause, 0):
                raise ValueError(f"bad CRT clause at index {count + 1}: {actual} versus {clause}")
            count += 1

        for q, exponent in sorted(fibrekit.factorize(n).items()):
            component = q**exponent
            for k in range(exponent):
                parent = q**k
                modulus = parent * q
                for u in range(parent):
                    for digit in range(q - 1):
                        perm = [
                            x + parent if x % modulus == u + digit * parent else
                            x - parent if x % modulus == u + (digit + 1) * parent else x
                            for x in range(component)
                        ]
                        if sorted(perm) != list(range(component)):
                            raise ValueError("invalid digit swap")
                        for power in range(1, exponent + 1):
                            partition = q**power
                            if any((x % partition == y % partition) !=
                                   (perm[x] % partition == perm[y] % partition)
                                   for x in range(component) for y in range(component)):
                                raise ValueError("digit swap changes a residue partition")

                eligible = [p for p in primes if order_by_prime[p] % modulus == 0]
                atoms = {}
                for position, p in enumerate(eligible):
                    m = order_by_prime[p]
                    for x in range(modulus):
                        support = [index[p] + r for r in range(x, m, modulus)]
                        atom = support[0]
                        if m != modulus:
                            atom = next_var
                            next_var += 1
                            check(-atom, *support)
                            for v in support:
                                check(-v, atom)
                        atoms[p, x] = atom
                        if x // parent:
                            check(-atom, *(atoms[earlier, x - parent]
                                           for earlier in eligible[:position]))
        if candidate.read() or header != ["p", "cnf", str(next_var - 1), str(count)]:
            raise ValueError("bad CRT header or trailing clauses")


def adverse_controls(toy):
    witness = toy["a0"]["solution"]
    rows = [(p, fibrekit.order(2, p)) for p in fibrekit.primes_upto(300)
            if p > 2 and pow(2, 24, p) == 1]
    verify_cover(24, rows, witness, 2)
    for damaged in (witness[:-1], witness + [witness[0]], [[4, 2, 0]] + witness[1:]):
        try:
            verify_cover(24, rows, damaged, 2)
        except ValueError:
            continue
        raise ValueError("accepted an adverse witness control")
    print("PASS frozen all-odd N=24 witness and three adverse mutations")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    parser.add_argument("instance", type=Path)
    parser.add_argument("--cnf", type=Path)
    parser.add_argument("--crt", type=Path)
    parser.add_argument("--witness", type=Path)
    parser.add_argument("--anchors", nargs="*", type=int, default=[])
    args = parser.parse_args()
    toy = json.loads((args.packet / "certs/toy_1d.json").read_text())
    key = args.instance.stem
    instance = json.loads(args.instance.read_text())
    n = instance["N"]
    if key in ("a_630", "a_6930"):
        base = 2
        rows = [(p, fibrekit.order(base, p)) for p in fibrekit.primes_upto(3_000_000)
                if p % 4 == 3 and pow(base, n, p) == 1]
        if [list(row) for row in rows] != toy[key]["available"]:
            raise ValueError("base-2 frozen certificate inventory")
    elif key == "b_h3_3465":
        base = 9
        weights = json.loads((args.packet / "certs/weights_B32768.json").read_text())
        rows = []
        for row in weights["rows"]:
            p = row["p"]
            if not fibrekit.is_inert(p):
                raise ValueError(f"non-native inert prime in catalogue {p}")
            order = fibrekit.order(base, p)
            if row["h3"] != order:
                raise ValueError(f"catalogue order mismatch at {p}")
            if n % order == 0:
                rows.append((p, order))
    else:
        raise ValueError(f"unknown registered instance {key}")
    if n != int(key.split("_")[-1]) or instance["moduli"] != [list(row) for row in rows]:
        raise ValueError("instance definition mismatch")
    if len(set(args.anchors)) != len(args.anchors) or set(args.anchors) - dict(rows).keys():
        raise ValueError("unknown or repeated translation anchors")
    adverse_controls(toy)
    if args.cnf:
        verify_cnf(args.cnf, n, rows, args.anchors)
    if args.crt:
        if not args.cnf or args.anchors:
            raise ValueError("CRT verification needs an unanchored base CNF")
        verify_crt(args.crt, args.cnf, n, rows)
    if args.witness:
        verify_cover(n, rows, json.loads(args.witness.read_text()), base)
    print(f"PASS independent checks for {key}")

if __name__ == "__main__":
    main()
