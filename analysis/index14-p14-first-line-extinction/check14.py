from pathlib import Path
from hashlib import sha256
from collections import Counter
import sys

base = Path(sys.argv[1]).resolve()
j0 = int(sys.argv[2])
arg = sys.argv[3] if len(sys.argv) > 3 else ""
line2 = arg == "line2"
assert not line2 or j0 == 2
target = tuple(map(int, arg.split(","))) if arg and not line2 else None
sample = j0 == 0 and target == (10,1,1,0,0) and "--two" in sys.argv

b = (base/"fourteenth.py").read_bytes()
assert sha256(b).hexdigest() == (
    "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697"
)
sys.argv = ["fourteenth.py", *[str(base/f) for f in (
    "thirteenth.py twelfth.py rankzero_sixth.py rankzero_seventh.py "
    "eighth.py ninth.py tenth.py eleventh.py base205").split()]]
s = b.decode().split("\nassert len(last)==",1)[0]
ledger14, types14, packets14 = [], Counter(), []

def swap(a,b):
    global s
    assert a in s,a
    s = s.replace(a,b,1)

def visit(Q,B,v,raw,F,a,ctl,H2,units,checked8):
    key = tuple(t%p for t in v)
    if target is not None and target != key:
        return
    if line2:
        vline = tuple((x+key[3]*d)%p for x,d in
                      zip((8,7,9,0,5),(7,4,5,1,0)))
        if vline != key:
            return
    old = [ctl[f"n{e}"] for e in (12,13,14)]
    zero8(Q,B,v,raw,F,a,ctl,H2,units,checked8)
    ledger14.append((key, *[ctl[f"n{e}"]-n
                           for e,n in zip((12,13,14),old)]))

def controls(raw,F):
    fixtures = [
        ((1,2,0,0),(209495900910,119111268,21957893,4315949,6171),14,0),
        ((1,2,0,0),(251395645148,3872199,714528,140118,6171),13,1),
        ((1,12,2,0),(233234964982,101444338992,322903,51755,27),13,6),
    ]
    M = 11**14
    for a,v,e,c in fixtures:
        x = raw(a,v,e)[1]
        f = F(x,M)
        assert len(f)==33 and all(t%11**e==0 for t in f)
        assert f[15]==c*11**13
        y = tuple(t%11**13 for t in x)
        f = F(y,M)
        cols = [r.divide(tuple((b-z)%M for b,z in
                zip(F(r.add(y,r.unit(32,i),11**13),M),f)),11**13)
                for i in range(32)]
        q = r.divide(f,11**13)
        assert r.Frame(list(zip(*cols)),32).rank==27
        assert r.Frame(list(zip(*cols,q)),33).rank==27+bool(c)
        print("control",r.digest(x),e,0 if c else 11**5)

swap("exec(s)", """s=s.replace('else (0,1,6)):', 'else (j0,)):')
s=s.replace('groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)',
            'groups=(2,)')
s=s.replace('                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)',
            '                    visit(Q,B,v1,raw,F,a,ctl,H2,units,checked8)')
exec(s)""")
swap('    ctl["n14"] += n*p**(25-3*B.rank-2*D.rank-H.rank)', '''
    weight=p**(25-3*B.rank-2*D.rank-H.rank)
    ctl["n14"]+=n*weight
    deg=max(map(sum,P),default=-1)
    J=r.Frame(r.jacobian(P,(0,)*d,m),d)
    typ=(B.rank,D.rank,H.rank,d,deg,J.rank,n,weight)
    types14[typ]+=1
    if line2:
        assert typ==(1,0,1,11,1,2,0,p**21)
        assert val(P,(0,)*d,m)[3]==5
        assert all(c[3]==0 for e,c in P.items() if sum(e))
    if sample and types14[typ]==1:
        packets14.append((typ,q0,tuple(sorted(P.items()))))
        if len(packets14)==2:
            assert r.digest(packets14)==(
                "b8aaf82ce6e3d4ca56ed641233dab65c0821d24d2e80f753f6809fbef036673f"
            )
            controls(raw,F)
            print("packets",r.digest(packets14))
            raise SystemExit(0)
''')
exec(s)
assert len({row[0] for row in ledger14})==len(ledger14)==(
    11 if line2 else 1331 if target is None else 1)
h = r.digest(sorted(ledger14))
if line2:
    assert h=="66c902b3a8d92102b844c0f83f1abd614ca408dd280f9496a5b629b9da2e1038"
    assert types14=={(1,0,1,11,1,2,0,11**21):121}
print("index14",j0,h,sorted(types14.items()))
controls(raw,F)
