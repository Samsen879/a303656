from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, lcm, prod

CORE, DA, DB = 1728,16,144
PH = tuple(product(range(2),range(18)))
PS = (7,11,19)
DEN = CORE*DA*DB
X = 2**15
ns = [n for n in range(X+1,2*X+1) if n%216==11]
assert len(ns)==152

def norms(m):
    sq = [j*j%m for j in range(m)]
    return Counter((a+b)%m for a in sq for b in sq)

n64,n27 = norms(64),norms(27)
nc = [n64[t%64]*n27[t%27] for t in range(CORE)]
low = [((i%2)*18+j%18,(pow(3,i+DA,CORE)+pow(5,j,CORE))%CORE)
       for i in range(DA) for j in range(DB)]

def weights(b):
    w = [0]*36
    for s,t in low:
        w[s] += nc[(b-t)%CORE]
    return tuple(w)

def order(a,p):
    d,x = 1,a%p
    while x!=1:
        x = x*a%p
        d += 1
    return d

A = lcm(*(order(pow(3,DA,p),p) for p in PS))
B = lcm(*(order(pow(5,DB,p),p) for p in PS))
assert (A,B)==(45,5)
MOD = prod(PS)
W = {n%CORE:weights(n%CORE) for n in ns}
assert len(W)==8 and len(set(W.values()))==1
assert all(F(sum(w),DEN)==F(5,6) for w in W.values())
print("core fibers, distinct weight laws",len(W),len(set(W.values())))

def histogram(w):
    h = Counter()
    for (c,d),z in zip(PH,w):
        if z:
            for u in range(A):
                for v in range(B):
                    label = tuple((pow(3,c+DA*u,p)+pow(5,d+DB*v,p))%p
                                  for p in PS)
                    h[label] += z
    assert sum(h.values())==sum(w)*A*B
    return h

def tables(w,U):
    h = histogram(w)
    old = [p for p in PS if p<=U]
    m = prod(old)
    u,v = [],[]
    for t in range(MOD):
        i,j,k = (t%p for p in PS)
        if U==7:
            su = sum(z*(8-7*(a==i)) for (a,b,c),z in h.items())
        else:
            su = sum(z*(8-7*(a==i))*(12-11*(b==j))
                     for (a,b,c),z in h.items())
        sv = sum(z*(8-7*(a==i))*(12-11*(b==j))*(20-19*(c==k))
                 for (a,b,c),z in h.items())
        u.append(F(su,DEN*A*B*m))
        v.append(F(sv,DEN*A*B*MOD))
    assert all(sum(v[r::m])==(MOD//m)*u[r] for r in range(m))
    return u,v

def moments(xs,ys):
    div = len(xs)
    ds = [y-x for x,y in zip(xs,ys)]
    return (sum(x*x for x in xs)/div,
            sum(x*d for x,d in zip(xs,ds))/div,
            sum(d*d for d in ds)/div)

counts = Counter(n%CORE for n in ns)
for U in (7,11):
    T = {w:tables(w,U) for w in set(W.values())}
    a,b = zip(*[(T[W[n%CORE]][0][n%MOD],
                 T[W[n%CORE]][1][n%MOD]) for n in ns])
    real = moments(a,b)
    crt = [F(0)]*3
    for r,Jr in counts.items():
        crt = [x+F(Jr,len(ns))*y
               for x,y in zip(crt,moments(*T[W[r]]))]
    assert crt[1]==0 and real[1]!=0
    print("cutoffs, actual cross, CRT cross",U,19,real[1],crt[1])
    print("actual and CRT squared differences",real[2],crt[2])
    print("actual weighted relative square",real[2]/real[0])

# Literal two-copy check of the signed multiband enclosure.
more = (7,11,19,23,31,43,47,59,67,71)
bands = ([p for p in more if p*p>71],
         [p for p in more if p*p<=71])
cut = (2,4)
roots = {}
for p in more:
    alpha = F(p,p+1)
    a = (pow(3,16,p)+1)%p
    b = (pow(3,32,p)+pow(5,149,p))%p
    roots[p] = {r:1-(1-alpha*(r==a))*(1-alpha*(r==b))
                for r in {a,b}}

def enclose(D):
    highs,gaps = [],[]
    for band,k in zip(bands,cut):
        coeff = [F(1)]+[F(0)]*k
        for p in band:
            for j in range(k,0,-1):
                coeff[j] += D[p]*coeff[j-1]
        highs.append(sum((-1)**j*v for j,v in enumerate(coeff)))
        gaps.append(coeff[-1])
    hi = prod(highs)
    lo = hi-sum(gaps[i]*prod(highs[j] for j in range(len(cut)) if i!=j)
                for i in range(len(cut)))
    value = prod(1-x for x in D.values())
    assert lo<=value<=hi
    return lo,value,hi

Lc,Ac,Hc = enclose({p:sum(roots[p].values())/p for p in more})
sub = [n for n in ns if n%CORE==32843%CORE]
out = [enclose({p:roots[p].get(n%p,F(0)) for p in more}) for n in sub]
La,Aa,Ha = (sum(col)/len(sub) for col in zip(*out))
err = F(sum((1+int(d==cut[0])+int(e==cut[1]))*2**(d+e)
            *comb(len(bands[0]),d)*comb(len(bands[1]),e)
            for d in range(cut[0]+1) for e in range(cut[1]+1)
            if 0<d+e and d<=len(bands[0]) and e<=len(bands[1])),
        len(sub))
assert abs(La-Lc)<=err and abs(Ha-Hc)<=err
print("two-copy fiber, band sizes",len(sub),*[len(z) for z in bands])
print("actual and CRT two-copy products",Aa,Ac)
