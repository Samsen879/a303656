from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt

C = 443
P, Q = (1847,2939,3407), (647,1259,2687)
PS = (C,)+P+Q
PREFIX = ((315,35),(11,11),(23,23),(29,29))
L, R = 13,17

def cycle(a,p):
    x,out = a,[1]
    while x != 1:
        out.append(x)
        x = x*a%p
    return out

D = {}
for p in PS:
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    A = cycle(pow(3,16,p),p)
    B = cycle(pow(5,144,p),p)
    assert all(gcd(len(A),a)==gcd(len(B),b)==1 for a,b in PREFIX)
    D[p] = A,{x:j for j,x in enumerate(B)}

def orders(p):
    return tuple(map(len,D[p]))

print("orders", [orders(p) for p in PS])
for p,q in combinations(PS,2):
    shared = (L if p in (C,)+P and q in (C,)+P else
              R if p in (C,)+Q and q in (C,)+Q else 1)
    assert all(shared%gcd(a,b)==0 for a,b in zip(orders(p),orders(q)))
assert orders(C)==(L*R,L*R)

def branch(n,rows,z):
    out = [F(1)]*(z*z)
    for p in rows:
        A,B = D[p]
        g,h = gcd(len(A),z),gcd(len(B),z)
        den = len(A)*len(B)//(g*h)
        hist = Counter()
        for i,x in enumerate(A):
            j = B.get((n-x)%p)
            if j is not None:
                hist[i%g,j%h] += 1
        for s in range(z):
            for t in range(z):
                out[z*s+t] *= 1+F(1,p)-F(hist[s%g,t%h],den)
    return out

def hub(n):
    A,B = D[C]
    return [(L*(i%L)+j%L,R*(i%R)+j%R)
            for i,x in enumerate(A) if (j:=B.get((n-x)%C)) is not None]

def ave(xs):
    return sum(xs)/len(xs)

def join(n):
    x,y = branch(n,P,L),branch(n,Q,R)
    ex,ey = ave(x),ave(y)
    xy = ex*ey
    u,v = [a/ex-1 for a in x],[b/ey-1 for b in y]
    hits = hub(n)
    M = len(x)*len(y)
    mu = F(len(hits),M)
    m = 1+F(1,C)-mu
    a = sum((u[i] for i,j in hits),F(0))/M
    b = sum((v[j] for i,j in hits),F(0))/M
    d = sum((u[i]*v[j] for i,j in hits),F(0))/M
    va = sum((u[i]**2 for i,j in hits),F(0))/M
    vb = sum((v[j]**2 for i,j in hits),F(0))/M
    bg = (1+F(1,C))*xy
    exact = bg-sum((x[i]*y[j] for i,j in hits),F(0))/M
    assert exact == (m-a-b-d)*xy
    edge = xy*(m-a)*(m-b)/m
    splits = [xy*m,xy*(m-a),xy*(m-b)]
    bound2 = xy**2*(1+mu/m)**2*va*vb
    assert (exact-edge)**2 <= bound2
    counts_x = Counter(i for i,j in hits)
    counts_y = Counter(j for i,j in hits)
    left = sorted(x[i] for i,k in counts_x.items() for _ in range(k))
    right = sorted(y[j] for j,k in counts_y.items() for _ in range(k))
    lo = bg-sum((a*b for a,b in zip(left,right)),F(0))/M
    hi = bg-sum((a*b for a,b in zip(left,reversed(right))),F(0))/M
    assert lo<=exact<=hi
    return len(hits),exact,edge,splits,bound2,lo,hi

def band(x,scale):
    k = (x*scale).__floor__()
    return k,k+1

n = 32843
count,exact,edge,splits,bound2,lo,hi = join(n)
assert count==110 and all((edge-z)**2>bound2 for z in splits)
print("sparse hits",count)
print("exact minus splits, 1e15",[band(exact-z,10**15) for z in splits])
print("exact minus edge, 1e15",band(exact-edge,10**15))
print("squared radius, 1e30",band(bound2,10**30))

targets = [i for i in range(2**15+1,2**16+1) if i%216==11]
out = [join(i) for i in targets]
signs = tuple(sum((e>t)-(e<t)==k for _,e,t,_,_,_,_ in out)
              for k in (1,-1,0))
excluded = (
    sum(all((t-z)**2>b for z in sp) for _,e,t,sp,b,l,h in out),
    sum(all(z<l or z>h for z in sp) for _,e,t,sp,b,l,h in out),
)
assert len(targets)==152 and signs==(81,71,0) and excluded==(150,151)
print("targets, signs, exclusions",len(targets),signs,excluded)

A,B = D[C]
x,y = branch(n,P,L),branch(n,Q,R)
dense = sum((x[L*(i%L)+j%L]*y[R*(i%R)+j%R]*
             (1+F(1,C)-int((a+b-n)%C==0))
             for i,a in enumerate(A) for b,j in B.items()),F(0))/(L*R)**2
assert dense==exact
print("dense CRT check",len(A)*len(B))
