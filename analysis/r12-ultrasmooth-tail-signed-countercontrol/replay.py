from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X, J, B = 2**18, 432, 220
Z = isqrt(isqrt(isqrt(X**5)))
s, t = 3**3+5**3, 3**3+5**7
h = (t-s)//4
ps = (7,19,31,67)
m = prod(ps)
assert X < m <= 2*X and Z**8 <= X**5 < (Z+1)**8
assert all(p**8 < X**3 and gcd(p,J*h)==1 for p in ps)
assert B%216==4 and (B-s)%16==(B-t)%16==4

def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

good = [p for p in range(7,Z+1,4) if prime(p) and gcd(p,J*h)==1]
assert all(p in good for p in ps)
g = {1:F(1)}
for p in good:
    for d,value in list(g.items()):
        if d*p <= Z:
            g[d*p] = value*F(2,p-2)
V = sum(g.values())

def lam(d):
    if d>Z:
        return F(0)
    gp = prod(F(p,p-2) for p in ps if d%p==0)
    sign = (-1)**sum(d%p==0 for p in ps)
    return sign*gp*sum(v for e,v in g.items()
                       if e<=Z//d and gcd(e,d)==1)/V

ds = [prod(p for p,b in zip(ps,row) if b)
      for row in product((0,1),repeat=4)]
pairs = [(d,e) for d in ds for e in ds if max(d,e)<=Z and lcm(d,e)==m]
assert len(pairs)==6 and all(d*e==m for d,e in pairs)
W = sum(lam(d)*lam(e) for d,e in pairs)
assert W > 0

def crt(a,u,b,v):
    return a+u*((b-a)*pow(u,-1,v)%v)

def count(a,p):
    return (2*X-a)//p-(X-a)//p

Nb = count(B,J)
hits = {}
for row in product((0,1),repeat=4):
    a,P = B,J
    for p,b in zip(ps,row):
        a,P = crt(a,P,(s,t)[b],p),P*p
    literal = [n for n in range(B+J*((X-B)//J+1),2*X+1,J)
               if all((n-(s,t)[b])%p==0 for p,b in zip(ps,row))]
    assert count(a,P)==len(literal)
    if literal:
        hits[row]=literal
assert hits=={(1,1,0,1):[470236]}
n = 470236
d1,d2 = gcd(n-s,m),gcd(n-t,m)
assert d1*d2==m and 400*Nb<m
# eta=1/4 时，真实命中和模数均有短光滑见证。
assert 7**8>X and (n-t)%7==0 and 7**8<=X*67**8
assert 31**4>X and m%31==0 and 31**4<=X*67**4
ground = F(Nb,m)*W
print("data",X,Z,m,Nb,len(pairs))
print("hits",hits,d1,d2)
print("floors x 10^9",*(v*10**9//1 for v in (W,-ground,W-ground)))
print("ratio",F(m-Nb,Nb))

