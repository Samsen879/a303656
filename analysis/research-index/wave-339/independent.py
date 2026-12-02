"""Independent finite arithmetic controls for the Wave 339 audit."""
from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import floor, gcd, isqrt, prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent


def mod8_control():
    d=840
    def phase_laws(base,L,e):
        seen=[]
        x=pow(base,e,d)
        while x not in seen:
            seen.append(x)
            x=x*base%d
        assert x==seen[0]
        full=Counter(seen)
        truncated=Counter(seen[i%len(seen)] for i in range(L-e))
        padded={x:F(truncated[x],L)+F(e*full[x],L*len(seen)) for x in seen}
        phase=sorted({x%8 for x in seen})
        mass=[sum(padded[x] for x in seen if x%8==i) for i in phase]
        measures=[{x:padded[x]/m for x in seen if x%8==i} for i,m in zip(phase,mass)]
        orbits=[{x:F(2,len(seen)) for x in seen if x%8==i} for i in phase]
        return phase,mass,measures,orbits
    def convolution(v,w):
        out=defaultdict(F)
        for x,y in product(v,w):
            out[(x+y)%d]+=v[x]*w[y]
        return out
    s,p,mu,P=phase_laws(3,8,1)
    t,q,nu,Q=phase_laws(5,10,1)
    assert p==[F(7,16),F(9,16)] and q==[F(9,20),F(11,20)]
    assert len({(a+b)%8 for a,b in product(s,t)})==4
    B,R=defaultdict(F),defaultdict(F)
    for i,j in product(range(2),repeat=2):
        u,v=convolution(mu[i],nu[j]),convolution(P[i],Q[j])
        for z in u.keys()|v.keys():
            assert z%8==(s[i]+t[j])%8
            B[z]+=p[i]*q[j]*(u[z]-v[z])
            R[z]+=(p[i]*q[j]-F(1,4))*v[z]
    mass=sum(a*a for a in p)*sum(a*a for a in q)
    overlap=sum(B[x]*R[x] for x in B)
    assert (mass,overlap)==(F(1313,5120),F(7,230400))
    for a,b,D in product(range(12),repeat=3):
        pos=lambda x:max(0,x)
        extra=pos(a+b-D)-pos(a-D)-pos(b-D)
        assert extra==pos(min(a,D)+min(b,D)-D)
        assert 0<=extra<=D
    c=F(99,100)*F(693147,10**6)*79000000
    a,b=c*F(91,100),c*F(621,1000)
    h,k=(a-17)/2,(b-12)/2
    beta=F(1,2)+F(1,2**50)
    cell=1/k+F(7,40)/h
    assert cell>=max(1/h+F(1,8)/k,1/h+F(7,40)/k)
    def log_upper(x):
        y=F(x-1,x+1)
        return 2*(sum(y**(2*j+1)/(2*j+1) for j in range(90))+y**181/(181*(1-y*y)))
    harm=sum(F(1,m) for m in range(1,1025))+13*log_upper(2)
    Z=2**26
    assert Z//8//1024==2**13
    high=(1-F(1,2**24))*F(160489855171518890,10**16)-harm/2
    assert floor(10**9*high)==7788940050
    cap=(F(1,2)+1/(2*a*a))*(F(1,2)+1/(2*b*b))*cell
    delta=1/a+1/b-cap/beta
    assert delta>0 and floor(2*10**18*beta*delta*high)==130257571477
    assert isqrt(16*529899406155749981*10**18//783**2)+2==3718732554348068
    for numerator in range(129,174):
        X=F(numerator,8)
        for shift in (1,2,28,28,81):
            assert floor(2*X-shift)-floor(X-shift)==floor(2*X)-floor(X)
    print("literal mod-8 padded masses and rounding cross-term",p,q,mass,overlap)


def witness_control():
    selected={(3,0),(1,2)}
    assert {3**c+5**d for c,d in selected}=={28}
    counts=Counter()
    for a in range(180):
        for b in range(a,180):
            counts[a*a+b*b]+=1
    for N,C in ((33,6),(93,9),(1133,22),(32073,59)):
        labels=[(c,d) for c,d in product(range(10),range(8)) if 3**c+5**d<=N]
        assert sum(counts[N-3**c-5**d] for c,d in labels)==C
        assert 3**10>N and 5**8>N
    primes=[p for p in range(5,120,4) if all(p%q for q in range(2,isqrt(p)+1))][:12]
    assert len(primes)==12
    # Include both orientations at every prime. Canonicalize only at the end.
    all_coords={(1,0)}
    for prime in primes:
        a,b=next((a,isqrt(prime-a*a)) for a in range(isqrt(prime//2)+1)
                 if isqrt(prime-a*a)**2==prime-a*a)
        all_coords={(x*a-y*s*b,x*s*b+y*a) for (x,y),s in product(all_coords,(-1,1))}
    assert len(all_coords)==2**12
    canon={tuple(sorted((abs(x),abs(y)))) for x,y in all_coords}
    N=28+prod(primes)
    assert N==10003628061488344233 and N%4==1 and len(canon)==2**11
    witnesses={(x,y,c,d) for (x,y),(c,d) in product(canon,selected)}
    assert len(witnesses)==4096 and all(x*x+y*y+3**c+5**d==N for x,y,c,d in witnesses)
    # The finite prime-power estimate uses the expansion of a rational binomial valuation.
    for n in (2,3,8,21,67,105):
        for p in range(2,2*n+1):
            if any(p%d==0 for d in range(2,isqrt(p)+1)):
                continue
            powers=[]
            m=p
            while m<=2*n:
                powers.append(m)
                m*=p
            floors=[2*n//m-2*(n//m) for m in powers]
            assert all(f in (0,1) for f in floors)
            assert sum(floors)>=sum(m>n for m in powers)
    print("literal maximal-order family controls",N,len(witnesses),[(33,6),(93,9),(1133,22),(32073,59)])


def d13_control():
    f=json.loads((ROOT/"fixtures-qp3.json").read_text())
    N,R1,g,H,A,sigma,EL,EU,lo,hi,q,F0,B=(int(f[k],16) for k in
        ("N","R1","g","H","A","sigma","EL","EU","lo","hi","q","F","B"))
    M={int(i):v for i,v in f["orders"].items()}
    P=17*19
    assert sorted(M.values())==[2448,2736,5168,7344,8208,46512]
    assert all(32*3**3*P%m==0 for m in M.values())
    assert F0*B**3>EU and F0*1588372<EL
    L={i:1+m*((B-1+m-1)//m) for i,m in M.items()}
    @lru_cache(None)
    def constants(h,mod):
        return (g%mod)*(N//h%mod)%mod, 13*(H%mod)*h%mod, sigma%mod, (sigma+52*A)%mod
    def square(e,p,mod):
        h=1
        while e%p==0:
            h*=p
            e//=p
        assert N%h==0 and gcd(e,mod)==1
        r,s,c,d=constants(h,mod)
        T=(r*pow(e,-1,mod)-s*(e%mod))%mod
        return (c-T*T)%mod,(d-T*T)%mod
    def gate(e,p):
        if p==17 and e%17==0 and e%289!=0:
            a,b=square(e,p,17**3)
            assert b%289==0
            vals=a%17,b//289
        elif p==41:
            vals=square(e,p,41**2)
            return all(v%41 and v in sq41 for v in vals)
        else:
            vals=square(e,p,p)
        return all(v in sq[p] for v in vals)
    primes=(7,11,13,17,19,23,31,37,41,47,61,79,89)
    sq={p:{u*u%p for u in range(p)} for p in primes}
    sq41={u*u%(41**2) for u in range(41**2)}
    totals=[]
    for j,expected in ((16,(2125287687,1032634136,297101526,13122)),
                       (17,(236143076,114737129,33011306,1503))):
        d=json.loads((ROOT/f"receipts/qp3_j{j}_receipt.json").read_text())
        assert len(d["rows"])==69 and len(d["old_closed"])==99
        assert sum(k[1]==j for k in d["old_closed"])==5
        totals_j=[0]*4
        for row in d["rows"]:
            s,j0,ph=row["key"]
            assert j0==j and ph in (1,17)
            E=F0*s
            a,b,n=row["native"]
            assert b==32*3**(2*j+1)
            assert E*(a-b)<EL<=E*a<=E*(a+b*(n-1))<=EU<E*(a+b*n)
            active={}
            for labels,u,v,c,_ in row["orders"]:
                d0=M[labels[0]] if len(labels)==1 else gcd(*(M[i] for i in labels))
                floor0=prod(L[i] for i in labels)
                assert u%d0==1 and u>=floor0 and (u-a)%b==0
                assert v==b*d0//gcd(b,d0) and P%(v//b)==0
                assert a<=u<=u+v*(c-1)<=a+b*(n-1)<u+v*c
                assert u-v<max(a,floor0)
                for r in range((u-a)//b%(v//b),P,v//b):
                    x=r+P*max(0,((u-a)//b-r+P-1)//P)
                    if x<n:
                        active[r]=min(active.get(r,n),x)
            mask=[r for r in range(1001) if all(gate(E*(a+b*r),p) for p in (7,11,13)
                    if gcd(E*(a+b*r),p)==1)]
            # Zero residues are excluded by the literal terminal screen.
            mask=[x for x in mask if gcd(a+b*x,1001)==1]
            inv=pow(P,-1,1001)
            m2=sorted(inv*r%1001 for r in mask)
            m2=m2+[z+1001 for z in m2]
            values=[0,0,0,row["unique"]]
            for r,x in active.items():
                size=1+(n-1-x)//P
                values[0]+=size
                if gcd(a+b*x,323)!=1 or not all(gate(E*(a+b*x),p) for p in (17,19)):
                    continue
                values[1]+=size
                cycles,tail=divmod(size,1001)
                start=inv*x%1001
                values[2]+=cycles*len(mask)+bisect_left(m2,start+tail)-bisect_left(m2,start)
            assert [row["unions"][k] for k in ("raw","after_17_19","after_early_panel")]==values[:3]
            terminals=[u for u,_ in row["selected"]]
            assert len(terminals)==len(set(terminals))==row["unique"]
            for u,allocations in row["selected"]:
                x,rem=divmod(u-a,b)
                assert not rem and 0<=x<n and active[x%P]<=x
                assert all(u%p and gate(E*u,p) for p in primes)
                assert sorted(allocations)==sorted(key for key,w,v,c,_ in row["orders"]
                    if w<=u<=w+v*(c-1) and (u-w)%v==0)
                assert gcd(u,R1)==1
            for off,(num,digest,unit) in zip(range(0,len(terminals),256),row["gcd_windows"]):
                block=terminals[off:off+256]
                value=prod(block)%R1
                assert (len(block),sha256(format(value,"x").encode()).hexdigest(),gcd(value,R1))==(num,digest,int(unit,16))
            totals_j=[x+y for x,y in zip(totals_j,values)]
        assert tuple(totals_j)==expected
        control,u,b=d["true_control"]
        assert control==q*u and N%control==0 and all(N%(q*(u+v*b)) for v in (-1,1))
        k=N//control
        assert EL<=control<=EU and lo<=k<=hi
        T=g*k-13*H*control
        a=sigma-T*T
        assert T>0 and 0<a<a+52*A and all(isqrt(x)**2!=x for x in (a,a+52*A))
        totals.append(totals_j)
    assert 1307-65-69-2*69==1035
    print("independent qp3 union, two screens, terminal direct gcd and ledger",totals,1035)


if __name__=="__main__":
    mod8_control()
    witness_control()
    d13_control()
