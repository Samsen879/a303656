from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

X, J, B, r = 2**22, 432*49, 2164, 11
P, Z = isqrt(X), isqrt(isqrt(X**3))
S, T = 3**3+5, 3**9+5**7
cut = 4997812
assert B%216 == 4 and (B-T)%16 == (B-S)%16 == 4
assert all((B-u)%7 or (B-u)%49==0 for u in (S,T))
assert (S-T)%r

def primes(lo, hi):
    return [n for n in range(lo,hi+1) if n%4==3 and
            all(n%d for d in range(2,isqrt(n)+1))]

pairs = [(p,q) for p in primes(P//3+1,3*P//4)
              for q in primes(P//5+1,P//2)
              if p%12==q%12==7 and p>q and X<8*p*q and 6*p*q<=X
              and (T-S)%p and (T-S)%q]
assert len(pairs) == 155
assert all(q*q>Z and p*q>Z and p*r<=Z for p,q in pairs)

@lru_cache(None)
def lam(u, h, extra):
    # 返回 V_h(Z) 乘以实际 lambda，公共正分母不影响符号
    z = Z//(u*extra)
    weights = {1:F(1)}
    for ell in primes(11,z):
        if ell != extra and h%ell:
            for d,w in tuple(weights.items()):
                if d*ell <= z:
                    weights[d*ell] = w*F(2,ell-2)
    total = sum(weights.values())*F(u,u-2)
    return -total if extra==1 else total*F(extra,extra-2)

def periodic(lo, hi, y):
    return 0 if hi<=lo else (hi-y)//1-(lo-y)//1

def sign(x):
    return (x>0)-(x<0)

def replay(s,t,left,right,route):
    cell = range(B+J*((left-B)//J+1),right+1,J)
    direct, groups, main, weighted = [], defaultdict(list), F(0), F(0)
    a = r if route else 1
    D, h = J//4*a, (t-s)//4
    for p,q in pairs:
        v0 = ((B-t)//4)*pow(q,-1,J//4) % (J//4)
        if route:
            z = (-h*pow(q,-1,r))%r if route==1 else 0
            v0 += (J//4)*((z-v0)*pow(J//4,-1,r)%r)
        y = F((-h*pow(q,-1,p)-v0)*pow(D,-1,p)%p,p)
        lo = (F(left-t,4*q)-v0)/(D*p)
        hi = (F(right-t,4*q)-v0)/(D*p)
        hits = [(p,q,n) for n in cell if (n-s)%p==(n-t)%q==0
                and (not route or (n-(s if route==1 else t))%r==0)]
        assert periodic(lo,hi,y) == len(hits)
        assert hi-lo == F(right-left,J*a*p*q)
        direct += hits
        ground = F(len(cell),a*p*q)
        main += ground
        lp,lq = lam(p,h,1),lam(q,h,1)
        coeff = 2*lp*lq
        if route:
            lp_r,lq_r = lam(p,h,r),lam(q,h,r)
            coeff = 2*(lp_r*lq+lp*lq_r+lp_r*lq_r)
        weighted += coeff*(len(hits)-ground)
        groups[p,q%D,q//512].append((lo,hi,y))
    low = high = 0
    for g in groups.values():
        low += sum(periodic(max(l for l,_,_ in g),min(u for _,u,_ in g),y)
                   for _,_,y in g)
        high += sum(periodic(min(l for l,_,_ in g),max(u for _,u,_ in g),y)
                    for _,_,y in g)
    assert low <= len(direct) <= high
    return direct,(low,high),sign(len(direct)-main),sign(weighted)

for s,t in [(S,T),(T,S)]:
    print(s, [replay(s,t,X,2*X,j)[0] for j in (0,1,2)])
for lo,hi in [(X,cut),(cut,2*X)]:
    print(lo,hi,[replay(s,t,lo,hi,0)[2:] for s,t in [(S,T),(T,S)]])
J,B = 432,4
print([(len(d),box) for d,box,_,_ in
       [replay(S,T,X,2*X,0),replay(T,S,X,2*X,0)]])

