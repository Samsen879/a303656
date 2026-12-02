from collections import Counter
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt
from runpy import run_path

v = run_path("verify.py")
R,M,pell = (v[x] for x in ("R","M","pell"))
H = 10**12

def W(z):
    return 100*z**4+36*z*z+5

def count(a,m):
    return (H-1-a)//m-(-1-a)//m

def digest(x):
    return sha256(repr(x).encode()).hexdigest()

def join(a,m,b,n):
    d = gcd(m,n)
    if (b-a)%d:
        return None
    q = n//d
    j = (b-a)//d*pow(m//d,-1,q)%q if q>1 else 0
    return a+m*j,m*q

def orbit(p):
    base = (u,z) = pell(2*R,p)
    g,h = pell(2*M,p)
    roots = []
    for k in range(p+1):
        if W(z)%p == 0:
            roots.append(k)
        u,z = (u*g+250*z*h)%p,(u*h+z*g)%p
        if (u,z) == base:
            return k+1,roots
    raise AssertionError(p)

rows,side,roots_log,depth_log = {},{},[],[]
for p in range(3,65001,4):
    if any(p%d == 0 for d in range(2,isqrt(p)+1)):
        continue
    T,S = orbit(p)
    if not S:
        continue
    g,h = pell(2*M*T,p*p)
    assert (g%p,h%p) == (1,0)
    side[p] = 1 if pow(10,(p-1)//2,p)==1 else -1
    row,first = [],[]
    for s in S:
        u,z = pell(2*(R+M*s),p*p)
        D = (400*z**3+72*z)*(((g-1)*z+u*h)//p)%p
        inv = pow(D,-1,p)
        a,m,r = s,T,0
        while count(a,m):
            q = p**(r+2)
            w = W(pell(2*(R+M*a),q)[1])%q
            assert w%(q//p) == 0
            digit = -(w//(q//p))*inv%p
            b = a+digit*m
            assert W(pell(2*(R+M*b),q)[1])%q == 0
            if r==0:
                first.append(b%p)
            if r%2==0:
                row += [(a,m,1),(b,m*p,-1)]
            a,m,r = b,m*p,r+1
        depth_log.append((p,T,s,r,a))
    rows[p] = row
    roots_log.append((p,(T,S,first)))

assert digest(roots_log) == (
    "24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a")
assert digest(depth_log) == (
    "29f1418933657e6a48e4324b357d0c0d8732888f589c96a022c59629486dfe83")

N,J = Counter(),Counter()
for p in rows:
    N[side[p]] += sum(c*count(a,m) for a,m,c in rows[p])
for p,q in combinations(rows,2):
    total = 0
    for a,m,c in rows[p]:
        for b,n,d in rows[q]:
            x = join(a,m,b,n)
            if x is not None:
                total += c*d*count(*x)
    assert total >= 0
    J[tuple(sorted((side[p],side[q])))] += total

assert (N[-1],N[1]) == (33127431235,93424684979)
assert (J[-1,-1],J[-1,1],J[1,1]) == (351408384,3093242529,3976615962)
print(N,J,Counter(r for _,_,_,r,_ in depth_log),sum(map(len,rows.values())))
