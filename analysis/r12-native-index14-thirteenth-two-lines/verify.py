import ast
import sys
from hashlib import sha256
from pathlib import Path

source = Path(sys.argv.pop(1))
base = Path(sys.argv[-1])
assert sha256(source.read_bytes()).hexdigest() == 'f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916'
pins = {
    "replay.py": "bb4e27f261272c3e986d8712aba45461ff90b5120e5bc5b8910dc1839c2d5d0a",
    "frozen/ramified.py": "277f20025fb32d7680c535985fa05588c589bcbc7a845840b0ed08a2f75b0d40",
    "frozen/final_cpp_canonical.json":
        "9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463",
}
for name, expected in pins.items():
    assert sha256((base / name).read_bytes()).hexdigest() == expected

tree = ast.parse(source.read_text())
for i, node in enumerate(tree.body):
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'groups' for t in node.targets):
        tree.body = tree.body[:i]
        break
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
        f = node.value.func
        if isinstance(f, ast.Name) and f.id == "run":
            tree.body = tree.body[:i]
            break
exec(compile(tree, str(source), "exec"))

raw, F = build(14)
line = lambda j: (1,2+5*j,j,0)
packet = linepacket(raw,line)
a = line(0)
parent = raw(a, O, 2)[1]
old = []
for j in range(p):
    y = raw(line(j), O, 2)[1]
    assert len(F(y, p**2)) == 33 and not any(F(y, p**2))
    old.append((y, (2672-(j==9))*p**29, (322202-(j==9))*p**30))
assert len({y for y, _, _ in old}) == 11
assert r.digest(sorted(old)) == (
    "25c9d5019dea78ec397a71cc942f939949a3d2c776bc834f926319ed519064e0"
)

for level, v, proof in [
    (13, (1453189902,3872199,714528,140118,6171), None),
    (12, (1016093385,164385,30592,5896,847), ([(15,1)],4)),
]:
    y = raw(a, v, level)[1]
    assert tuple(t % p**2 for t in y) == parent
    assert len(F(y, p**level)) == 33 and not any(F(y, p**level))
    assert ambient(F, tuple(t % p**12 for t in y))[1] == proof

ones = []
for j, v in enumerate([
    (98787573,40290898,9641941,1728694,126052),
    (2156091264,52588279,322903,51755,27),
    (119424565,51589740,10935023,2216731,51301),
    (808831772,388118925,93095147,16233052,1409584),
    (164737622,77217352,17401232,3174490,266834),
], 1):
    al = line(j)
    y = raw(al, v, 13)[1]
    x = tuple(t % p**12 for t in y)
    key = raw(al, O, 2)[1]
    assert tuple(t % p**2 for t in x) == key
    assert len(F(y, p**13)) == 33 and not any(F(y, p**13))
    assert ambient(F, x)[0] is not None
    ones.append((al, key, x, 1, p**5))
assert r.digest(sorted(ones)) == (
    "07757090efb9e7c1e5543d042daff1228e627e395cdd97bc93224a60574d14e5"
)

print('Original 33-row controls, all five point fibers, and parent ledger digest PASS', flush=True)

def modp(row):
    return tuple(t % p for t in row)

live = {modp((10-4*k,1+4*k,1+5*k,k,0)) for k in range(p)}
dead = {modp((7-4*k,6+4*k,5*k,k,7)) for k in range(p)}
assert not live & dead
Q = packet(0)
seen = {}

for v, N, P, *_ in blocks(lambda x: modp(Q(x)), 5):
    B = r.Frame(r.jacobian(P, v, 6), 5)
    K = B.right

    def carry(w):
        return r.matvec(B.left, r.divide(Q(r.shift(v, N, w)), p))

    quadratic = {e:c for e,c in P.items() if sum(e) == 2}

    def hom(z):
        return r.matvec(B.left, val(quadratic, r.lin(K, z, 5), 6))

    HP, _ = r.interpolate(hom, len(K), 2)
    units = [hom(r.unit(len(K), j)) for j in range(len(K))]
    for w, NN, *_ in blocks(carry, len(N)):
        for q in product(range(p), repeat=len(NN)):
            v0 = r.shift(v, N, r.shift(w, NN, q))
            active = modp(v0)
            if active not in live | dead:
                continue
            assert active not in seen
            ctl={k:set() for k in ('checked9','checked','checked11','c12','c13')}
            ctl.update(stats=Counter(),n9=0,n10=0,n11=0,n12=0,n13=0,control=False)
            zero8(Q,B,v0,raw,F,a,ctl,HP,units,set())
            seen[active] = ctl['n12'],ctl['n13']
            print(active, seen[active], flush=True)

assert set(seen) == live | dead
assert all(seen[v] == (p**33, 21*p**34) for v in live)
assert all(seen[v] == (0, 0) for v in dead)
for keys, expected in [
    (live, "83e936fd9a510c322e5a14809d9784b6fabe0ee7a0be2bc1cf0d85a2c8817221"),
    (dead, "3e8b32e2526badccba835ada1e525c1a1817f1d79591f5fb9177f633f04ec80e"),
]:
    h = r.digest(sorted((v, *seen[v]) for v in keys))
    assert h == expected
    print(h)
