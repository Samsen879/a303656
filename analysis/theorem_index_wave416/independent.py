#!/usr/bin/env python3
"""Independent finite-panel literal H91 parity, using the prior root routine."""
from ast import Assign, Name, literal_eval, parse
from collections import Counter
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
CENTRE = (-332904757, 333015868)
RIGHT = (-335174675, 330745950)
LEFT = (-335174676, 330745949)
WIDTH = 665920626
SCALE = 10**15
TARGETS = (
    (CENTRE, 586413643, 586413615),
    (RIGHT, 586413718, 586413690),
    (LEFT, 586413719, 586413691),
)


def pinned(name, digest):
    data = (HERE / name).read_bytes()
    assert sha256(data).hexdigest() == digest, name
    return data


old = run_path(str(HERE / "roots.py")) if pinned(
    "roots.py", "f78f25c309b4d17614b5ced3cd2668c616f6fe2cc1e3ea4e1ac137dc679d626c"
) else {}
power, mul, unit = old["power"], old["mul"], old["UNIT"]
join = old["join"]


def w(z):
    return (100*z*z+36)*z*z+5


def powers_at(R, M, k, modulus):
    exponent = 2*(R+M*k)
    base = unit if exponent >= 0 else (unit[0], -unit[1])
    return power(base, abs(exponent), modulus)


