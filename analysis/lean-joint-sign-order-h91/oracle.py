"""Independent integer and modular replay for the pinned two-address menu."""
import argparse
import ast
from functools import reduce
from hashlib import sha256
from math import gcd, prod
from operator import and_
from pathlib import Path


def read_menu(path):
    lines = [line.split() for line in path.read_text().splitlines()]
    fields = {parts[0]: parts[1:] for parts in lines if not parts[0].isdigit()}
    triples = [tuple(map(int, parts)) for parts in lines if parts[0].isdigit()]
    scalars = {k: int(fields[k][0]) for k in ("p", "H", "x", "y", "a", "b")}
    signs = [tuple(1 if c == "+" else -1 for c in t) for t in fields["signs"]]
    assert fields["orders"] == ["A", "B"] and fields["word-powers"] == ["1", "1"]
    return fields, scalars, signs, triples


def verify_upstream(path, fields, scalars, signs, triples):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == fields["upstream-sha256"][0]
    quanta, order_a, order_b = zip(*triples)
    expected = dict(scalars, Q=quanta, A=order_a, B=order_b, signs=tuple(signs))
    values = {}
    addresses = None
    for statement in ast.parse(raw).body:
        if isinstance(statement, ast.Assign):
            target, = statement.targets
            if isinstance(target, ast.Name) and target.id in expected:
                values[target.id] = ast.literal_eval(statement.value)
            if isinstance(target, ast.Tuple):
                names = [item.id for item in target.elts]
                if all(name in expected for name in names):
                    values.update(zip(names, ast.literal_eval(statement.value)))
        if isinstance(statement, ast.For) and isinstance(statement.target, ast.Tuple) and [item.id for item in statement.target.elts] == ["c", "want"]:
            addresses = [ast.literal_eval(row.elts[0]) for row in statement.iter.elts]
    assert values == expected
    assert addresses == [int(c) for c in fields["intercepts"]]


def read_certificate(path):
    return [list(map(int, line.split())) for line in path.read_text().splitlines()]


def margins(mask):
    pairs = [(o,s) for o in range(2) for s in range(4) if mask & (1 << (4*o+s))]
    return ([sum(o == k for o,_ in pairs) for k in range(2)],
            [sum(s == k for _,s in pairs) for k in range(4)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path)
    options = parser.parse_args()
    root = Path(__file__).resolve().parent
    fields, scalars, signs, triples = read_menu(root / "menu.txt")
    assert fields["head"] == ["8231a4e65ff68fb2f150643c8dc0288f5426e39d"]
    if options.upstream:
        verify_upstream(options.upstream, fields, scalars, signs, triples)

    p, H, x, y, a, b = (scalars[k] for k in ("p", "H", "x", "y", "a", "b"))
    qs, A, B = zip(*triples)
    primes = (3, *qs[:-1])
    N = prod(qs)
    M = p * p
    assert (pow(H,a,p), pow(H,b,p)) == (x % p, y % p)
    assert all(pow(H,N//prime,p) != 1 for prime in primes) and pow(H,N,p) == 1

    valid = []
    for c in map(int, fields["intercepts"]):
        exponents = [e*a + f*b - c for e,f in signs]
        words = [pow(H,-c,M) * pow(x,e,M) * pow(y,f,M) % M for e,f in signs]
        local = []
        for q, da, db in triples:
            observed = [q // gcd(q,z) for z in exponents]
            for word, order in zip(words, observed):
                projection = pow(word,N//q,p)
                assert pow(projection,order,p) == 1
                assert all(pow(projection,order//r,p) != 1 for r in primes if order % r == 0)
            local.append(sum(1 << (4*o+s) for o,target in enumerate((da,db))
                             for s,order in enumerate(observed) if order == target))
        terminal = reduce(and_, local)
        for o, vector in enumerate((A,B)):
            target = prod(vector)
            for s, word in enumerate(words):
                exact = (N // gcd(N,exponents[s])) == target
                assert bool(terminal & (1 << (4*o+s))) == exact
                cap_gcd = gcd(M,pow(word,target,M)-1)
                primitive = all(pow(word,target//r,p) != 1 for r in primes if target % r == 0)
                assert (cap_gcd if primitive else 1) == (p if exact else 1)
        valid.append([c,*local,terminal])
    assert valid == read_certificate(root / "valid.cert")
    assert len({row[0] for row in valid if row[-1]}) == 1
    assert valid[0][-1] == 0 and valid[1][-1] == 129
    escaped = N // gcd(N,a+b-valid[0][0])
    assert escaped == 3130119 and all(escaped < prod(t) and prod(t) % escaped == 0 for t in (A,B))

    fake = read_certificate(root / "false-marginals.cert")
    assert fake == [[valid[0][0],*valid[1][1:]],valid[1]]
    assert [margins(m) for m in fake[0][1:-1]] == [margins(m) for m in valid[0][1:-1]]
    assert fake[0][-1] == reduce(and_, fake[0][1:-1]) == 129
    print("Python verified the linked exact orders, modular cap checks, and same-marginals forgery")


if __name__ == "__main__":
    main()
