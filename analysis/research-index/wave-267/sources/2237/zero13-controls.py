import sys
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from runpy import run_path

path,target,dy,g,radius = sys.argv[1:]
target,dy,g,radius = map(int,(target,dy,g,radius))
assert target in (0,1181,5301533) and dy in (1,3) and g in (1,73)
saved = sys.argv
sys.argv = saved[:1]
try:
    old = run_path(path)
finally:
    sys.argv = saved

A,F,E,e,R,L,H = (old[k] for k in ("A","F","E","e","R","L","H"))
P,Q = F[-2:]
a0 = 13*old["b0"]//2**(3-dy)
b0,rem = divmod(A,a0)
assert not rem and a0%3 and a0%(2**(dy+1))==2**dy
assert a0%P==0 and a0%Q and a0%73
assert b0%P and b0%Q==b0%73==0
f = 1
aa,bb = a0*g,b0//g
assert aa*bb==A
rows = (73,29,5501,53,P,target) if target else (73,1181,29,53,P,Q)
mods = [32,13]+[841 if p==29 else p for p in rows]

def trace(x,m):
    return (169*pow(aa*x,2,m)+pow(bb*pow(x,-1,m),2,m)+R)%m

sets = [[x for x in range(1,32,2) if trace(x,128)==26*27%128],
        [bb*pow(8*e,-1,13)%13]]
for p in rows:
    j = F.index(p)+1
    assert all((pow(3,t,p)==1)==bool((i&j).bit_count()%2)
               for i,t in enumerate(E,1))
    ga,hb = 169*pow(aa,2,p)%p,pow(bb,2,p)
    ws = set()
    for sig in (-26,26):
        w = (R-sig)%p
        if ga:
            ws.update((z-w)*pow(2*ga,-1,p)%p
                      for z in old["roots"](w*w-4*ga*hb,p))
        elif w:
            ws.add(-hb*pow(w,-1,p)%p)
    xs = sorted({x for w in ws if w for x in old["roots"](w,p)})
    if p==29:
        stems = [[x+p*k for k in range(p)
                  if old["row"](trace(x+p*k,p*p)*pow(26,-1,p*p)%(p*p),j,p)]
                 for x in xs]
        assert all(len(stem)==25 for stem in stems)
        xs = [z for stem in stems for z in stem]
    sets.append(xs)
print("panel",target,dy,g,sets[:2])

M = prod(mods)
parts = [[x*(M//m)*pow(M//m,-1,m)%M for x in ss]
         for ss,m in zip(sets,mods)]
S = 10**12
lo,hi = S*L//a0,-(-S*H//a0)
D = radius*isqrt(g*M*S//(hi-lo))
T = D
center = 0
ell,top = lo,hi
G,Jmod = S*g,S*g*M

if dy==3:
    fixtures = {
        73: (2900171,35386208603,1673559387,(73,29,53),
             "aa83c74f05a25ef55e63934e1f442d63982af4d8640df79e3da7be7f2150a20c"),
        1: (14050887197395,2671208930023547,1878567579,(73,1181,29,53),
            "a0c80edc374fba92c890d8d9061c8c426614ff528a6cf18549afbd2063105734"),
    }
    x,t,tag,profile,digest = fixtures[g]
    a,rem = divmod(aa*x,t)
    assert not rem and a%3 and (a&-a)==8
    assert (a%73==0)==(g==73) and a%P==0 and a%Q
    U,ok,bad = old["read"](a)
    assert L<=a<=H and ok==profile and not bad and U%2**32==tag
    assert gcd(a,old["phi"](323))==old["phi"](323)//647
    assert sha256(format(U,"x").encode()).hexdigest()==digest

print("PASS: exact zero-boundary fixture")
