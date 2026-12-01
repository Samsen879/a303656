import ast
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path

root=Path(__file__).resolve().parent
source=ast.parse((root/'sources/1885/check.py').read_text())
a={n.targets[0].id:ast.literal_eval(n.value) for n in source.body
   if isinstance(n,ast.Assign) and len(n.targets)==1 and
   isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('E','S','BASE')}
E,S,BASE=(a[x] for x in ('E','S','BASE'))
assert (E%128,S%128)==(64,64)
def mul(v,w,m=None):
    x,z=v; y,t=w
    u,r=x*y+250*z*t,x*t+y*z
    return (u,r) if m is None else (u%m,r%m)
def power(n,m=None):
    v=(1,0)
    for bit in bin(n)[2:]:
        v=mul(v,v,m)
        if bit=='1':
            v=mul(v,BASE,m)
    return v
def jac(a,m):
    a%=m
    s=1
    while a:
        if a%2==0:
            if m%8 in (3,5):
                s=-s
            a//=2
        else:
            if a%4==m%4==3:
                s=-s
            a,m=m%a,a
    return s if m==1 else 0
def v2(n):
    return (n&-n).bit_length()-1

M=4*3*5*11*23
x=power(64,M)[0]
assert x==14041 and (2*x*x-1)%M==x
assert jac(x,5)==1 and prod(jac(x,p) for p in (3,11,23))==-1
Q=(7,19,23,31)
P=prod(Q)
ts=[t for t in range(P) if all((E+S*t)//q%q==0 for q in Q)]
assert ts==[18000]
ts=[next((ts[0]+P*j) for j in range(32) if v2(E+S*(ts[0]+P*j))==k)
    for k in range(6,10)]
assert ts[:3]==[18000,112829,681803]
for i in range(6,10):
    D=power(2**i)[0]
    assert D%M==x
    signs=[]
    for t in ts[i-6:]:
        n=(E+S*t)%(2**(i+2))
        X,Z=power(n,D)
        W=(100*Z**4+36*Z**2+5)%D
        assert gcd(W,D)==1
        signs.append(jac(W,D))
    assert signs==[-1]+[1]*(9-i)
    print('depth',i,signs)

def firststop(h):
    seen=set()
    z=power(64,h)[0]
    while z not in seen:
        v=jac(z,h)
        if v!=1:
            return (v,6+len(seen))
        seen.add(z)
        z=(2*z*z-1)%h
    return (1,None)
assert firststop(41)==(1,None)
assert firststop(53)==(-1,7) and firststop(89)==(-1,9)
assert all(25601%d for d in range(2,isqrt(25601)+1)) and firststop(25601)==(0,6)
print('cycle, zero and first-minus controls pass')

# Compute exact occupancy over actual t, then independently contract the
# collision weights by multiplying coarse residue histograms.
L=3
C=Counter()
for t in range(P*2**L):
    n=E+S*t
    r=min(L,v2(n)-6)
    key=tuple(min(j,q-j) for q in Q if (j:=(n//q)%q)>=0)
    C[r,key]+=1
assert len(C)==7680*(L+1)
counters=[Counter(min(r,q-r) for r in range(q)) for q in Q]
for (r,keys),v in C.items():
    width=2**(L-1-r) if r<L else 1
    assert v==width*prod(c[j] for c,j in zip(counters,keys))
for m in (2,3,4):
    odd=prod(sum(F(v,q)**m for v in h.values()) for q,h in zip(Q,counters))
    closed=odd/(2**m-1)
    partial=sum(F(v,P*2**L)**m for (r,_),v in C.items() if r<L)
    assert partial+closed*F(1,2**(L*m))==closed
    assert closed==F(1,2**m-1)*prod(F(1+(q-1)*2**(m-1),q**m) for q in Q)
    if m==2:
        assert closed==F(440115,8992539241)
    print('collision upper',m,closed)

# The three independent exponent budgets in the BV, roughness and ramp steps.
assert F('0.2405')/F('0.240')==F(481,480)>1
assert F('.254')-F('.2535')==F(1,2000)
assert F('.490')+F('.012')>F('.5')
assert F('.491')+F('.001')-F('.240')==F('.252')
D=1000
M=216
s,t=3**8+5**8,3**16+5**8
primes=[p for p in range(7,D+1,4) if M%p and
        all(p%d for d in range(2,isqrt(p)+1))]
g={p:F(1+int((t-s)%p!=0),p) for p in primes}
terms=[(1,())]
for p in primes:
    terms.extend((p*d,fs+(p,)) for d,fs in terms[:] if p*d<=D)
def factors(n):
    r=[]
    for p in range(2,isqrt(n)+1):
        if p*p>n:
            break
        while n%p==0:
            r.append(p)
            n//=p
    if n>1: r.append(n)
    return [p for p in r if p%4==3]
norm=sum(prod(g[p]/(1-g[p]) for p in fs) for d,fs in terms)
for r,n,w in ((71,50040359,-351724),(71,50162183,-169656),(179,50059475,38604)):
    assert n%M==r and 50000000<n<=50200000
    l,v=factors(n-s),factors(n-t)
    assert len(l)==len(set(l))==len(v)==len(set(v))==2
    weighted=sum(prod(-1 if p in l or p in v else g[p]/(1-g[p]) for p in fs)
                 for d,fs in terms)/norm
    assert int(weighted*10**6)==w
    print('exact physical weight',r,n,l,v,w)
