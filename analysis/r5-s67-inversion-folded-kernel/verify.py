from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm, prod

p = 2142*prod((7,11,13,17,19,23,29,31,37,41,43,47,53))+1
rows = ((29,26,6477847), (37,1,2248861), (41,39,2702803),
        (43,21,8111263), (47,15,13493983), (53,18,4231309))
qs = tuple(q for ell,s,q in rows)
r, M, N = prod(qs), prod(ell for ell,s,q in rows), p-1
L = lcm(*(q-1 for q in (p,*qs)))

def factors(n):
    out, ell = [], 2
    while ell*ell <= n:
        a = 1
        while n%ell == 0:
            n //= ell
            a *= ell
        if a > 1:
            out.append((ell,a))
        ell += 1
    return out + ([(n,n)] if n > 1 else [])

def dlog(g, x, P, n):
    b = isqrt(n)+1
    table = {pow(g,i,P): i for i in range(b)}
    step = pow(g,-b,P)
    for j in range(b):
        if x in table:
            return (j*b+table[x])%n
        x = x*step%P
    raise AssertionError(n)

def form(P):
    fs = factors(P-1)
    g = next(a for a in range(2,P) if pow(a,P-1,P)==1
             and all(gcd(pow(a,(P-1)//ell,P)-1,P)==1 for ell,_ in fs))
    v = []
    for base in (3,5):
        x = 0
        for _, a in fs:
            w = (P-1)//a
            x += dlog(pow(g,w,P),pow(base,w,P),P,a)*w*pow(w,-1,a)
        x %= P-1
        assert pow(g,x,P)==base%P
        v.append(x*(L//(P-1)))
    return v

v = {q: form(q) for q in (p,*qs)}
def order(q,i):
    return L//gcd(L,v[q][i])

def G(S):
    z = [(L,0), (0,L), *(v[q] for q in S)]
    return L*L//gcd(*(a*d-b*c for (a,b),(c,d) in combinations(z,2)))

subsets = [S for i in range(len(qs)+1) for S in combinations(qs,i)]
assert all(order(p,i)==N for i in (0,1))
assert all(order(q,i)%4==2 for q in (p,*qs) for i in (0,1))
for S in subsets:
    divisor = 2*prod(ell for ell,_,q in rows if q in S) if S else 1
    assert G((p,*S))//G(S)==N//divisor

u = G((p,*qs))//G(qs)
assert u==246896879229 and gcd(u,M)==1
assert 2**16*u<p and 2**16*u**3<p*p and 2**56*u**6<p**4
assert 19*2**61 < p < 2**90
assert all(35801<q<19*2**61 for q in qs)
assert gcd(p*r,2*3*5*17)==1

k = L//M*8*5**5
h = k*(sum(s*(M//ell)*pow(M//ell,-1,ell)
           for ell,s,_ in rows) % M)
assert all(pow(3,h,q)==pow(5,k,q)!=1 for q in (p,*qs))
assert N//gcd(N,k)==M and h%5**6==0 and h%5**7!=0
a = lcm(8,5**7,*(order(q,0) for q in qs))
b = lcm(8,*(order(q,1) for q in qs))
assert gcd(a,N)==gcd(b,N)==2*M

R = sum((-1)**(len(qs)-len(S))*F(prod(S),r*G(S)) for S in subsets)
V = R-F(1,r)
assert V*G(qs)>F(40522,100000)
j, rem = divmod(u,2*M)
assert (j,rem)==(26,1861324361)
gap = F((2*M-rem)*j*j+rem*(j+1)**2,u**3)-F(1,p-1)
assert p*gap>F(23093,10**9)
assert prod(ell-1 for ell,_,_ in rows)==4050708480
