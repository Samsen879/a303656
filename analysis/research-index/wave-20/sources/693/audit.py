from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha1, sha256
from io import StringIO
from itertools import product
from pathlib import Path
import sys

base, plane, *names = sys.argv[1:]
order = (236,666,672,674,678,683,10)
assert len(names)==len(order)
files = dict(zip(order,names))
pins = {
    10:"027b5be71f78498ed2366a2c0e0d7483763b7a71",
    236:"45b7515310282ed4a71cb00689670d2d075c0de9",
    666:"8c83ce13a8b35386990ef435dce85c7e465d783d",
    672:"0816a960258a42f9d8963f73c07527190f54e556",
    674:"e39b699c3a16e72fb35a2e82f80cdb676167e507",
    678:"b0fddac5f1bcae14d9ed74ffa37da1752ea92b26",
    683:"77c9f0afb52c5982601ebe81082eb96393b67f76",
}

def blob(data):
    return sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

source = {n:Path(name).read_bytes() for n,name in files.items()}
for n,h in pins.items():
    assert blob(source[n])==h
assert blob(Path(plane).read_bytes())=="52fcfbed273e6c644e9a56e38ca04c03d4725c99"
for name,h in {
    "replay.py":"4c57415427658f58be4efb616a771a3ba3ca55af",
    "sixth121.py":"d688269f0d8f7d6806c74eb3afaa5960020d36df",
    "seventh_rankzero.py":"4de475369951765af090a5fb9275432faafd88bb",
}.items():
    assert blob((Path(base)/name).read_bytes())==h
sys.path.insert(0,base)

def run(n,*args):
    path = files[n]
    data = source[n]
    if n==236:
        data = data.split(b'if __name__=="__main__":')[0]
    ctx = {"__name__":"__main__","__file__":path}
    saved = sys.argv
    try:
        sys.argv = [path,*args]
        with redirect_stdout(StringIO()):
            exec(compile(data,path,"exec"),ctx)
            if n==236:
                ctx["native"](Path(base)/"frozen")
    finally:
        sys.argv = saved
    print("replayed",n,flush=True)
    return ctx

S = run(236)
L = run(666,base)
C = run(672,base,plane,"--census")
E = run(674,base)
B = run(678,base)
N = run(683,files[678],base)
T = run(10,files[683],files[678],base)

p,r,F,R,x0,x1 = (C[k] for k in ("p","r","F","R","x0","x1"))
assert p==11 and C["k"]==(1740,1722,1688,1362) and x0[0]==1
assert R.rank==25 and R.pivots==list(range(25))
assert tuple(v[25:] for v in R.right)==tuple(r.unit(7,j) for j in range(7))

plane_rows = sorted((q,a,b,X,e,last)
                    for X,(a,b,q,e,last) in C["ledger"].items())
assert r.digest(plane_rows)==(
    "c7781f5eb5490bcb0a13ef09c1618901cdba23d404c401e67a502cc7f9d41a3e")
H = {X:e for q,a,b,X,e,last in plane_rows}
assert len(H)==121

x236 = tuple(x%p**2 for x in S["w"])
assert x236==L["ledger"][0][1]
assert {j for j,X,n5,n6 in L["ledger"] if X in H}=={8}
assert H[L["ledger"][8][1]]==7
stop6 = {X for z,X,n5,n6 in C["records"] if not n6}|{C["S"]}
old6 = {X for j,X,n5,n6 in L["ledger"] if not n6}
assert len(stop6)==1181 and len(old6)==9 and old6<=stop6
assert len(stop6-old6)==1172

frozen29 = dict(C["remain"])
assert len(frozen29)==29 and dict(E["parents"])==frozen29
at7 = {z:X for z,X,low,n in E["record"] if n}
stop7 = {X for z,X,low,n in E["record"] if not n}
assert len(E["record"])==29 and len(at7)==10 and len(stop7)==19
assert all(n in (0,p**22) for z,X,low,n in E["record"])
assert {z:X for z,X,n in B["ledger"] if n==p**23}==at7
assert {z:X for z,X,n in N["record"] if n==p**24}==at7
assert {z:X for z,X,c,n in T["record"] if not n and c[1]}==at7
assert len(B["ledger"])==len(N["record"])==len(T["record"])==10
assert r.digest(T["record"])==(
    "f5c683e0e86a058018fc13b91ac4b49f24f8189e98816121b3fef9915e95936b")
assert r.digest(T["witness"])==r.digest(N["proofs"])==(
    "a47e63c6086a0fbdb43dc6779246ae4eed1113322e3a10ac610ca996cdae5eff")

for group,e in ((stop6,6),({x236},7),(stop7,7),(set(at7.values()),10)):
    assert not H.keys()&group
    H.update((X,e) for X in group)
assert H.keys()=={X for X,rank,n in C["rec"] if n} and len(H)==1332

W = R.left
def gate(t):
    f = F(r.shift(x1,R.right,t,p),p**3)
    return r.matvec(W,r.divide(f,p**2))

P,m = r.interpolate(gate,7,2)
D = r.constant_translation(P,7,m)
ell = (3,-2,5,1,2,8,9)
assert D.pivots==[0,1,3] and all(r.dot(ell,u)%p==0 for u in D.right)
roots = {(a,b,0,(9-3*a+2*b)%p,0,0,0)
         for a,b in product(range(p),repeat=2)}
assert set(r.axis_roots(P,m,7,D.pivots))==roots

def index(t):
    i = 0
    for x in t:
        i = p*i+x
    return i

depths = bytearray([3])*p**7
inv9 = pow(9,-1,p)
for t in product(range(p),repeat=6):
    j = (9-r.dot(ell[:6],t))*inv9%p
    depths[index((*t,j))] = 4
assert depths.count(4)==1771561

def key(X):
    assert len(X)==32 and all(0<=x<p*p for x in X)
    t = tuple(((x-y)//p)%p for x,y in zip(X[25:],x1[25:]))
    assert tuple(x%p**2 for x in r.shift(x1,R.right,t,p))==X
    return index(t)

assert len(C["rec"])==3761 and r.digest(C["rec"])==r.EXPECTED[76][-1]
for X,rank,n in C["rec"]:
    j = key(X)
    assert depths[j]==4
    depths[j] = 5
for X,e in H.items():
    j = key(X)
    assert depths[j]==5
    depths[j] = e

hist = sorted(Counter(depths).items())
assert hist==[(3,17715610),(4,1767800),(5,2429),(6,1214),
              (7,64),(8,11),(10,32),(11,11)]
assert r.digest(sorted(H.items()))==(
    "506a671b9a4aecd43682ef43c967d2e7ec0e71f920b7426a39660e8810b9d0af")
assert sha256(depths).hexdigest()==(
    "aa398a457fe0c9c50927529686c3bb921dc20559121c6001f38a67bc5eb81e60")
chart = r.packed((x0,x1,R.right)).encode("ascii")
assert sha256(chart+depths).hexdigest()==(
    "7a9e43c8ece873244277fcfd9cb119a2a6fe52cb8a229e25914cc9e52479e98e")
print("hist",hist)
