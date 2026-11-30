from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from json import loads
from math import factorial, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def source_pins():
    source_map = loads((HERE / "source-map.json").read_text())
    pr_metadata = loads((HERE / "pr-metadata.json").read_text())
    heads = {entry["number"]: entry["head_sha"] for entry in pr_metadata}
    for entry in source_map["sources"]:
        if entry["pr"] in heads:
            assert entry["head"] == heads[entry["pr"]], entry
        data = (HERE / entry["local_path"]).read_bytes()
        header = f"blob {len(data)}\0".encode()
        assert sha1(header + data).hexdigest() == entry["git_blob"], entry
    print("frozen Git blobs", len(source_map["sources"]))


def norm(q):
    squares = Counter(a * a % q for a in range(q))
    counts = Counter()
    for a, a_count in squares.items():
        for b, b_count in squares.items():
            counts[(a + b) % q] += a_count * b_count
    return [F(counts[a], q) for a in range(q)]


def phases_and_support():
    # Compare the literal #367 candidate filter with raw norm support.
    dyadic = {q: norm(q) for q in (8, 64, 128, 256)}
    ternary = {q: norm(q) for q in (27, 81)}
    lift = {0: 8, 1: 1, 2: 2, 4: 4, 5: 5}
    for q in (64, 128, 256):
        for x in lift.values():
            assert all(dyadic[q][y] == 2 for y in range(x, q, 64))
    phases = list(product(range(2), range(18)))
    lists = set()
    total = 0
    for r in range(216):
        eligible = []
        for c, d in phases:
            x, y = (r - 3**c - 5**d) % 8, (r - 5**d) % 27
            frozen = bool((1, 2, 2, 0, 1, 2, 0, 0)[x] and (y % 3 or y in (9, 18)))
            t3 = [ternary[q][z] for q in (27, 81) for z in range(y, q, 27)]
            from_norm = bool(dyadic[8][x] and all(value == F(4, 3) for value in t3))
            assert frozen == from_norm
            if frozen:
                eligible.append((c, d))
                for low_v in range(8):
                    residues = {(r - pow(3, c + 2*u, 64) - pow(5, d + 18*low_v, 64)) % 64
                                for u in range(8)}
                    assert residues == set(range(x, 64, 8)) and lift[x] in residues
        assert eligible
        lists.add(tuple(eligible))
        total += len(eligible)
    assert len(lists) == 114
    print("raw low norm controls", 216 * 36, "phase tests;", total, "eligible;", len(lists), "lists")


def cycle(a, q):
    sequence = []
    value = 1 % q
    while value not in sequence:
        sequence.append(value)
        value = value * a % q
    return sequence[sequence.index(value):]


def native_profile(q):
    counts = Counter((a + b) % q for a, b in product(cycle(3, q), cycle(5, q)))
    local = norm(q)
    return [sum(weight * local[(r - label) % q] for label, weight in counts.items())
            / sum(counts.values()) for r in range(q)]


def projection_and_joint_weights():
    small, large = native_profile(24), native_profile(120)
    assert large != [small[r % 24] for r in range(120)]
    assert [sum(large[r::24]) / 5 for r in range(24)] == small
    gain = sum(x*x for x in large)/120 - sum(x*x for x in small)/24
    assert gain == sum((value-small[r % 24])**2 for r, value in enumerate(large))/120 == F(11,288)
    # 25 and 13 are split. Use the two original label shifts on both factors.
    p, q = 25, 13
    raw_p, raw_q = norm(p), norm(q)
    s, t = 3**2 + 5**5, 3**4 + 5**23
    actual, independent_label_mix = [], []
    for a, b in product(range(p), range(q)):
        a0, a1 = raw_p[(a-s) % p], raw_p[(a-t) % p]
        b0, b1 = raw_q[(b-s) % q], raw_q[(b-t) % q]
        actual.append((a0*b0 + 2*a1*b1)/3)
        independent_label_mix.append((a0 + 2*a1)*(b0 + 2*b1)/9)
    assert actual != independent_label_mix
    moment = sum(v**-2 for v in actual)/(p*q)
    product_moment = prod(sum(x**-2 for x in ks)/len(ks) for ks in (raw_p, raw_q))
    assert moment <= product_moment <= prod((1-F(3,4*l))/(1-F(1,l))**2 for l in (5,13))
    print("exact projection gain", gain, "joint inverse square moment", moment, "<=", product_moment)


def numerical():
    # Replay the increment identity at rational inputs, including its equality case.
    for i in range(1, 50):
        u = F(i, 50)
        t = 1-u
        for v in (F(0), t*t, t, F(1), F(23,7)):
            diff = v/(v+t*t)-v/(v+1)
            ceiling = u/(2-u)
            assert (ceiling-diff)*(v+1)*(v+t*t) == ceiling*(v-t)**2
            assert diff <= ceiling <= u
            assert (diff == ceiling) == (v == t)
    P = (7,19,31,11,71)
    delta = prod(1-F(1,p) for p in P)
    assert delta == F(2268000,3220063)
    old_q = (3,3,5,5,7)  # #166 ordinary moves, reversed to extension order
    old_seed_factors = prod(1+F(p-q,p*p*(q-1)) for p,q in zip(P,old_q))
    full_ceiling = F(1134736,10**6)
    K = full_ceiling/old_seed_factors
    assert K == F(15007470831624601,14371504259765625)
    inverse = K*delta*F(315*5,1095)
    assert inverse == F(3131932635744,2960479184375) < F(9,8)
    # Bound e^(45/32) by e^(3/2), using e < 11/4 via the series and geometric tail.
    assert sum(F(1,factorial(k)) for k in range(5))+F(1,100) < F(11,4)
    assert F(45,32) < F(3,2) and F(11,4)**3 < 25

    # With N=384, log T=2^N log 2, w=log T/(2 log 3).
    # 3<4 yields w>2^(N-2), and w<2^N. Also sqrt(T)>2^N.
    N = 384
    order_coefficient = F(105,2)*(4*(5+2*N)+5)
    assert 2**(N-1)>N and order_coefficient<2**18
    assert 864*order_coefficient<2**28
    assert 2*F(9,8)*216*5<2**12
    a=F(1,2**160)
    split_loss = 2**(12+5*N//16)*2*a
    haar_loss = 864*order_coefficient*F(1,2**N)/a**2
    assert split_loss == F(1,2**27) and haar_loss < F(1,2**36)
    budget = split_loss + F(1,2**36)
    assert budget == F(513,68719476736) and budget*10**6 < F(7466,10**6)
    old = (F(224885250841757,10**18),F(227577731963248,10**18))
    for b, limit in zip(old, (224893,227586)):
        assert b+budget < F(limit,10**9)
        print("strict ppm bound", (b+budget)*10**6, "<", F(limit,10**3))
    print("inverse moment bound", inverse, "added probability budget", budget)


if __name__ == "__main__":
    source_pins()
    manifest = HERE / "manifest.json"
    if manifest.exists():
        for entry in loads(manifest.read_text())["files"]:
            data = (HERE / entry["path"]).read_bytes()
            assert len(data) == entry["bytes"]
            assert sha256(data).hexdigest() == entry["sha256"], entry
    phases_and_support()
    projection_and_joint_weights()
    numerical()
