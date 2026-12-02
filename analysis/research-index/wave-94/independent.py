from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd,isqrt,prod,lcm
from runpy import run_path

def mul(a,b,p):
    return ((a[0]*b[0]+250*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)

def power(a,j,p):
    s=(1,0)
    for bit in bin(j)[2:]:
        s=mul(s,s,p)
        if bit=="1":
            s=mul(s,a,p)
    return s

def factors(n):
    d=2
    while d*d<=n:
        if n%d==0:
            yield d
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        yield n

def panel():
    base=run_path("sources/pr-1400/verify.py")
    R,M=base["R"],base["M"]
    beta=39480499,2496966
    sieve=bytearray(b"\1")*12001
    sieve[:2]=b"\0\0"
    for r in range(2,110):
        if sieve[r]:
            sieve[r*r::r]=b"\0"*len(sieve[r*r::r])
    groups=defaultdict(list)
    period_sum=count=0
    for p in range(3,12001,4):
        if not sieve[p]:
            continue
        count+=1
        step=power(beta,2*M,p)
        T=p-1 if pow(250,(p-1)//2,p)==1 else p+1
        assert power(step,T,p)==(1,0)
        for r in list(factors(T)):
            while T%r==0 and power(step,T//r,p)==(1,0):
                T//=r
        assert all(power(step,T//r,p)!=(1,0) for r in factors(T))
        period_sum+=T
        start=power(beta,2*R,p)
        u,z=start
        S=[]
        for k in range(T):
            if (100*z**4+36*z*z+5)%p==0:
                S.append(k)
            u,z=mul((u,z),step,p)
            assert ((u,z)==start)==(k+1==T)
        if not S:
            continue
        H,K=power(beta,2*M*T,p*p)
        for k in S:
            u,z=power(beta,2*(R+M*k),p*p)
            assert H%p==1 and K%p==0
            dz=((H-1)//p*z+K//p*u)%p
            assert (400*z**3+72*z)*dz%p
        print("active",p,T,S)
        groups[T].append((p,S))
    assert count==730 and len(groups)==25 and sum(map(len,groups.values()))==27
    assert {T for T,G in groups.items() if len(G)>1}=={1973,2993}
    moduli=[]
    density=F(1)
    for T,G in groups.items():
        flat=[r for p,S in G for r in S]
        assert len(flat)==len(set(flat)) and 0 not in flat
        moduli.append(T*prod(p for p,S in G))
        density*=1-sum(F(len(S)*p,T*(p+1)) for p,S in G)
    assert all(gcd(a,b)==1 for a,b in combinations(moduli,2))
    assert F(9180345398083321,10**16)<density<F(9180345398083323,10**16)
    print("all periods",count,"total residue visits",period_sum,"unit-only period",lcm(*groups))
    print("density",density)

def log_lo(x):
    v=(x-1)/(x+1)
    return 2*sum(v**(2*i+1)/F(2*i+1) for i in range(12))

def log_hi(x):
    v=(x-1)/(x+1)
    return log_lo(x)+2*v**25/(25*(1-v*v))

def envelope():
    end=F(21,25)
    assert log_lo(F(84,19))-(end-F(19,100))-F(4,5)>F(1,40)
    result=F(1)
    for j in range(95,250):
        x,y=F(j,500),F(j+1,500)
        c=F(10,3)*x
        bounds=[y,*[t for t in (1-c,1-c/2) if y<t<end],end]
        val=F()
        for a,b in zip(bounds,bounds[1:]):
            mid=(a+b)/2
            if 1-mid>=c:
                A,B=F(1),F(-1)
            elif 2*(1-mid)>=c:
                A,B=c,F(0)
            else:
                A,B=F(2),F(-2)
            val+=A*log_lo(b/a)+B*(b-a)
        f=F(1) if x<F(1,4) else min(F(1),4*y*log_hi(1/x-1))
        result=min(result,val-F(4,5)*f)
    assert result>F(1,40)
    print("analytic-piece integral enclosure",result.numerator*10**9//result.denominator,
          "billionths; margin < -1/32")

def denominator():
    # A clean original congruence cell with a permitted artificial cutoff.
    C,R,ell,h,z=55,19,43,-6552,31
    M=168*C*ell
    base_s=3206
    pstar=((443-base_s)//9)*pow(C,-1,168)%168
    r20=(h+C*pstar)*pow(R,-1,168*C)%(168*C)
    r2=r20+168*C*((-r20+h*pow(R,-1,ell))*pow(168*C,-1,ell)%ell)
    u=(R*r2-h)//(C*ell)
    assert R*r2-C*ell*u==h and gcd(r2,M)==1
    for Q in (19,59,121):
        a,delta,full={},{},{}
        for p in range(2,Q):
            if any(p%d==0 for d in range(2,isqrt(p)+1)):
                continue
            n1=sum((r2+M*j)%p==0 for j in range(p))
            n2=sum((r2+M*j)%p==0 or (p<z and (u+168*R*j)%p==0) for j in range(p))
            a[p]=F(n1,p-n1)
            full[p]=F(n2,p-n2)
            delta[p]=full[p]-a[p]
        def weight(d,values):
            ps=list(factors(d))
            return prod(values[p] for p in ps) if prod(ps)==d else 0
        direct=sum(weight(d,full) for d in range(1,Q))
        expanded=sum(weight(b,delta)*weight(d,a) for b in range(1,Q)
                     for d in range(1,(Q-1)//b+1) if gcd(d,b)==1)
        assert direct==expanded
    print("literal two-form root counts and exact G(Q) expansion passed")

if __name__=="__main__":
    panel()
    envelope()
    denominator()
