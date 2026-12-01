"""Exact independent finite checks for the signed switch in #2190."""
from fractions import Fraction as F
from math import gcd, isqrt, prod

X=10**21
W=216*7*19*31*11*71
a=644012603
s=3**10+5**8
t=s+8*3**10
u,p=13805303,19612530529577539
v=23*47*p
N=t+67*v
assert (N%W,(N-s)%u,(N-t)%v)==(a,0,0)
assert X<N<=2*X
assert X**340<u**1000<=X**341 and X**920<v**1000<=X**921

def factor(n):
    d=2
    f={}
    while d<=isqrt(n):
        while n%d==0:
            f[d]=f.get(d,0)+1
            n//=d
        d=3 if d==2 else d+2
    if n>1:
        f[n]=f.get(n,0)+1
    return f

def inert_support(n):
    f=factor(n)
    return all(p%4==3 and j==1 for p,j in f.items())

assert factor(p-1)=={2:1,3:1,7:1,43:2,2423:1,104230307:1}
assert pow(3,p-1,p)==1 and all(pow(3,(p-1)//q,p)!=1 for q in factor(p-1))
assert inert_support(u) and all(k%4==3 for k in (23,47,p)) and len({23,47,p})==3
bad=23*u*66770641391
assert inert_support(66770641391) and X**920<bad**1000<=X**921
assert gcd(u,bad)==u and (t-s)%u
print('Native positive, negative and Lucas order:',N,v,bad,p-1)

# Full residue count for a smaller period with the same dyadic exponent.
# The two-character average on the v-side leaves exactly one r parity class.
Q=8*3*7*11
phi=sum(gcd(r,Q)==1 for r in range(Q))
units={r:pow(r,-1,Q) for r in range(1,Q,2) if gcd(r,Q)==1}
classes={c:{r for r in units if r%4==c} for c in (1,3)}
for b in units:
    for v,inv in units.items():
        rs=classes[b*v%4]
        r=b*inv%Q
        assert r in rs and (r*v-b)%Q==0 and F(2,phi)*len(rs)==1
print('Two-character residue identity at modulus',Q,'passed for every reduced (b,v)')
