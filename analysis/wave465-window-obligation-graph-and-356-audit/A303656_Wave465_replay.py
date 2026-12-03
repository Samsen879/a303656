#!/usr/bin/env python3
"""Build the Wave 465 exact indexed frontier and replay bounded #356 controls."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import floor, lcm
from pathlib import Path
import re
import runpy
import subprocess
import sys

HERE = Path(__file__).resolve().parent
HEAD = 224201493278458
OLD_HEAD = 224201585006408
SCALE = 10**18


def pinned(root, entry):
    data = (root / entry["local"]).read_bytes()
    assert sha256(data).hexdigest() == entry["sha256"], entry["local"]
    return data.decode()


def checked_rows(root, graph):
    files = graph["local_inputs"]
    wave460 = files["comparison_replay"]
    pinned(root, wave460)
    args = sys.argv
    try:
        sys.argv = [wave460["local"], str(root)]
        old_frontiers = tuple(runpy.run_path(str(root / wave460["local"]))["frontier"]())
    finally:
        sys.argv = args

    w292 = pinned(root, files["w292_windows"])
    numeric = {}
    for line in w292.splitlines():
        s, z, h3, h5, tail, pay, cap = map(Fraction, line.split())
        assert all(x.denominator == 1 for x in (s, z, h3, h5, pay, cap))
        s, pay, cap = map(int, (s, pay, cap))
        assert s not in numeric and z == 2**(s-2)
        assert tail*10**24 == int(tail*10**24)
        assert OLD_HEAD + pay + 2 == cap
        numeric[s] = pay, cap
    assert list(numeric) == list(range(57, 78))

    proof = pinned(root, files["w464_proof"])
    new_block = {}
    for line in proof.splitlines():
        if re.fullmatch(r"\d{2} +\d+ +\d+ +\d+", line):
            s, pay, old, new = map(int, line.split())
            assert s not in new_block and (pay, old) == numeric[s]
            assert HEAD + pay + 2 == new and old - new == OLD_HEAD - HEAD
            new_block[s] = new
    assert list(new_block) == list(range(57, 73))

    originals = {}
    for key, source in (("w464_root", "#3298"), ("w463_root", "#3294"),
                        ("w462_root", "#3291"), ("w461_root", "#3286")):
        content = pinned(root, files[key])
        pattern = r"both original ledgers, s (\d+) .* one payment (\d+) two reserves 2 strict numerator (\d+) old (\d+)"
        matches = re.findall(pattern, content)
        if source == "#3286":
            # Its output uses a distinct one-row schema.
            assert not matches
            assert re.search(r"\b7726349\b", content) and re.search(r"\b224201501004809\b", content)
            matches = [("77", "7726349", "224201501004809", "224201592732759")]
        for s, pay, cap, old in (map(int, x) for x in matches):
            assert s not in originals and (pay, old) == numeric[s]
            assert cap == HEAD + pay + 2
            originals[s] = (2**s, cap, cap, source)
    assert sorted(originals) == list(range(57, 78))
    assert {s: originals[s][1] for s in new_block} == new_block
    return old_frontiers, originals


def winner_table(old, extras, col):
    grouped = {}
    for row in (*old, *extras):
        grouped.setdefault(row[0], []).append(row)
    best = SCALE
    out = []
    for e in sorted(grouped):
        winner = min(grouped[e], key=lambda x: (x[col], x[3]))
        if winner[col] < best:
            best = winner[col]
            out.append(winner)
    return out


def frontiers(root, graph):
    old, originals = checked_rows(root, graph)
    new = tuple(originals[s] for s in range(57, 73))
    later = tuple(originals[s] for s in range(73, 78))
    result = {}
    table = {}
    additional_verified = (
        (2**61,224203248213459,224203100170913,"#2458"),
        (2**61,SCALE,224202601167133,"#2464"),
        (2**63,224202375284334,224202319051060,"#2410"),
    )
    for col, previous in enumerate(old, 1):
        before = winner_table(previous, later, col)
        assert before == winner_table(previous, (*later,*additional_verified), col)
        previous = (*previous,*additional_verified)
        out = winner_table(before, new, col)
        assert [r[0] for r in out if r[3] == "#3298"] == [2**s for s in range(66, 73)]
        assert len(out) == 42
        assert out[0][0] == 79_000_000 and out[-1][col] == 224201501004809
        assert [r[0] for r in out] == sorted(set(r[0] for r in out))
        assert all(a[col] > b[col] for a,b in zip(out,out[1:]))
        assert next(r for r in out if r[col] <= 224202050000000) == originals[66]
        assert next(r for r in before if r[col] <= 224202050000000)[0] == 2**67
        for s in range(57, 73):
            actual = max((r for r in before if r[0] <= 2**s), key=lambda r: r[0])
            # Check independently with the literal definition of the envelope.
            assert actual[col] == min(r[col] for r in (*previous,*later) if r[0] <= 2**s)
            table.setdefault(s, [originals[s][col]]).extend(
                (actual[3], actual[col], actual[col]-originals[s][col]))
        assert table[66][3*col] == (80796055,42020872)[col-1]
        result[col] = out
    assert [r[0] for r in result[1]] == [r[0] for r in result[2]]
    print("All 16 exact comparisons. Positive gain improves the indexed envelope.")
    print("s   #3298 numerator    safe incumbent / gain    physical incumbent / gain")
    for s, record in table.items():
        print(s, record[0], *(f"{pr} {cap} {gain:+d}" for pr,cap,gain in (record[1:4],record[4:7])))
    print()
    print("Merged indexed Pareto envelope. For X >= 2^e.")
    print("e   safe numerator / source   physical numerator / source")
    for safe, physical in zip(result[1],result[2]):
        print(safe[0], safe[1], safe[3], physical[2], physical[3])


def endpoint_controls():
    # Labels are addresses first, shift values second. The repeated 28 is literal.
    labels = [(c,d,3**c+5**d) for c,d in ((1,2),(3,0),(0,0),(2,0))]
    assert [a for _,_,a in labels].count(28) == 2
    for X, census in ((Fraction(401,4),100),(Fraction(201,2),101),(Fraction(403,4),101)):
        assert floor(2*X)-floor(X) == census and abs(X-census) <= Fraction(1,2)
        for _,_,sigma in labels:
            L,U = X-sigma,2*X-sigma
            assert U-L == X and floor(U)-floor(L) == census
            integers = [m for m in range(floor(L),floor(U)+2) if L < m <= U]
            assert len(integers) == census
    print("Native denominator controls at X=401/4, 201/2, 403/4: 100, 101, 101; duplicate 28 retained.")


def orbit(start, step, modulus):
    seen = [start]
    current = start*step % modulus
    while current != start:
        seen.append(current)
        current = current*step % modulus
    return seen


def historical():
    # #356, phase (1,0). Build native clocks by iteration and do literal joins.
    def cycles(p):
        return orbit(3,9,p), orbit(1,pow(5,18,p),p)

    periods = [(11,5,5),(151,25,25),(71,35,5),(131,65,65),(491,49,245)]
    assert [(p,*map(len,cycles(p))) for p,_,_ in periods] == periods
    grid = list(product(range(25), repeat=2))
    def block(p):
        a,b = cycles(p)
        return [(a[x%len(a)]+b[y%len(b)])%p for x,y in grid]
    labels = tuple(zip(block(11),block(151)))
    shapes = list(product((1,5,25), repeat=2))
    addresses = [[y%s+s*(x%r) for x,y in grid] for r,s in shapes]

    def profile(target11, target151):
        live = [k for k,(a,b) in enumerate(labels) if a != target11 and b != target151]
        counts = [Counter(row[k] for k in live) for row in addresses]
        return tuple(counts[3][x] for x in range(5)), tuple(max(c.values()) for c in counts)
    anchor = profile(10,0)
    assert anchor == ((120,95,95,95,120),(525,120,24,120,25,5,24,5,1))
    assert len({profile(i,j) for i,j in product(range(11),range(151))}) == 313
    print("#356: 313 profiles over 1661 literal anchor pairs; native stripe counts", anchor[0])
    for p,raw_n,join_n,want in ((71,4,100,Fraction(4,175)),
                               (131,33,760,Fraction(152,21125)),
                               (491,28,2935,Fraction(587,300125))):
        a,b = cycles(p)
        U,V = lcm(len(a),25),lcm(len(b),25)
        raw = Counter((x+y)%p for x,y in product(a,b))
        joint = Counter((a[x%len(a)]+b[y%len(b)])%p for x,y in product(range(U),range(V))
                        if labels[25*(x%25)+y%25][0] != 10
                        and labels[25*(x%25)+y%25][1] != 0)
        assert max(raw.values()) == raw_n and max(joint.values()) == join_n
        assert Fraction(join_n,U*V) == want
        if p == 71:
            assert want > Fraction(raw_n,len(a)*len(b))*Fraction(21,25)
        print(f"#356 row {p}: raw {Fraction(raw_n,len(a)*len(b))} joined {want}; rectangle {U} x {V}")

    a,b = orbit(3,81,841),orbit(1,pow(5,18,841),841)
    pos25 = orbit(3,81,25)
    assert len(pos25) == 5 and set(pos25).isdisjoint({-x%25 for x in pos25})
    assert pow(5,18,25) == 0 and len(a) == len(b) == 203
    assert max(Counter((x+y)%841 for x,y in product(a,b)).values()) == 87
    minus = Counter((y-x)%841 for x,y in product(a,b))
    assert minus[4] == max(minus.values()) == 87
    count = sum(t==3 and w[0]!=10 and w[1]!=0
                for t,w in zip((pos25[x%5] for x,_ in grid),labels))
    assert count == 120 and sum(anchor[0]) == 525
    observed = Fraction(count*minus[4],(25*203)**2)
    assert observed == Fraction(87,5*203**2)*Fraction(24,25)
    assert observed > Fraction(87,5*203**2)*Fraction(21,25)
    print("#356 actual sign join: target (3 mod 25, 4 mod 841),", count*minus[4],
          "surviving hits", observed, "conditional 24/25, unconditional 21/25")


def check_graph(graph):
    ids = {x["id"] for x in graph["nodes"]}
    assert len(ids) == len(graph["nodes"])
    edges = graph["edges"]
    assert all(e["from"] in ids and e["to"] in ids for e in edges)
    successors = {v: [] for v in ids}
    for edge in edges:
        if edge["kind"] in {"requires","inherits","proves"}:
            successors[edge["from"]].append(edge["to"])
    stack, done = set(), set()
    def dfs(v):
        assert v not in stack, v
        if v not in done:
            stack.add(v)
            for u in successors[v]:
                dfs(u)
            stack.remove(v)
            done.add(v)
    for node in ids:
        dfs(node)
    assert {"scope.class8", "scope.pointwise", "scope.limsup"} <= ids


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE)
    parser.add_argument("--w464-full", action="store_true", help="Replay all sixteen underlying directed rows")
    args = parser.parse_args()
    root = args.root.resolve()
    graph = json.loads((HERE / "A303656_Wave465_graph.json").read_text())
    check_graph(graph)
    frontiers(root, graph)
    print()
    endpoint_controls()
    historical()
    if args.w464_full:
        inputs = graph["local_inputs"]
        for k in ("w464_code","w464_root","w464_scores"):
            pinned(root, inputs[k])
        replay = subprocess.run([sys.executable,"-I","-B",
                                 str(root / inputs["w464_code"]["local"]),str(root),
                                 "--scores",str(root / inputs["w464_scores"]["local"])],
                                check=True, capture_output=True)
        assert replay.stdout == (root / inputs["w464_root"]["local"]).read_bytes()
        print("#3298 all sixteen underlying rows: byte-identical published exact stdout.")


if __name__ == "__main__":
    main()
