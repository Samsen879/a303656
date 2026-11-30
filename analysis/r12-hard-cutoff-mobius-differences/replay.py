from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X, J, B = 2**23, 432, 220
Z = isqrt(isqrt(isqrt(X**5)))
s, t = 3**3+5**3, 3**3+5**7
cores, S = (19,919,7,127), (11,23)
m, h = prod(cores), (t-s)//4
assert X<m<=2*X and Z**8<=X**5<(Z+1)**8
assert B%216==4 and (B-s)%16==(B-t)%16==4

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

g = {1:F(1)}
good = [p for p in range(7,Z+1,4) if prime(p) and gcd(p,J*h)==1]
assert set(cores+S)<=set(good)
for p in good:
    for d,w in list(g.items()):
        if d*p<=Z:
            g[d*p]=w*F(2,p-2)
V = sum(g.values())

def divs(ps):
    return [prod(p for p,b in zip(ps,row) if b)
            for row in product((0,1),repeat=len(ps))]

U,D = divs(S),divs(cores)
pairs = [(d,e) for d in D for e in D if lcm(d,e)==m and max(d,e)<=Z]
mu = lambda v: (-1)**sum(v%p==0 for p in cores+S)
num = lambda c: 2**sum(c%p==0 for p in S)
pref = lambda v: prod(F(p,p-2) for p in cores+S if v%p==0)
A = {(d,u):pref(d*u)*sum(w for n,w in g.items()
          if n<=Z//(d*u) and gcd(n,d*u)==1)/V for d in D for u in U}
diff = lambda d,r: sum(mu(u)*A[d,u] for u in U if r%u==0)
targets = list(range(B+J*((X-B)//J+1),2*X+1,J))
N = len(targets)

def block(c):
    ps = cores+tuple(p for p in S if c%p==0)
    lam = {d*u:mu(d*u)*A[d,u] for d in D for u in U if c%u==0}
    ds = divs(ps)
    W = sum(lam[d]*lam[e] for d in ds for e in ds if lcm(d,e)==m*c)
    hits = {}
    for n in targets:
        row = tuple(0 if (n-s)%p==0 else 1 if (n-t)%p==0 else -1 for p in ps)
        if -1 not in row:
            hits.setdefault(row,[]).append(n)
    for row in product((0,1),repeat=len(ps)):
        a,P = B,J
        for p,b in zip(ps,row):
            a += P*(((s,t)[b]-a)*pow(P,-1,p)%p)
            P *= p
        assert len(hits.get(row,()))==(2*X-a)//P-(X-a)//P
    assert all(len(set(row[:4]))>1 for row in hits)
    pure = -F(2*N*num(c),m*c)*W
    mixed = W*(sum(map(len,hits.values()))-F(14*N*num(c),m*c))
    print("window",c,*(v*10**9//1 for v in (W,pure,mixed)),hits)
    return W

T = {c:block(c) for c in sorted(U)}
print("input",X,Z,m,N,len(pairs))
P = prod(1-F(2,p) for p in S)
gp = lambda r: prod(F(2,p-2) for p in S if r%p==0)

for C in ([1,11,23],sorted(U)):
    K = {r:mu(r)*sum(F(mu(c)*num(c),c) for c in C if c%r==0) for r in U}
    direct = sum(F(num(c),c)*T[c] for c in C)
    assert direct==sum(mu(d)*mu(e)*K[r]*diff(d,r)*diff(e,r)
                       for d,e in pairs for r in U)
    if len(C)==4:
        assert all(K[r]==P*gp(r) for r in U)
    print("group",C,direct*10**9//1)

d,e = 19*919,19*7*127
assert (d,e) in pairs and gcd(d,e)==19 and 2*min(d,e)>Z
base = A[d,1]*A[e,1]
assert base>0 and all(diff(d,r)*diff(e,r)==base for r in U)
for a in (d,e):
    for r in U:
        raw = sum(mu(u)*sum(w for n,w in g.items()
                  if n<=Z//(a*u) and gcd(n,a*r)==1)
                  for u in U if r%u==0)
        assert diff(a,r)==pref(a)*raw/V
print("edge",d,e,P*gp(253))

full = sum(F(num(c),c)*T[c] for c in U)
first = sum(mu(d)*mu(e)*P*gp(r)*diff(d,r)*diff(e,r)
            for d,e in pairs for r in (1,11,23))
assert full<first and T[253]==0
print("full-minus-first",(full-first)*10**9//1,
      (-F(2*N,m)*(full-first))*10**9//1)

