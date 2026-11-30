from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm

X, Z, J, M = 2**20, 128, 432, 7**3
norm = bytearray(2*X+1)
for x in range(isqrt(2*X)+1):
    for y in range(x, isqrt(2*X-x*x)+1):
        norm[x*x+y*y] = 1

def good(p):
    return p > 7 and p%4 == 3 and all(
        p%d for d in range(3, isqrt(p)+1, 2))

def local(u):
    return u%7 != 0 or (u%49 == 0 and u%M != 0)

def replay(A, B, c, d, e, f, cell, profile):
    s, t = A**c+B**d, A**e+B**f
    h = (t-s)//4
    assert s%16 == t%16 and s%3 == t%3 == 2 and 0<s<t<X
    def sites(r):
        return range(X+1+(r-X-1)%J, 2*X+1, J)
    assert all(not norm[n-s] and not norm[n-t] for n in sites(224-cell))
    vals = [n for n in sites(cell) if local(n-s) and local(n-t)]
    def w(n):
        return profile[n%7]**-2

    table = {1: (F(1), 1, F(1))}
    primes = [p for p in range(8,Z+1) if good(p) and h%p]
    for p in primes:
        for a,(g,mu,P) in list(table.items()):
            if a*p <= Z:
                table[a*p] = (g*F(2,p-2), -mu, P*F(p,p-2))
    V = sum(q[0] for q in table.values())
    lam = {a: mu*P*sum(q[0] for k,q in table.items()
                       if k*a <= Z and gcd(k,a)==1)/V
           for a,(_,mu,P) in table.items()}
    W = Counter()
    for a in lam:
        for b in lam:
            W[lcm(a,b)] += lam[a]*lam[b]
    raw = sum(w(n)*sum(v for a,v in lam.items()
                        if (n-s)*(n-t)%a==0)**2 for n in vals)

    # 独立按实际 CRT 根计算，不从 raw 反推余项。
    pre = sum(map(w, vals))
    allowed = [a for a in range(M) if local(a-s) and local(a-t)]
    ground = rem = 0
    for m,wm in W.items():
        roots, mm = [0], 1
        for p in primes:
            if m%p==0:
                roots = [r+mm*((u-r)*pow(mm,-1,p)%p)
                         for r in roots for u in (s%p,t%p)]
                mm *= p
        assert mm==m
        hit = 0
        for a in allowed:
            k = cell+J*((a-cell)*pow(J,-1,M)%M)
            for r in roots:
                j = k+J*M*((r-k)*pow(J*M,-1,m)%m)
                hit += w(a)*((2*X-j)//(J*M*m)-(X-j)//(J*M*m))
        rho = F(len(roots), m)
        ground += wm*rho
        rem += wm*(hit-pre*rho)
    assert ground == 1/V and raw == pre/V+rem

    true = [n for n in sites(cell) if norm[n-s] and norm[n-t]]
    bigger = [p*p for p in range(9,isqrt(2*X)+1,2) if good(p)]
    keep = [n for n in true if (n-s)%M and (n-t)%M
            and all((n-s)%q and (n-t)%q for q in bigger)]
    assert keep and all(local(n-s) and local(n-t) for n in keep)
    assert raw >= sum(map(w, keep))
    print(A,B,cell,s,t,len(vals),len(true),len(keep),rem*10**6//1)

for A,B,c,d,e,f in ((3,5,3,3,7,3),(7,13,1,0,5,0)):
    hist = Counter((pow(A,c+20*i,7)+pow(B,d+20*j,7))%7
                   for i in range(2,5) for j in range(2,5))
    H = [hist[a] for a in range(7)]
    profile = [F(8,7)-F(v,9) for v in H]
    var = sum((v-1)**2 for v in profile)/7
    assert sum(profile)==7
    for shift,cell in ((0,220),(2,4)):
        dc,dd = (shift,0) if A==3 else (0,shift)
        replay(A,B,c+dc,d+dd,e+dc,f+dd,cell,profile)
    print(H,var,var/(1+var))
for h in (1,7,49,0):
    print("local",h,F(sum(local(a) and local(a-h) for a in range(M)),M))

