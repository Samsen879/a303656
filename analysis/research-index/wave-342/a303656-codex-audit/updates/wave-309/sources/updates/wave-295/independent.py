"""Independent prime sieve, clock bounds, knapsack and literal tail-domain controls."""
from array import array
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
Y=35801

def primes_upto(B):
    isprime=bytearray(b"\1")*(B+1)
    isprime[:2]=b"\0\0"
    for p in range(2,isqrt(B)+1):
        if isprime[p]:
            isprime[p*p::p]=bytes(1+(B-p*p)//p)
    return isprime

def gate(b):
    B=2**b
    isprime=primes_upto(B)
    # Only odd half-orders of odd primes q=3 mod 4 need factorization.
    half=(B-1)//2
    spf=array("I",[0])*(half//2+1)
    for p in range(3,isqrt(half)+1,2):
        if isprime[p]:
            for j in range(p*p>>1,half//2+1,p):
                if not spf[j]:
                    spf[j]=p
    def factors(x):
        while x>1:
            r=spf[x>>1] or x
            yield r
            while x%r==0:
                x//=r
    groups=defaultdict(list)
    for q in range(Y+2,B,4):
        if isprime[q]:
            order=(q-1)//2
            for r in tuple(factors(order)):
                while order%r==0 and pow(9,order//r,q)==1:
                    order//=r
            assert pow(9,order,q)==1
            factors_order=tuple(factors(order))
            assert all(pow(9,order//r,q)!=1 for r in factors_order)
            if factors_order:
                groups[factors_order[-1]].append(q)
    M=10**24
    lo=0
    buckets=defaultdict(list)
    for r,qs in groups.items():
        D=F(prod(q-2 for q in qs),prod(q-1 for q in qs))
        x=M*(1-F(1,r))*(1-D)
        lo+=x.numerator//x.denominator
        buckets[r.bit_length()-1].append(-(-x.numerator//x.denominator))
    # A feasible budget can buy at most floor(49/cost) items at each cost.
    # Replacing any other item by an unused better item of that cost is harmless.
    dp=[0]*50
    for cost,weights in sorted(buckets.items()):
        assert cost>0
        for w in sorted(weights,reverse=True)[:49//cost]:
            before=dp[:]
            dp[cost:]=[max(before[i],before[i-cost]+w) for i in range(cost,50)]
    v=F(lo-dp[49],M)
    assert v>0
    g=10**9/(1+v+v*v/2)
    return sum(map(len,groups.values())),len(groups),lo,dp[-1],-(-g.numerator//g.denominator)

def ln_lo(x):
    d=(x-1)/(x+1)
    return 2*sum((d**j/j for j in range(1,81,2)),F())

def domain_and_terminal():
    # The old reciprocal-log guard 2.51/log(H3)<.12 fails at H3=2^30.
    # Instead use the exceptional-safe 2.50637 and log log(3^a-1).
    L2=ln_lo(F(2))
    assert ln_lo(F(3))-F(7,10*2**30)>F(2197,2000)
    L=30*L2+ln_lo(F(2197,2000))
    assert F(250637,100000)/L<F(3,25)
    assert L>F(20887,1000)
    assert 30*F(694,1000)<F(251,12)
    for s,Z,H3,H5,depth in (
        (62,2**60,32768**2,17947**2,(25,14)),
        (63,18*2**57,35000**2,1000**2,(26,14)),
    ):
        c=F(99,100)*F(693147,10**6)*2**s
        C=c/F(99,100)
        K=F(167,500)*H3**2+F(49,100)*H5**2
        assert 2**50<Z and min(H3,H5)>=10**6 and max(H3,H5)>=10**9
        assert Z>=3**31 and C/2-F(1001,1000)*Z-K-230*F(694,1000)>0
        assert 2**(s-13)>4*60011+400 and c>=2**55
        for p,e in zip((5,17),depth):
            assert p**e<=Z<p**(e+1) and (p-1)*p**e>max(H3,H5)
    ps=primes_upto(Y)
    U=prod(F(p,p-1) for p in range(7,Y+1,4) if ps[p])
    assert sum(ps[p] for p in range(7,Y+1,4))==1913
    assert F(2484485958,10**9)<U<F(2484485959,10**9)
    data=json.loads((HERE/"sources/posterior.json").read_bytes())
    U=F(2484485959,10**9)
    lo2=sum((F(1,j*2**j) for j in range(1,121)),F())
    grid=10**40
    for prefix in ("caps_safe_K42_lt_2_over_3","caps_finite_K42_lt_277_over_1000"):
        A={}
        for j in range(20,51):
            x=U**2/(F(3,5)*j*lo2)
            upper=F(isqrt(int(x*grid**2))+1,grid)
            A[j]=F(data[prefix][str(j)],10**24)*min(F(1),upper)
        out={}
        for j in A:
            g=F(877845847 if j<24 else 803457356,10**9)
            out[j]=g*A[j]+(1-g)*A[50]
        assert out[50]==A[50]>0
        assert all(A[j]>=out[j]>=out[j+1] for j in range(20,50))
    print("exact narrower s62 domain, all q prefixes contained, both nonzero terminal caps")

def cycle(a,p):
    seq=[1]
    while (x:=seq[-1]*a%p)!=1:
        seq.append(x)
    return seq

def small_clock():
    # Base-9 order groups 3,5 are genuinely missing from the same anchor p-1.
    p,qs=23,(7,11)
    ds=(3,5)
    for q,r in zip(qs,ds):
        assert len(cycle(9,q))==r and (p-1)%r
    mod=p*prod(qs)
    labels=[(a+b)%mod for a in cycle(9,mod) for b in cycle(pow(5,18,mod),mod)]
    def rho(modulus):
        counts=Counter(v%modulus for v in labels)
        return F(sum(k*k for k in counts.values()),len(labels)**2)
    u=prod(F(q,q-1) for q in qs)
    # Directly average the true normalized posterior at p over both coordinates.
    numerator=F()
    for t7 in range(7):
        for t11 in range(11):
            counts=Counter(v%p for v in labels if v%7!=t7 and v%11!=t11)
            numerator+=sum(v*v for v in counts.values())
    actual=u*u*numerator/(77*len(labels)**2)
    D=prod(F(q-2,q-1) for q in qs)
    expanded=u*D*(rho(p)+rho(p*7)/5+rho(p*11)/9+rho(mod)/45)
    assert actual==expanded
    assert rho(7*p)<=rho(p)/3 and rho(11*p)<=rho(p)/5 and rho(mod)<=rho(p)/15
    bound=u*rho(p)*prod(F(q-2,q-1)+F(1,(q-1)*r) for q,r in zip(qs,ds))
    assert actual<=bound
    print("same anchor posterior exact finite control",actual,"group bound",bound)

if __name__=="__main__":
    domain_and_terminal()
    small_clock()
    for b,expected in (
        (20,(39158,10932,138922128257252082756581,8300910733819975015548,877845847)),
        (24,(537193,122724,229928505322716410492264,9583367422676032597847,803457356)),
    ):
        result=gate(b)
        assert result==expected,(b,result)
        print(b,*result,flush=True)
