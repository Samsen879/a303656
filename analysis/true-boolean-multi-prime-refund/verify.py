from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod

p,q=727,739
S=(23,31)
m=p*q
X,Z=7*m,q*prod(S)+1
s,t=32,368
assert (s,t)==(3**3+5,3**5+5**3)
h=(t-s)//4
J,b=21168,1732
n_values=list(range(b+J*((X-b)//J+1),2*X+1,J))
assert len(n_values)==178
assert all(n%216==4 and ((n-s)%16,(n-t)%16)==(4,4)
           and (n-s)%7 and (n-t)%7 for n in n_values)
assert all(((n-u)//4)%12==5 and (n-u)%m for n in n_values for u in (s,t))
assert X<8*m<=2*X and 6*m<=X and q*prod(S)<=Z<m
def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
assert all(prime(k) and k%4==3 and h%k for k in (*S,p,q))
assert p%12==q%12==7
C=[1,*S,prod(S)]
for c in C:
    primes=[r for r in S if c%r==0]
    for u,v in ((s,t),(t,s)):
        for sides in product((0,1),repeat=len(primes)):
            d,e=m,1
            for r,j in zip(primes,sides):
                if j: e*=r
                else: d*=r
            assert not any((n-u)%d==0 and (n-v)%e==0 for n in n_values)

def good_factor(d, support):
    ans=[]
    for r in support:
        if r*r>d: break
        if d%r==0:
            ans.append(r)
            d//=r
            if d%r==0: return None
    if d>1:
        if d not in support: return None
        ans.append(d)
    return ans

def refund(support):
    # lambda_d multiplied by its common normalizer, which cancels.
    @lru_cache(None)
    def weight(d):
        assert d<=Z
        primes=good_factor(d,support)
        v=Q(0)
        for k in range(1,Z//d+1):
            if gcd(k,d)>1: continue
            a=good_factor(k,support)
            if a is not None: v+=prod(Q(2,r-2) for r in a)
        return (-1)**len(primes)*prod(Q(r,r-2) for r in primes)*v
    def coeff(c):
        ds=[d for d in C if c%d==0]
        return 2*sum(weight(p*a)*weight(q*b) for a in ds for b in ds if lcm(a,b)==c)
    coeffs=[coeff(c)/coeff(1) for c in C]
    ratio=sum(v*Q(2**sum(c%r==0 for r in S),c) for v,c in zip(coeffs,C))
    return coeffs,ratio
limited,ratio=refund(tuple(sorted((*S,p,q))))
assert limited==[1,-1,-1,1]
assert ratio==Q(609,713)
print("native targets",len(n_values),"restricted ratios",limited,"net",ratio)
real_support=tuple(sorted({p,q}|{r for r in range(11,Z//p+1,4) if prime(r) and h%r}))
full,full_ratio=refund(real_support)
# Even though the common normalizer cancels, all good d needed in the
# remaining V_sums are counted: every tested k is at most Z/p.
assert full != limited and Q(609,713)<full_ratio<1
print("full-support finite net",full_ratio, float(full_ratio))
