from ast import literal_eval
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
pins = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "verify_axes.py": "f3093ab854e955aa8bd15d6e84f62e4d6536efb47d0397fef4ffb6de5869b364",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
    "compact_origin_certificate.py": "5fb789fa3101032aae095e337273e8fd9b17a96d58893e0e86c961705c38d15d",
}
for name, digest in pins.items():
    assert sha256((root / name).read_bytes()).hexdigest() == digest
q = run_path(str(root / "verify_axes.py"))
B, C, A, S, E, F, I = [q[k] for k in "B C A S E F I".split()]
minus = run_path(str(root / "compact_origin_certificate.py"))["atoms"]
plus = [(int(x, 16), k) for x, k in
        literal_eval((root / "compact_stock.txt").read_text())]

def div(x, y):
    a, r = divmod(x, y)
    assert r == 0
    return a

def move(x, N, stock, up, down):
    assert set(up).isdisjoint(down)
    assert all(stock[i][1] == 1 for i in up + down)
    u, v = [prod(stock[i][0] for i in ix) for ix in (up, down)]
    assert x % v == 0 and div(N, x) % u == 0
    return div(x * u, v)

def gaussian(x, y, r, s):
    return 2*(x*r-y*s), 2*(x*s+y*r)

row = q["axes"][1]
a0 = int(row["a_hex"], 16)
d0 = row["q"] * 3**21179 * prod(q["phi_at_3"](i) for i in row["J"])

for tag, au, av, du, dv, h in (
    (4193723995, (94,141), (93,128,129), (2,), (6,14,18,24), 105),
    (267103771, (64,106), (32,65,81), (4,29), (22,24), -645),
):
    a = move(a0, A, minus, au, av)
    d = div(move(d0, S, plus, du, dv)*3**max(h,0), 3**max(-h,0))
    b, t = div(A,a), div(S,d)
    assert div(a,3**22610)%3 and div(d,3**(21179+h))%3
    L, R = b-13*a, t-13*d
    x, y = div(3*L+2*R,26), div(3*R-2*L,26)
    U = B+2*(x*x+y*y)
    assert 26*U == 169*(a*a+d*d)+b*b+t*t
    assert (U%64,U%3,U%2**32) == (27,2,tag)
    assert B*B+25 < U*U+25 <= 2*(B*B+25)
    g = gaussian(x,y,x+3*a+2*d,y-2*a+3*d)
    w = gaussian(x+3*a,y-2*a,x+2*d,y+3*d)
    assert sum(z*z for z in g) == U*U-B*B
    assert sum(z*z for z in w) == U*U-C*C
    assert tuple(r-s for r,s in zip(w,g)) == (24*a*d,10*a*d)

    got = []
    for j,p in enumerate(F,1):
        vals = [(U*U-pow(3,e,p*p))%(p*p) for e in E]
        base = {i for i,z in enumerate(vals,1) if z%p == 0}
        high = {i for i,z in enumerate(vals,1) if z == 0}
        if base == {i for i in range(1,8) if (i&j).bit_count()&1} and not high:
            got.append(p)
        if tag == 267103771 and p == 53:
            assert base == {1,3,4,6} and high == {6}
    assert all((U*U-pow(3,e,p))%p for p in I for e in E)
    if tag == 4193723995:
        assert got == [73,29,53,956353]
        assert sha256(format(U,"x").encode()).hexdigest() == (
            "ca933a9d2cb70c99c9c26cbcceeaabcba69ee23e4cfc8a078f7a0d0d7a546b8d")
    else:
        assert got == [73,29,956353]
        period = 14291285621425582770
        assert period%3 == 0 and all(pow(9,period,p*p)==1 for p in got)
        assert all(pow(9,period,p)==1 for p in I)
        assert pow(9,period,53**2)==1+53*50 and U%53**2==107
        assert 50*(169*d*d-t*t)*pow(26,-1,53)%53==16
        assert [j for j in range(53) if any(
            ((107+53*16*j)**2-pow(3,E[i-1],53**2))%53**2 == 0
            for i in (1,3,4,6))] == [0,20,49,51]
    print(tag, (22610,21179+h), got)
