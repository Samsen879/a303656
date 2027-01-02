"""From here: python3 -I -B -S code/threshold.py | cmp - code/receipts/threshold.txt"""
from math import gcd,prod,isqrt
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations
from functools import lru_cache

def constants():
    a=2**30
    assert a>1000*30 and 1024**2<=a
    assert 16000*(3*a)**2< (3*a)**4
    # All bounds decrease on a>=2^30 when x is replaced by a^1000
    # and eta by 1024/sqrt(a), or the other stated extreme.
    x=a**1000
    eta=F(1024,isqrt(a))
    assert 30*F(a*a,x)+2*F(a,isqrt(x))<eta/64
    assert F(8192*a**3,x)<eta**2/2
    assert 4+F(a*a,x)<3*eta*a/32
    assert F(3,a)<eta/32 and F(2*a*a,x)<eta/64
    assert (120*(3*a)**4+25*a+3)*16*a<eta*x
    # Bounds for the two products in (408) using the endpoint expansion.
    for h in (eta,1):
        assert (1+(1-7*h/32+h/64)/a)*(1-F(1,a)+F(2,a*a))<=1-h/(6*a)
        assert (1+(1-9*h/32)/a)*(1-F(1,a)+31*h/(64*a))>=1+h/(6*a)
        assert (1+h/(16*a))**2<1+h/(6*a)
    assert F(49,50)**2/2>F(69,100)**2
    print("constants PASS",a,eta)

def relations():
    count=0
    for d in [15,45,105,225,315,525,1155]:
        phi=sum(gcd(j,d)==1 for j in range(d))
        for J in (1,2,3,5,7,11,14):
            bad=set()
            for v in range(1,J+1):
                for t in range(d):
                    if min(v*t%d,-v*t%d)<=J:bad.add(t)
            assert len(bad)*phi<=9*J**2*d
            count+=1
    print("nonprimitive checks",count)

def pairs(p):
    return product(range(p),repeat=2)

def ratio(a,b,p):
    return 0 if not a*b else a*pow(b,-1,p)%p

@lru_cache(None)
def freq(p):
    z=Counter(ratio(a,b,p) for a,b in pairs(p))
    assert z[0]==2*p-1 and all(z[i]==p-1 for i in range(1,p))
    return z

def top(p):
    # Count actual union and choose the first witness on it.
    z=Counter()
    for a,b in pairs(p):
        if a*b:z[ratio(a,b,p)]+=1
        elif a==b==0:z[1]+=1
    assert sum(z.values())==1+(p-1)**2 and max(z.values())==p
    return z

def early(p):
    h=(p-1)//2
    sets=[set(range(1,h+1)),set(range(h+1,p))]
    bad={(a,b) for a,b in pairs(p) if any((a-b*t)%p==0 for t in sets[0])}
    assert 2*len(bad)<p*p and len(bad)==1+h*(p-1)
    z=Counter(ratio(a,b,p) for a,b in pairs(p) if (a,b) not in bad)
    assert all(z[t]==p-1 for t in sets[1])
    m=F(sum(z[t] for t in sets[1]),sum(z.values()))
    assert m==F(2*h,p+3)
    return h,m

def toy():
    B=15
    anchor=sum((a-2*b)%B==0 for a,b in pairs(B))
    assert anchor==B
    P1=F(anchor,B**2)
    A0=1
    for p in (31,37):
        h,m=early(p)
        A0*=h
        P1*=m
    primes=(41,43,47)
    R=[r for i in (1,2) for r in combinations(primes,i)]
    Q=[q for q in range(101,257) if all(q%i for i in range(2,isqrt(q)+1))]
    S=sum(F(1,prod(r)) for r in R)
    denom=prod(primes)**2
    charge=damage=overlaps=mu_sum=F()
    patterns=shared=0
    slopes=[]
    for q in Q:
        high=top(q)
        alpha=F(sum(high.values()),q*q)
        # At the smallest common factor these include deliberate collisions.
        tr=[{p:1+(q+(n if p!=41 else 0))%(p-1) for p in rr}
              for n,rr in enumerate(R)]
        slopes+=tr
        groups=[]
        for p in primes:
            z=freq(p)
            active={t[p] for t in tr if p in t}
            groups.append([(i,z[i]) for i in sorted(active)]+[(-1,p*p-sum(z[i] for i in active))])
        u=pair=0
        marg=[0]*len(R)
        # Sum all low-unit patterns including exact coincidences.
        for row in product(*groups):
            patterns+=1
            z=prod(b for a,b in row)
            rat={p:y[0] for p,y in zip(primes,row)}
            ids=[i for i,t in enumerate(tr) if all(rat[p]==b for p,b in t.items())]
            if not ids:continue
            u+=z
            pair+=z*len(ids)*(len(ids)-1)//2
            for i in ids:marg[i]+=z
            if any(gcd(prod(R[i]),prod(R[j]))>1 for i,j in combinations(ids,2)):shared+=1
        for i,r in enumerate(R):
            assert F(marg[i],denom)==F(prod(p-1 for p in r),prod(r)**2)
        assert u>=sum(marg)-pair
        mu=F(u,denom)
        overlaps+=F(pair,denom)
        mu_sum+=mu
        charge+=P1*mu*alpha**2
        # Remove q//100 slopes at the first guard vector for each R.
        # Assign witnesses on these cylinders to the first matching R.
        deleted=F(sum(high[t] for t in range(1,q//100+1)),q*q)
        damage+=P1/A0*mu*alpha*deleted
    mS=len(Q)*S
    assert shared and overlaps<mS/10 and mu_sum>=F(8,10)*mS
    assert charge>=mS/(2*B)>F(1,25)
    assert damage<=mS/(100*B)<=charge/50
    print("guard P1, vectors, R, q, patterns, shared",P1,A0,len(R),len(Q),patterns,shared)
    print("mS, overlap, union",mS,overlaps,mu_sum)
    print("squared charge times 10^12 down, damage times 10^12 up",
          int(charge*10**12),-(-damage*10**12//1))
    ncheck=worst=0
    for u,v in product(range(-30,31),repeat=2):
        if gcd(u,v)!=1:continue
        ncheck+=1
        table=Counter(prod(p for p,t0 in t.items() if (u+v*t0)%p) for t in slopes)
        for d,n in table.items():
            assert n<=B*B*d
            worst=max(worst,F(n,d))
    print("directions, worst Z/d",ncheck,worst)
    print("all checks PASS")

if __name__=='__main__':
    constants()
    relations()
    toy()
