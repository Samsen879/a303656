from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X, J, B = 2**18, 432, 220
Z = isqrt(isqrt(X**3))
s, t = 3**3+5**3, 3**3+5**7
ps, extras = (7,19,31,67), (11,23)
m, h = prod(ps), (t-s)//4
targets = list(range(B+J*((X-B)//J+1),2*X+1,J))
N = len(targets)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

good = [p for p in range(7,Z+1,4) if prime(p) and gcd(p,J*h)==1]
assert set(ps+extras) <= set(good)
g = {1:F(1)}
for p in good:
    for d,v in list(g.items()):
        if d*p<=Z:
            g[d*p] = v*F(2,p-2)
V = sum(g.values())

def block(c):
    aux = tuple(p for p in extras if c%p==0)
    fs = ps+aux
    rows = list(product((0,1),repeat=len(fs)))
    ds = [prod(p for p,b in zip(fs,row) if b) for row in rows]
    weights = {
        d:prod(F(-p,p-2) for p in fs if d%p==0)
          *sum(v for e,v in g.items() if e<=Z//d and gcd(e,d)==1)/V
        for d in ds if d<=Z
    }
    pairs = [(d,e) for d in weights for e in weights if lcm(d,e)==m*c]
    W = sum(weights[d]*weights[e] for d,e in pairs)
    hits = {}
    for row in rows:
        a,P = B,J
        for p,b in zip(fs,row):
            a += P*(((s,t)[b]-a)*pow(P,-1,p)%p)
            P *= p
        literal = [n for n in targets
                   if all((n-(s,t)[b])%p==0 for p,b in zip(fs,row))]
        assert len(literal)==(2*X-a)//P-(X-a)//P
        if literal:
            hits[row] = literal
    assert all(len(set(row[:4]))>1 for row in hits)
    pure_rows = 2**(len(aux)+1)
    pure = -F(N*pure_rows,m*c)*W
    mixed = W*(sum(map(len,hits.values()))-F(N*(len(rows)-pure_rows),m*c))
    print(c,len(pairs),*(v*10**9//1 for v in (W,pure,mixed)),hits)
    return W,pure,mixed

T = {c:block(c) for c in (1,11,23,253)}
keep = [c for c in T if c<=23]
assert T[11][1]>0 and T[23][1]>0 and T[253][1]<0
assert T[253][0]>0 and T[253][2]<0
for cs in (keep,list(T)):
    print("sum",cs,sum(T[c][1] for c in cs)*10**9//1,
          sum(sum(T[c][1:]) for c in cs)*10**9//1)

def omega(c):
    return sum(c%p==0 for p in extras)

def ideal(cs):
    return sum(F((-2)**omega(c),c) for c in cs)

assert ideal(keep)==F(185,253) and ideal(T)==F(189,253)
pairs = [(u,v) for u in T for v in T if lcm(u,v)==253]
w = lambda u,v:(-1)**(omega(u)+omega(v))
assert sum(w(u,v) for u,v in pairs)==1
for p,q in product(extras,repeat=2):
    assert sum(w(u,v) for u,v in pairs if u%p==0)==0
    assert sum(w(u,v) for u,v in pairs if v%q==0)==0
    assert sum(w(u,v) for u,v in pairs if u%p==v%q==0)==-int(p==q)
print("ideal",ideal(keep),ideal(T))