def extend(R, M, p, residue, modulus, depth):
    scale, precision = p**depth, p**(depth+1)
    u, z = powers_at(R, M, residue, precision)
    g, h = power(unit, 2*M*modulus, precision)
    assert (g % scale, h % scale) == (1, 0)
    assert 0 <= residue < modulus
    value = w(z) % precision
    assert value % scale == 0
    dz = ((g-1)//scale)*z + (h//scale)*u
    slope = (400*z**3+72*z)*dz % p
    assert slope
    # A signed backwards step confirms the use of the actual orbit.
    previous = mul((u, z), (g, -h), precision)[1]
    assert (w(previous)-value) % precision == (-slope*scale) % precision
    digit = (-(value//scale)*pow(slope, -1, p)) % p
    lifted = residue + modulus*digit
    assert w(powers_at(R, M, lifted, precision)[1]) % precision == 0
    return lifted


def components(periods):
    # Test the row graph directly using every actual period.
    group = {p: p for p in periods}

    def representative(p):
        while group[p] != p:
            p = group[p]
        return p

    for p, period in periods.items():
        for q, other in periods.items():
            if q > p and gcd(period, other) != 1:
                group[representative(q)] = representative(p)
    return {frozenset(q for q in periods if representative(q) == p)
            for p in periods if representative(p) == p}


def survivors(rows, lo, hi):
    # Expand by the first chosen nonconstant atom, on original rows.
    ranked = []
    for p, (period, roots, first) in rows.items():
        mod = period*p
        atoms = tuple((a, period, -1) for a in sorted(roots))
        atoms += tuple((a, mod, +1) for a in sorted(first))
        ranked.append((period, mod, roots, first, atoms))
    ranked.sort(key=lambda row: -row[1])
    stats = Counter()

    def visit(start, a, m):
        qlo, qhi = -((a-lo)//m), (hi-a)//m
        count = qhi-qlo+1
        if count <= 0:
            return 0
        if start == len(ranked):
            return count
        if count <= 3:
            stats[count] += 1
            return sum(all(k % period not in roots or k % mod in first
                           for period, mod, roots, first, _ in ranked[start:])
                       for q in range(qlo, qhi+1) for k in (a+m*q,))
        stats[0] += 1
        total = count
        for j in range(start, len(ranked)):
            for b, mod, sign in ranked[j][4]:
                node = join(a, m, b, mod)
                if node is not None:
                    total += sign*visit(j+1,*node)
        return total

    return visit(0, 0, 1), tuple(stats[t] for t in range(4))


def positive_depths(R, M, cells, k):
    vals = {}
    for p, (T, roots, _) in cells.items():
        value = w(powers_at(R, M, k, p**4)[1]) % p**4
        assert value
        depth = 0
        while value % p == 0:
            value //= p
            depth += 1
        assert (depth > 0) == (k % T in roots)
        if depth:
            vals[p] = depth
    return vals


def main():
    source = pinned("base_plane_verify.py",
        "c2bb20cafe56260538ed6d7effed32f68f7f690e59ef4a0a9559c0f12a7cd67c")
    pinned("verify.py",
        "5b5c9761822afdbc707cf51290a250ffd69d44d3ec2797a380fef6559062f250")
    literals = {}
    for node in parse(source).body:
        if isinstance(node, Assign) and len(node.targets) == 1:
            name = node.targets[0]
            if isinstance(name, Name) and name.id in ("R", "M"):
                literals[name.id] = literal_eval(node.value)
    R, M = literals["R"], literals["M"]
    cells = old["algebraic_rows"](R, M)
    rows, branches = {}, []
    at_depth3 = {}
    hull_lo, hull_hi = LEFT[0], CENTRE[1]
    for p, (T, roots, frozen) in sorted(cells.items()):
        first = set()
        for a, stored in zip(roots, frozen):
            b = extend(R,M,p,a,T,1)
            c = extend(R,M,p,b,T*p,2)
            d = extend(R,M,p,c,T*p**2,3)
            assert b % p == stored and b % T == a
            first.add(b)
            m, m4 = T*p**2, T*p**3
            below = d+m4*((hull_hi-d)//m4)
            above = below+m4
            assert below < hull_lo <= hull_hi < above
            start = hull_lo + (c-hull_lo) % m
            if start <= hull_hi:
                indices = tuple(range(start, hull_hi+1, m))
                branches.append((p, a, b, c, m, start, len(indices), below, above))
                for k in indices:
                    assert k not in at_depth3
                    at_depth3[k] = p
        assert len(first) == len(roots)
        rows[p] = T, frozenset(roots), frozenset(first)
    old_periods = {p: T*p if p in (839,25799) else T for p,(T,*_) in rows.items()}
    new_periods = {p: T*p for p,(T,*_) in rows.items()}
    groups = components(new_periods)
    assert len(groups) == 92 and groups == components(old_periods)
    assert len(branches) == 10 and len(at_depth3) == 30
    assert Counter(at_depth3.values()) == {823:19,839:5,1439:2,2203:1,3547:2,3947:1}
    print("3257 panel primes, 103 rows, 221 root/first-lift pairs, 92 unchanged row components.")
    print("All 221 depth-four classes miss the inclusive hull.")
    for branch in branches:
        print("Branch (p, root, lift2, lift3, period3, first, count, below4, above4)", *branch)
    already = {}
    for k, p3 in sorted(at_depth3.items()):
        vals = positive_depths(R, M, cells, k)
        assert {p for p,v in vals.items() if v==3} == {p3}
        for p,v in vals.items():
            T, roots, first = rows[p]
            assert (v>=2) == (k % (T*p) in first)
        block = {p for p,v in vals.items() if v==1}
        if block:
            already[k] = block
        print("Literal", k, sorted(vals.items()), "previous failure" if block else "subtract one")
    assert already == {-2165118:{2203}, 324444950:{6163}}

    def direct_support(k):
        return all(v % 2 == 0 for v in positive_depths(R, M, cells, k).values())

    small = range(-29, 48)
    checked = sum(direct_support(k) for k in small)
    assert survivors(rows,small.start,small.stop-1)[0] == checked
    assert survivors(rows,1,0)[0] == 0
    print("Independent small signed window control", small.start, small.stop-1, checked)
    entered, departed = LEFT[0], RIGHT[1]
    assert positive_depths(R,M,cells,entered) == {}
    assert positive_depths(R,M,cells,departed) == {15139:1}
    p = 15139
    assert w(powers_at(R,M,departed,p*p)[1]) % (p*p) == 4491*p
    print("Adjacent endpoint atoms", entered, "survives;", departed, "fails at 15139 to depth one.")

    inputs = old["prepare"](cells)
    integrated_rows = inputs[0]
    mean = old["comparator"](*inputs)
    weighted_centre = old["signed_sum"](integrated_rows,*CENTRE)[0]
    assert sha256(str(weighted_centre/WIDTH).encode()).hexdigest() == (
        "72a2bdabc10241d13c1f07fb16b05564558c4853f6bf85ab2a5017276acb4963"
    )
    weighted_left = old["signed_sum"](integrated_rows,*LEFT)[0]
    weighted_right = weighted_left - 1 + old["F"](1,15140)
    assert (weighted_left-WIDTH*mean)*SCALE//1 == 912148020791942
    assert (weighted_right-WIDTH*mean)*SCALE//1 == -87785929009907
    canonical = []
    for (lo,hi), optimistic, literal in TARGETS:
        assert hi-lo+1 == WIDTH
        found, stats = survivors(rows,lo,hi)
        assert found == optimistic
        live = {k for k in at_depth3 if lo<=k<=hi}
        corrections = live-set(already)
        assert len(live) == 30 and len(corrections) == 28
        assert found-len(corrections) == literal
        canonical.append(f"{lo} {hi} {found} {len(live)} {len(corrections)} {literal}")
        print("CRT plan nodes", lo, stats)
    assert (TARGETS[0][2]-weighted_centre)*SCALE//1 == 853087515893473
    assert (TARGETS[1][2]-WIDTH*mean)*SCALE//1 == -6162928615570389
    assert (TARGETS[2][2]-WIDTH*mean)*SCALE//1 == -5162928615570389
    print("Literal minus integrated weighted sum, centre, floor at 10^15", 853087515893473)
    print("Literal minus integrated full-period comparator, right and left, floors at 10^15",
          -6162928615570389, -5162928615570389)
    print("Integrated weighted discrepancy, right and left, floors at 10^15",
          -87785929009907, 912148020791942)
    canonical.append("Exact literal parity and adjacent endpoint controls passed.")
    expected = pinned("3087-published.log",
        "4f2418d43080e45453ececdbdd8349d50e9087180a0c209304aa3a1bb4fbf7c4")
    assert ("\n".join(canonical)+"\n").encode() == expected
    print("\n".join(canonical))


if __name__ == "__main__":
    main()
