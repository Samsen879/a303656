from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

P = (7,19,31,11,71)
Q = (43,127,211,631,883)
n = 566731091
assert n%216==11 and all(n%p==3 for p in P)

def order(a,p):
    return next(i for i in range(1,p) if pow(a,i,p)==1)

assert [(order(9,p),order(5**18,p)) for p in Q] == [
    (21,7),(63,7),(105,35),(315,35),(63,7)]

def label(phi,u,v,p):
    c,d = phi
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

J = [(c,d) for c,d in product(range(2),range(18))
     if (1,2,2,0,1,2,0,0)[(n-3**c-5**d)%8]
     and ((n-5**d)%3 or (n-5**d)%27 in (9,18))]
seed = {phi:[(u,v) for u,v in product(range(315),range(5))
             if all(label(phi,u,v,p)!=n%p for p in P)] for phi in J}
phi = min(J,key=lambda x:(-len(seed[x]),x))
k = len(seed[phi])
assert (phi,k)==((0,5),1341)

# Integer numerator and common denominator of the prefix Gram.
def matrix(ps):
    T = [tuple(tuple(label(phi,u,5*j,p) for p in ps)
               for j in range(7)) for u in range(63)]
    den = 49*prod((p-1)**2 for p in ps)
    G = [[prod(ps)*sum(prod(p-2+(a==b)
                           for p,a,b in zip(ps,x,y))
                       for x,y in product(X,Y))-den for Y in T] for X in T]
    return G,den

def dual(G,den):
    d = len(G)
    E = [sum(row) for row in G]
    total = sum(E)
    # Entries of Pi G Pi multiplied by d*d*den.
    C = [[d*d*G[i][j]-d*(E[i]+E[j])+total
          for j in range(d)] for i in range(d)]
    gamma = F(max(sum(abs(x) for x in row) for row in C),d*d*den)
    scores = sorted((F(a,d*den) for a in E),reverse=True)
    m,r = divmod(k,25)
    lam = scores[m]
    sigma = F(25,k)*sum(scores[:m])+F(r,k)*lam
    assert sigma == lam+F(25,k)*sum(max(F(0),a-lam) for a in scores)
    base = F(total,d*d*den)
    return 2*sigma-base+gamma*(F(25,k)-F(1,d)),(base,gamma,sigma,lam)

G1,d1 = matrix(Q[:1])
G2,d2 = matrix(Q[:2])
assert d2%d1==0
H2 = [[b-a*(d2//d1) for a,b in zip(x,y)] for x,y in zip(G1,G2)]
B1 = dual(G1,d1)[0]
B2 = dual(H2,d2)[0]
B12,cert = dual(G2,d2)
assert (B1,B2,B12) == (F(29920,157767309),
    F(186642275677,6390777254790726),F(5281615671485,25563109019162904))
assert B12<B1+B2
print("Gram base, gamma, sigma, lambda:",*cert)
print("three cuts:",B1,B2,B12)

T = [tuple(label(phi,u,v,p) for p in Q)
     for u,v in product(range(315),range(35))]
Z = [tuple(label(phi,u,v+5*j,p) for p in Q)
     for u,v in seed[phi] for j in range(7)]
N = len(Z)
L,U,M = [],[],[]
for mask in range(32):
    D = [j for j in range(5) if mask>>j&1]
    caps = sorted(Counter(tuple(t[j] for j in D)
                          for t in T).values(),reverse=True)
    left,hi = N,0
    for cap in caps:
        a = min(cap,left)
        hi += a*a
        left -= a
    level = max(i for i in range(caps[0]+1)
                if sum(min(a,i) for a in caps)<=N)
    x = [min(a,level) for a in caps]
    lo = sum(a*a for a in x)+(N-sum(x))*(2*level+1)
    mid = sum(a*a for a in Counter(tuple(t[j] for j in D)
                                    for t in Z).values())
    assert lo<=mid<=hi
    L.append(lo); U.append(hi); M.append(mid)

def eta(j):
    return prod(F(p,(p-1)**2) for p in Q[:j])

def wt(j,d):
    return prod(Q[i]-2 for i in range(j) if not d>>i&1)

def variance(j,C):
    return eta(j)*F(sum(wt(j,d)*C[d] for d in range(1<<j)),N*N)-1

def inc(j,A,B):
    p = Q[j]
    a = sum(wt(j,d)*(p*A[d|1<<j]-B[d]) for d in range(1<<j))
    return eta(j)*F(a,N*N*(p-1)**2)

v = [F(a,10**9) for a in (189000,28000,1000,100,3000)]
actual = [variance(j+1,M)-variance(j,M) for j in range(5)]
old12 = inc(0,U,L)+inc(1,U,L)
assert all(max(0,inc(j,L,U))<=v[j]<=inc(j,U,L) for j in range(5))
assert sum(v)<=variance(5,U)
assert old12+sum(max(0,inc(j,L,U)) for j in (2,3,4))<=variance(5,U)
assert v[0]<=B1 and v[1]<=B2 and v[0]+v[1]>B12

x = Counter(u%63 for u,_ in seed[phi])
assert all(a<=25 for a in x.values())
exact12 = F(sum(a*b*G2[i][j] for i,a in x.items() for j,b in x.items()),
            k*k*d2)
assert exact12==sum(actual[:2])<B12

pref,gmin = F(0),F(0)
b = [min(F(1,7),F(max(Counter(t[j] for t in T).values()),N))
     for j in range(5)]
for j,p in enumerate(Q):
    ell = (1-pref)/prod(F(q-1,q) for q in Q[:j])
    rho = (p*min(F(1,7-j),b[j]/(1-pref))-1)/(p-1)
    gmin += v[j]**2/rho-(3-(3-rho)*ell)*v[j]
    pref += b[j]
assert gmin<0             # The old region admits g=0.
delta = prod(F(q-1,q) for q in Q)
assert sum(v)<min(1-(1-pref)/delta,1/delta-1)**2

def up(x):
    return (10**12*x.numerator+x.denominator-1)//x.denominator

print("old total, old prefix, new prefix at 1e12:",
      up(variance(5,U)),up(old12),up(B12))
print("relaxation witness at 1e9:",[int(a*10**9) for a in v])
print("realized increments at 1e12:",list(map(up,actual)))
