from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

P = (7,19,31,11,71)
B = (43,127,211,631,883)
n = 566731091

def order(g,p):
    return next(i for i in range(1,p) if pow(g,i,p)==1)

orders = {p:(order(9,p),order(5**18,p)) for p in P+B}
assert [orders[p] for p in P] == [(3,1),(9,1),(15,1),(5,5),(35,5)]
assert [orders[p] for p in B] == [(21,7),(63,7),(105,35),(315,35),(63,7)]
assert n%216==11 and all(n%p==3 for p in P)

def label(c,d,u,v,p):
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

J = [(c,d) for c,d in product(range(2),range(18))
     if (1,2,2,0,1,2,0,0)[(n-3**c-5**d)%8]
     and ((n-5**d)%3 or (n-5**d)%27 in (9,18))]
old = {(c,d):[(u,v) for u,v in product(range(315),range(5))
              if all(label(c,d,u,v,p)!=n%p for p in P)] for c,d in J}
c,d = min(J,key=lambda phi:(-len(old[phi]),phi))
assert (c,d,len(old[c,d])) == (0,5,1341)
table = [tuple(label(c,d,u,v+5*j,p) for p in B)
         for u,v in old[c,d] for j in range(7)]

def terms(Q):
    for D in product((0,1),repeat=len(Q)):
        yield D,prod(F(1 if f else p-2,p) for p,f in zip(Q,D))

def variance(Q,T,delta):
    answer = F(0)
    for D,w in terms(Q):
        h = Counter(tuple(x for x,f in zip(row,D) if f) for row in T)
        answer += w*F(sum(a*a for a in h.values()),len(T)**2)
    return answer/delta**2-1

def graph(Q,T):
    counts = Counter(T)
    sig = list(counts)
    layer = Counter({0:1})
    for i,p in enumerate(Q):
        masks = {}
        for j,t in enumerate(sig):
            masks[t[i]] = masks.get(t[i],0)|(1<<j)
        moves = Counter(masks.values())
        if len(masks)<p: moves[0] += p-len(masks)
        nxt = Counter()
        for U,a in layer.items():
            for V,b in moves.items():
                nxt[U|V] += a*b
        layer = nxt
    out = Counter()
    for U,a in layer.items():
        left = len(T)
        while U:
            bit = U & -U
            left -= counts[sig[bit.bit_length()-1]]
            U -= bit
        out[left] += a
    return out,len(layer)

def psi(s,x):
    return (x**(-s)-1+s*(x-1))/(x-1)**2 if x!=1 else F(s*(s+1),2)

def legacy(Q,s):
    return prod(F(p-1,p)**s*(1+F(7-j,p)*(F(7-j,6-j)**s-1))
                for j,p in enumerate(Q))

def ceil(x,scale):
    return (scale*x.numerator+x.denominator-1)//x.denominator

def atom(p):
    a,b = orders[p]
    h = Counter(label(c,d,u,v,p) for u,v in product(range(a),range(b)))
    return F(max(h.values()),a*b)

for r in (2,5):
    Q,T = B[:r],[x[:r] for x in table]
    delta = prod(F(p-1,p) for p in Q)
    var = variance(Q,T,delta)
    h = min(F(r,7),sum(min(F(1,7),atom(p)/F(1341,1575)) for p in Q))
    lo,hi = (1-h)/delta,1/delta
    if r==2:
        H,width = graph(Q,T)
        X,Y = (Counter(t[i] for t in T) for i in range(2))
        XY = Counter(T)
        direct = Counter(len(T)-X[x]-Y[y]+XY[x,y]
                         for x,y in product(range(Q[0]),range(Q[1])))
        assert H==direct and (width,len(H))==(5461,323)
        print("two-row masks, mass values:",width,len(H))
    for s in (1,2,3):
        lower,upper = 1+psi(s,hi)*var,1+psi(s,lo)*var
        L = legacy(Q,s)
        assert upper<L
        exact = []
        if r==2:
            value = sum(a*(delta*F(len(T),k))**s for k,a in H.items())/prod(Q)
            assert lower<=value<=upper
            exact = [ceil(value,10**12)]
        print(r,s,*exact,ceil(upper,10**12),ceil(L,10**12))

    m0 = prod(F(k-1,k) for k in (3,3,5,5,7))
    caps = [min(F(1,7),1/(m0*max(orders[p]))) for p in Q]
    v = sum(w*min((b for b,f in zip(caps,D) if f),default=F(1))
            for D,w in terms(Q))/delta**2-1
    ell = (1-sum(caps))/delta
    ratios = [ceil(psi(s,ell)*v/(legacy(Q,s)-1),1000) for s in (1,2,3)]
    assert ratios == ([872,894,917] if r==2 else [743,791,843])
    print("uniform excess ratios /1000:",*ratios)
