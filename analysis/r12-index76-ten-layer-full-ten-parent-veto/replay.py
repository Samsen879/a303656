from functools import lru_cache
from hashlib import sha1
from itertools import product
from pathlib import Path
import sys

prev,old,base = sys.argv[1:]
src = Path(prev).read_bytes()
assert sha1(b"blob "+str(len(src)).encode()+b"\0"+src).hexdigest()==(
    "77c9f0afb52c5982601ebe81082eb96393b67f76")
pre = src.decode().split("\nrecord,old_coeff,old_aff,proofs,cert =",1)[0]
prefix = pre.split("\njet = {}\n",1)[0]
ns = {"__name__":"__main__", "__file__":prev}
argv = sys.argv
try:
    sys.argv = [prev,old,base]
    section = pre.split("\n\ndef section8(",1)[1]
    exec(compile(prefix+"\n\ndef section8("+section,prev,"exec"),ns)
finally:
    sys.argv = argv
for name in ("p","O","Z","Z2","Z3","r","F","digit","raw","nodes","ev",
             "parents","comb","prod","quot","section8"):
    globals()[name] = ns[name]

jet = {}
for u,a,b,*t in sorted(nodes((1,1,1)+(2,)*7,9),key=sum):
    key = (u,a,b,*t)
    f,_ = raw((u,a,b),t,10)
    out = list(f)
    for e in product(*(range(x+1) for x in key)):
        if e!=key:
            k = prod(comb(x,i) for x,i in zip(key,e))
            out = [x-k*y for x,y in zip(out,jet[e])]
    jet[key] = tuple(x%p**10 for x in out)
assert len(jet)==5148 and all(x%p**4==0 for v in jet.values() for x in v)

@lru_cache(None)
def spec(z):
    D = {}
    for key,c in jet.items():
        v = prod(comb(x,i) for x,i in zip(z,key[:3]))
        if v:
            a = key[3:]
            D[a] = tuple((x+v*y)%p**6 for x,y in
                         zip(D.get(a,(0,)*8),r.divide(c,p**4)))
    return D

def G(z,t):
    return tuple(x%p**6 for x in ev(spec(z),t,8))

ns["G"] = G
ns["P"]["G"] = G

expected = [(6,2),(4,2),(8,6),(7,6),(2,10),
            (0,10),(2,8),(6,8),(4,10),(5,10)]
row7,row8,oldcert,record,witness = [],[],[],[],[]

for (z,X),want in zip(parents,expected):
    J,M,t8,gate9,c8,a7 = section8(z)
    row7.append(a7)
    row8.append(c8)
    Q,m = r.interpolate(lambda w:r.matvec(M.left,gate9(Z2,w,Z)),3,2)
    cols = [Q.get(r.unit(3,i),(0,)*4) for i in range(3)]
    assert m==4 and all(sum(a)<=1 for a in Q)
    L = r.Frame(list(zip(*cols)),3)
    assert L.rank==2

    D = spec(z)
    assert all(c[6]%p**2==c[7]%p**2==0 for c in D.values())
    tail = {a:r.divide(c[6:],p**2) for a,c in D.items()}

    def carry(v,y,k):
        b = r.matvec(M.left,gate9(v,Z3,Z))
        w = r.shift(L.solve(r.negative(b)),L.right,(y,))
        h = r.shift(M.solve(r.negative(gate9(v,w,Z))),M.right,k)
        t = t8(v,w,h)
        return r.divide(tuple(a%p**4 for a in ev(tail,t,2)),p**3)

    constants = []
    for v in product(range(p),repeat=2):
        b0 = r.matvec(M.left,gate9(v,Z3,Z))
        constants.append((v,b0))
        for y in (0,1,2):
            assert carry(v,y,Z3)==want
        for i in range(3):
            assert carry(v,0,r.unit(3,i))==want
    oldcert.append((z,cols,constants))

    w = L.solve(r.negative(constants[0][1]))
    h = M.solve(r.negative(gate9(Z2,w,Z)))
    t = t8(Z2,w,h)
    d = J.solve(r.negative(quot(z,t,4)))
    f,x = raw(z,r.add(t,d,p**4),9)
    assert not any(f) and len(F(x,p**9))==33 and not any(F(x,p**9))
    assert tuple(a%p**2 for a in x)==X
    f,df = digit(x,p**9)
    c = r.divide(f,p**9)
    assert c[30:32]==want and all(v[31]==0 for v in df)
    assert r.Frame(list(zip(*df)),32).solve(r.negative(c)) is None
    record.append((z,X,want,0))
    witness.append((z,x))
    print("original",z,want,x)

assert len(record)==10 and len({x[1] for x in record})==10
assert r.digest(row7)==(
    "c1b67e5ce910b69e41d7176cde6cb4c139ca0fd50fc080ccd47411629bcbdab3")
assert r.digest(row8)==(
    "758da5d018693b4d5136ce61e401fe6f2a3520518d7deccd9d03e5c0e1f3d4c7")
assert r.digest(oldcert)==(
    "845523dd9f8240ea18971591becf3db14b47d7949fba14810d5d260659909f32")
assert r.digest(record)==(
    "f5c683e0e86a058018fc13b91ac4b49f24f8189e98816121b3fef9915e95936b")
assert r.digest(witness)==(
    "a47e63c6086a0fbdb43dc6779246ae4eed1113322e3a10ac610ca996cdae5eff")
print("N10",sum(x[-1] for x in record))

