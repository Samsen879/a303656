from collections import Counter
from hashlib import sha256
from math import gcd, isqrt, prod
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell,W = (f[k] for k in ("E","S","BASE","pell","W"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")

def cube_ceil(n):
    lo,hi = 0,1<<((n.bit_length()+2)//3)
    while hi-lo>1:
        mid = (hi+lo)//2
        if mid**3<n:
            lo = mid
        else:
            hi = mid
    return hi

def split(n):
    root = isqrt(n)
    if root*root==n:
        return root,0
    L = cube_ceil(n)
    for d in range(2,L+1):
        if n%d==0:
            return d,0
    for k in range(1,L+1):
        A = 4*k*n
        for a in range(isqrt(A-1)+1,isqrt(A+L*L)+1):
            b = isqrt(a*a-A)
            if a*a-A==b*b:
                g = gcd(a+b,n)
                if 1<g<n:
                    return g,k
    return n,0

def factor(n):
    out = Counter()
    pending = [(n,1)]
    while pending:
        n,e = pending.pop()
        if n==1:
            continue
        d,_ = split(n)
        if d==n:
            out[n] += e
        elif n==d*d:
            pending.append((d,2*e))
        else:
            pending.extend(((d,e),(n//d,e)))
    return out

def canonical_count(z):
    assert z!=0 and z%2==0
    factors = factor(W(z))
    if any(p%4==3 and e%2 for p,e in factors.items()):
        return 0
    return prod(e+1 for p,e in factors.items() if p%4==1)//2

def trial(n):
    out = Counter()
    for d in range(2,isqrt(n)+1):
        while n%d==0:
            out[d] += 1
            n //= d
        if d*d>n:
            break
    if n>1:
        out[n] += 1
    return out

for n in range(2,1500):
    assert factor(n)==trial(n)
assert split(W(6))==(223,24) and split(W(84))==(3301,457)
for z,count in ((4,1),(6,0),(8,0),(22,2),(84,2)):
    n = W(z)
    direct = sum(isqrt(n-a*a)**2==n-a*a
                 for a in range(1,isqrt(n)+1,2))
    assert canonical_count(z)==direct==count

def raw(t,m):
    return W(pell(E+S*t,m)[1])%m

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

a,M = 3296195876931712757232533829,4653681776289980415107051899
for p,e,u in ((6829,3,772),(7793,1,6585),(9421,1,8742)):
    assert prime(p) and p%4==1
    assert raw(a,p**(e+1))==u*p**e
    assert pell(S*M,p**(e+1))==(1,0)

p,T = 5483,2741
assert prime(p) and p%4==3 and prime(T)
assert pell(S,p)==(3109,5389) and pell(S*T,p)==(1,0)
for b,e,u,want in (
    (10699913,2,686,148535400121123898377357733760690486020),
    (50883536568,3,1071,695004808567556469741046397790203903330404),
):
    m = T*p**e
    t = a+M*((b-a)*pow(M,-1,m)%m)
    assert t==want
    assert raw(t,p**(e+1))==u*p**e
    assert pell(S*M*m,p**(e+1))==(1,0)
    print("native",t,"period",M*m,"v5483",e)