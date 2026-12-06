"""Independent stdlib replay by direct CRT enumeration."""
import argparse
import ast
from collections import Counter
from hashlib import sha256
from itertools import product
from math import gcd, prod
from pathlib import Path


def read_menu(path):
    head, digest, sign_line, intercept, domain, *rows = path.read_text().splitlines()
    assert head == "head e580ca45377122cd71ce026aa8011918609a0724"
    assert domain == "b-range start 0 step 2"
    signs = [tuple(1 if c == "+" else -1 for c in token)
             for token in sign_line.split()[1:]]
    assert signs == [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    blocks = {}
    for row in rows:
        modulus, *claims = row.split()
        blocks[int(modulus)] = [tuple(map(int, c.split(":"))) for c in claims]
    return digest.split()[1], signs, int(intercept.split()[1]), blocks


def verify_upstream(path, digest, signs, blocks):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == digest
    constants = {}
    for statement in ast.parse(raw).body:
        if isinstance(statement, ast.Assign):
            for target in statement.targets:
                if isinstance(target, ast.Name) and target.id in {"SIGNS", "rows"}:
                    constants[target.id] = ast.literal_eval(statement.value)
    assert constants == {"SIGNS": tuple(signs), "rows": blocks}


def read_cert(path):
    return [list(map(int, line.split())) for line in path.read_text().splitlines()]


def dense(counter):
    return [counter[mask] for mask in range(16)]


def marginals(hist):
    return [sum(n for mask, n in enumerate(hist) if mask & bit)
            for bit in (1, 2, 4, 8)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path)
    options = parser.parse_args()
    root = Path(__file__).resolve().parent
    digest, signs, intercept, blocks = read_menu(root / "menu.txt")
    if options.upstream:
        verify_upstream(options.upstream, digest, signs, blocks)

    def mask(a, b, tests):
        result = 0
        for i, (e, f) in enumerate(signs):
            exponent = e * a + f * b - intercept
            if all(q // gcd(q, power * exponent) == order for q, power, order in tests):
                result |= 1 << i
        return result

    moduli = tuple(blocks)
    period = prod(moduli)
    factors = [period // m * pow(period // m, -1, m) for m in moduli]
    cells = [list(product(range(m), range(0, m, 2))) for m in moduli]
    local = [Counter(mask(a, b, blocks[m]) for a, b in domain)
             for m, domain in zip(moduli, cells)]
    tests = [t for batch in blocks.values() for t in batch]
    seen = set()
    direct = Counter()
    for digits in product(*cells):
        a, b = (sum(v * w for v, w in zip(coords, factors)) % period
                for coords in zip(*digits))
        assert (a, b) not in seen
        seen.add((a, b))
        direct[mask(a, b, tests)] += 1

    actual = [dense(bag) for bag in (*local, direct)]
    assert read_cert(root / "valid.cert") == actual
    assert (len(seen), sum(actual[-1][1:]), sum(marginals(actual[-1]))) == (21600, 462, 480)
    assert sum(n for m, n in enumerate(actual[-1]) if m & (m - 1)) == 18
    assert (2, 60) in seen and mask(2, 60, tests) == 3

    forged = read_cert(root / "false-marginals.cert")
    bad8 = actual[0].copy()
    for bucket, delta in ((3, -1), (12, -1), (15, 1), (0, 1)):
        bad8[bucket] += delta
    assert forged[:3] == [bad8, *actual[1:3]]
    convolution = Counter()
    for j, k, ell in product(range(16), repeat=3):
        convolution[j & k & ell] += bad8[j] * actual[1][k] * actual[2][ell]
    assert forged[-1] == dense(convolution)
    assert [marginals(row) for row in forged] == [marginals(row) for row in actual]
    assert sum(forged[-1][1:]) == 459
    print("Python direct CRT matches Lean counts and confirms the same-marginals forgery")


if __name__ == "__main__":
    main()
