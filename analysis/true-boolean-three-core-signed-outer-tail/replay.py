from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, prod

def replay(X, Z, s, t, B, hist):
    assert 0<s<t<X and (B-s)%16==(B-t)%16==4
    h = (t-s)//4
    primes = [p for p in range(11,Z+1,4) if h%p and
              all(p%d for d in range(3,isqrt(p)+1,2))]
    tab = {1:(F(1),1,F(1),frozenset())}
    for p in primes:
        for d,(g,mu,A,S) in list(tab.items()):
            if d*p<=Z:
                tab[d*p] = (g*F(2,p-2),-mu,A*F(p,p-2),S|{p})
    keys = sorted(tab)
    fac = {d:v[3] for d,v in tab.items()}

    def core(p,r,q):
        return (p<r<q and p**4>X and q*q>2*X and (p*r)**2>2*X
                and 2*q*r<=X and q*p>Z and max(Z//q,Z//(p*r))<p)
    @lru_cache(None)
    def V(y):
        return sum(tab[d][0] for d in keys if d<=y)
    @lru_cache(None)
    def lam0(d):
        _,mu,A,_ = tab[d]
        return mu*A*sum(tab[e][0] for e in keys if d*e<=Z and gcd(d,e)==1)

    def local(u):
        return u%7!=0 or (u%49==0 and u%343!=0)
    def w(n):
        return (F(8,7)-F(hist[n%7],9))**-2
    N = [n for n in range(X+1+(B-X-1)%432,2*X+1,432)
         if local(n-s) and local(n-t)]
    P = sum(map(w,N))
    masks = {n:{p for p in primes if (n-s)*(n-t)%p==0} for n in N}

    ms, weights = {}, Counter()
    for i,d in enumerate(keys):
        for e in keys[i:]:
            if d*e<=2*X:
                continue
            S = fac[d]|fac[e]
            if len(S)<3:
                continue
            p,r,q = sorted(S)[-3:]
            if not core(p,r,q):
                continue
            m = d*e//gcd(d,e)
            ms[m] = S
            weights[m] += (1 if d==e else 2)*lam0(d)*lam0(e)
    hits = [(n,m) for m,S in ms.items() for n in N if S<=masks[n]]
    direct_hit = sum(w(n)*weights[m] for n,m in hits)
    direct_ground = P*sum(weights[m]*F(2**len(S),m) for m,S in ms.items())

    @lru_cache(None)
    def amp(y,n):
        return sum(g*prod(1-F(l,2) for l in S&masks[n])
                   for d,(g,_,_,S) in tab.items() if d<=y)

    small = [p for p in primes if p**4>X]
    hit = ground = num = 0
    for i,p in enumerate(small):
        for j in range(i+1,len(small)):
            r = small[j]
            a = p*r
            if a>Z or a*a<=2*X:
                continue
            for q in small[j+1:]:
                if 2*q*r>X:
                    break
                if not core(p,r,q):
                    continue
                num += 1
                c = -2*prod(F(l,l-2) for l in (p,r,q))
                ground += 8*P*c*V(Z//max(q,a))/(q*a)
                for n in N:
                    if {p,r,q}<=masks[n]:
                        hit += w(n)*c*amp(Z//q,n)*amp(Z//a,n)
    assert (hit,ground)==(direct_hit,direct_ground)
    assert (len(ms)>num)==(Z==3500) and ground<0
    k = F(10**6)/V(Z)**2
    print(Z,B,s,t,len(N),num,len(ms),len(hits),
          *[k*v//1 for v in (hit,ground,hit-ground)],min(hits,default=None))

for X,Z in ((2**20,4096),(2**15,3500)):
    replay(X,Z,152,2312,220,[0,2,2,1,2,1,1])
    replay(X,Z,368,19808,4,[0,2,2,1,2,1,1])
    replay(X,Z,8,16808,220,[0,9,0,0,0,0,0])
    replay(X,Z,176,16976,4,[0,9,0,0,0,0,0])
assert F(4,1125)<(F(1,16)-F(4,1875))**2
