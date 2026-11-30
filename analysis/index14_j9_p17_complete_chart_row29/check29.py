import re, sys
from pathlib import Path
from hashlib import sha256

p16, p15, base = sys.argv[1:4]
def pinned(path, digest):
    b = Path(path).read_bytes()
    assert sha256(b).hexdigest() == digest
    return b.decode()

z = pinned(p16, "da53c4567ef892a5ebc60900695c69b80ac405b01d8377c5f8c049d6f23f8158")
pinned(p15, "3185bc88d1d852e8daa880a48f6e56a2c58be12055be41ca49b244a608aa06a5")
up = [
    ('"MOD = p**12"', '"MOD = p**13"'),
    ('nodes((1,)+(2,)*5,15)', 'nodes((1,)+(2,)*5,16)'),
    ('raw(line(e[0]),e[1:],16)', 'raw(line(e[0]),e[1:],17)'),
    ('t%p**16 for t in h', 't%p**17 for t in h'),
    ('len(C)==3432', 'len(C)==4719'),
    ('"range(1,8)"', '"range(1,9)"'),
    ('t%p**12 for t in c', 't%p**13 for t in c'),
    ('t%p**12 for t in f', 't%p**13 for t in f'),
    ('items())%p**11', 'items())%p**12'),
    ('"%p**11 for j"', '"%p**12 for j"'),
    ('raw(a,y,16)[0]', 'raw(a,y,17)[0]'),
]
m = re.search(r'^upgrade = """.*?^"""', z, re.M | re.S)
assert m
z = z[:m.end()] + "\nupgrade += " + repr(
    "for a0,b0 in " + repr(up) + ":\n assert a0 in s,a0\n s=s.replace(a0,b0)\n"
) + z[m.end():]

def patch(a, b):
    global z
    assert z.count(a) == 1, a
    z = z.replace(a, b)

patch("f,x = raw(a,v,16)", "f,x = raw(a,v,17)")
patch("\n    tail=ev(U,MOD)", "\n    hi=ev(U,MOD)\n"
      "    tail=tuple({e:c%p**12 for e,c in g.items() if c%p**12} for g in hi)")
patch("    if cert16:", "    certify29(ab,V,U,zz,chi,B,D,ev,hi,tail)\n    if cert16:")
patch('    print("N16",', '    check29()\n    print("N16",')

ledger = []
def certify29(ab, V, U, zz, chi, B, D, ev, hi, lo):
    p, m = 11, 11**13
    a, b = ab
    l1, l2 = (a+b+3)%p, (a+4*b-3)%p
    assert l1*l2 == 0 and lo[3] == {}
    c = (7*l1*l1 + 6*l2*l2)%p
    ex = {e:7*p*v%m for e,v in lo[2].items()}
    ex[0] = (ex.get(0,0)+c*p**12)%m
    assert hi[3] == {e:v for e,v in ex.items() if v}
    assert all(sum((e >> (6*j)) & 63 for j in range(chi,chi+4)) <= 1
               for g in V for e in g)
    Vz = substitute(V,zz)
    for i in range(4):
        e = tuple({0:1} if i==j else {} for j in range(4))
        w = zz[:chi] + plus(zz[chi:],e,p**7)
        v = plus(plus(U,substitute(V,w),1),Vz,-1)
        assert all(t%p**7==0 for f in plus(v,U,-1) for t in f.values())
        assert ev(v,m)[3] == hi[3]
    for i in D.pivots:
        e = tuple({0:t} if t else {} for t in B.right[i])
        assert ev(plus(U,e,p**9),m)[3] == hi[3]
    ledger.append((ab,7*bool(c),c))

def check29():
    assert len(ledger)==21
    assert {ab for ab,_,_ in ledger} == {
        (a,b) for a in range(11) for b in range(11)
        if (a+b+3)*(a+4*b-3)%11==0
    }
    assert [(ab,c) for ab,_,c in ledger if not c] == [((6,2),0)]
    h = r.digest(sorted(ledger))
    assert h == "7c10ce7c7b4e0310a27dc2b87a5208b4096e340805b6a2538598e1c96f3fb57d"
    print("row29",len(ledger),h)

sys.argv = [p16,p15,base]
exec(z)
