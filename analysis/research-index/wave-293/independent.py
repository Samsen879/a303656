"""Independent exact coordinate, matrix, origin and finite support audit."""
from fractions import Fraction as Fq
from functools import reduce
from itertools import combinations
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import re

root = Path(__file__).resolve().parent
E,S = map(int,re.findall(r'"([0-9]+)"',(root/"sources/2400/frozen.inc").read_text()))
g=gcd(E,S)
B,e=S//g,E//g
assert g==600836544 and gcd(e,B)==1 and B%125==100
gamma=(39480499,2496966)
origin=E+8*(S//41)
assert gcd(origin,S)==g and (origin-E)//g==8*(B//41)
C=pow(e,-1,B)

def mul(x,y,A,B,m=None):
    u,v=x
    w,z=y
    ans=(u*w+B*v*z,u*z+v*w+A*v*z)
    return ans if m is None else tuple(a % m for a in ans)

def pairpow(x,n,A,B,md):
    a=(1,0)
    while n:
        if n&1:
            a=mul(a,x,A,B,md)
        x=mul(x,x,A,B,md)
        n//=2
    return a

def pell(n,m):
    return pairpow(gamma,n,0,250,m)

def W(z):
    return 100*z**4+36*z*z+5

def trace(n,m):
    return 2*pell(2*n,m)[0]%m

def F(t):
    return t*t+356*t+49284

def rs(x,y,m=None):
    ans=tuple(a-b for a,b in zip(x,y))
    return ans if m is None else tuple(v%m for v in ans)

def rm(x,y,m=None):
    return mul(x,y,-356,-49284,m)

def rr(x,m):
    return x if m is None else tuple(v%m for v in x)

def D(n,t,m=None):
    if not n:
        return (2,0),t
    a,b=D(n//2,t,m)
    a2=rs(rm(a,a,m),(2,0),m)
    b2=rs(rm(b,b,m),(2,0),m)
    mid=rs(rm(a,b,m),t,m)
    return (mid,b2) if n%2 else (a2,mid)

def Codd(n,t,m=None):
    half=(n-1)//2
    assert n%2==1
    def rec(k):
        if k==0:
            return (0,0),(1,0)
        a,b=rec(k//2)
        d=rm(a,rs(rr(tuple(2*v for v in b),m),rm(t,a,m),m),m)
        a2,b2=rm(a,a,m),rm(b,b,m)
        c=rs(b2,a2,m)
        return (c,rs(rm(t,c,m),d,m)) if k%2 else (d,c)
    a,b=rec(half)
    return rr(tuple(x+y for x,y in zip(a,b)),m)

def norm(r):
    u,v=r
    return u*u-356*u*v+49284*v*v

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def index(rows):
    return reduce(gcd,(det(a,b) for a,b in combinations(rows,2)),0)

def prime_factors(n):
    return [p for p in range(2,n+1) if n%p==0 and
            all(p%i for i in range(2,isqrt(p)+1))]

def divisors(n):
    small={k for k in range(1,isqrt(n)+1) if n%k==0}
    return small|{n//k for k in small}

def sat(a,x):
    cur=gcd(a,x)
    unaccounted=a
    while cur>1:
        unaccounted//=cur
        cur=gcd(unaccounted,cur)
    return a//unaccounted

def normalization():
    T=(0,1)
    gt=trace(g,125*2)
    assert Codd(B,(gt,0),2)==(1,0)
    v=Codd(B,(gt,0),125)
    assert v[0]%25==0 and v[0]%125
    w=W(pell(E,S)[1])
    assert gcd(w,S)==1 and gcd(w,10)==1
    assert F(trace(E,10001))%10001==10000*W(pell(E,10001)[1])%10001
    P=Codd(5,T)
    K=Codd(5,D(5,T)[0])
    assert all(x%5==0 for x in (*P,*K))
    P,K=[tuple(v//5 for v in X) for X in (P,K)]
    assert P==(-9857,-71) and K==(48227026473197672203951,-53310335939025476975)
    assert Codd(25,T)==tuple(25*v for v in rm(P,K))
    for q,wit in [(P,(91652624,83270570)),
                  (K,(2050012024384711874675024642278696923921250376,
                      2997990258864936640632289411106574313966910860))]:
        md=norm(q)
        f=rs(D(C,T,md)[0],(trace(g,md),0),md)
        assert rm(f,wit,md)==(1,0)
    qr=rm(rm(P,K,5),Codd(B//25,D(25,T,5)[0],5),5)
    assert qr==(2,1) and (qr[0]+2*qr[1])%5==4
    print("literal conductor quotient",v,"P and K proper-factor unit residues verified")

def fixed_ideals():
    T=(0,1)
    for m in (13,41):
        f=rs(D(m,T)[0],(2,0))
        for en in (E,origin):
            c=pow(en//g,-1,m)
            # Reduction of h modulo N(f) adds an element of (f), since
            # f*conjugate(f)=N(f). All four columns retain the actual ideal.
            N=norm(f)
            h=rs(D(c,T,N)[0],(trace(g,N),0),N)
            cols=[f,rm(f,T),h,rm(h,T)]
            assert index(cols)==index(cols+[(2000,0)])==2000
            print("fixed ideal",m,"native" if en==E else "comparison","inverse",c,"index",2000)
    p,Tp,d=44773,25147,533
    assert all(p%k for k in range(2,isqrt(p)+1))
    assert F(Tp)%p==0
    assert D(d,(Tp,0),p)[0]==(2,0)
    assert all(D(d//q,(Tp,0),p)[0]!=(2,0) for q in (13,41))
    for m in (d,B):
        c=pow(origin//g,-1,m)
        assert D(m,(Tp,0),p)[0]==(2,0)
        assert D(c,(Tp,0),p)[0]==(trace(g,p),0)
    assert F(trace(E,p))%p==3688
    assert W(pell(origin,p*p)[1])%(p*p)==23391*p
    print("actual comparison ideal fails at",p,"order",d,"valuation",1)

def groups():
    T=(0,1)
    panels=[]
    primes=set()
    for group,file in [(15862275,"m1.txt"),(16269825,"m2.txt")]:
        buckets=[]
        for line in (root/"sources/2400"/file).read_text().splitlines():
            if " -> " in line:
                d,a,w=map(int,line.replace(" -> "," ").split())
                buckets.append((d,a,w))
        assert gcd(prod(a for _,a,_ in buckets),11)==1
        assert all(gcd(a,b)==1 for (_,a,_),(_,b,_) in combinations(buckets,2))
        present=[]
        gp=prime_factors(group)
        for d,a,w in buckets:
            assert group%d==0
            assert sat(a,trace(g*d,a)-2)==a
            qs=[q for q in gp if d%q==0]
            assert all(gcd(trace(g*(d//q),a)-2,a)==1 for q in qs)
            f=rs(D(d,T,a)[0],(2,0),a)
            # The frozen rank test uses the true inverse-address generator.
            c=pow(e,-1,d)
            h=rs(D(c,T,a)[0],(trace(g,a),0),a)
            U=[f,rm(T,f,a)]
            if d==96135:
                assert a==17304299 and gcd(index(U),a)==1
            H=[h,rm(T,h,a)]
            assert gcd(index(U+H),a)==1
            low=reduce(lambda v,q:rm(v,rs(D(d//q,T,a)[0],(2,0),a),a),qs,(1,0))
            V=U+[low,rm(T,low,a)]
            # Level supports detected from all minors and coordinates.
            rank_low=lambda X, k:sat(a,index(X) if k==2 else gcd(*(x for r in X for x in r)))
            zero,one=rank_low(U,1),rank_low(U,2)
            wanted=(zero//rank_low(V,1))*(one//zero)//gcd(one//zero,rank_low(V,2))
            assert w==wanted
            if w>1:
                assert all(w%i for i in range(2,isqrt(w)+1))
                present.append((d,w))
                primes.add((d,w))
        panels.append(present)
        print("all frozen ideal ranks two",group,len(buckets),"comparison pairs",present)

    by=[k for k in range(1,10001) if B%k==0]
    original=set(by)|set(prime_factors_from_B())
    original|=divisors(44359425)|divisors(5824975)
    a=original|divisors(15862275)
    b=a|divisors(16269825)
    assert len(original)==1343 and len(a)==1399 and len(b)==1438
    assert 5423 in original and 533 in original and 216931 in b-a
    assert {d for d,p in primes if d in b-a}=={216931}
    period_counts=tuple(sum(all(v%d for d,_ in panel) for v in new)
                        for panel,new in zip(panels,(a-original,b-a)))
    assert period_counts==(9,13)
    assert 15862275%5423==0
    print("uniform full-period gcd among new labels",period_counts)
    allowed={}
    for d,p in sorted(primes):
        x,y=2,trace(g,p)
        all_hits=[]
        for j in range(d):
            if F(x)%p==0 and gcd(j,d)==1:
                all_hits.append(j)
            x,y=y,(y*trace_cached(d,p)-x)%p
        assert x==2 and y==trace_cached(d,p) and e%d not in all_hits
        assert all_hits
        allowed[d,p]=all_hits
        print("comparison unit addresses",d,p,e%d,all_hits)
    primeset=lcm(*(d for d,_ in allowed))
    clear=[d for d in sorted(divisors(primeset)) if all(
        all((j-e)%gcd(d,n) for j in hits) for (n,_),hits in allowed.items())]
    minimal=[d for d in clear if not any(d%k==0 for k in clear if k<d)]
    assert minimal==[5863,15457],minimal
    p=37581391
    ep=E+2415*(S//5423)
    assert gcd(ep,S)==g and (ep-E)%S
    assert W(pell(ep,p*p)[1])%(p*p)==10090429*p
    q=4772483
    ep=E+108277*(S//216931)
    assert gcd(ep,S)==g and (ep-E)%S and (e%216931,ep//g%216931)==(198080,31732)
    assert F(trace(E,q))%q==3460837 and W(pell(ep,q*q)[1])%(q*q)==700133*q
    print("union",len(original),len(a),len(b),"minimal joint phase locks",minimal)

def trace_cached(d,p):
    return clocks.setdefault(p,trace(g,p)) if p not in clocks else clocks[p]

clocks={}

def prime_factors_from_B():
    ps=[]
    n=B
    for p in range(2,17924):
        if n%p==0:
            assert all(p%i for i in range(2,isqrt(p)+1))
            f=1
            while n%p==0:
                f*=p
                n//=p
                ps.append(f)
    assert n==1 and len(ps)==95
    return ps

def lattice_scalar():
    u,v=(8,54*(E%S)),(0,54*S)
    sq=lambda p:sum(x*x for x in p)
    while True:
        if sq(v)<sq(u):
            u,v=v,u
        q=(2*sum(a*b for a,b in zip(u,v))+sq(u))//(2*sq(u))
        if not q:
            break
        v=tuple(b-q*a for a,b in zip(u,v))
    x,y=u
    a,b=x//8,y//54
    assert a and x==8*a and y==54*b and (a*E-b)%S==0 and b%g==0
    assert (abs(a).bit_length(),abs(b).bit_length())==(402,396)
    assert 4*max(abs(x),abs(y))+24<2**407
    assert D(abs(a),(0,1),101)[0]!=(trace(abs(b),101),0)
    print("full-B symbolic nonzero seed, no large integer expanded; endpoints bits",402,396)

def chart():
    assert E%20==12 and S%20==0
    for p,y,t,wanted in [(5,1,4,2),(307,193,304,296)]:
        assert pell(E//2,p)==(y,t) and pell(S//2,p)==(1,0)
        z=2*y*t
        u=12*(2*(y+10*t)**2-1)
        assert (1+8*u+11*u*u+(4+20*u)*z*z)%p==wanted
        assert wanted not in {a*a%p for a in range(p)}
    assert pell(E//2,1331)==(1,121) and pell(S//2,1331)==(1,0)
    for Z in (0,11,22,121):
        for u in range(-7,9):
            Rp=2+10*u
            Rm=8+Fq(200,11)*Z*Z+10*u
            assert Fq(11*Rp*Rp+(200*Z*Z+36)*Rp-16,100)==1+8*u+11*u*u+(4+20*u)*Z*Z
            assert (11*Rm*Rm-(200*Z*Z+36)*Rm-16)/100==4+14*u+11*u*u+(Fq(104,11)+20*u)*Z*Z
    assert [((u+1)*(u+2)%5,u*(u-1)%5) for u in range(5)]==[(2,0),(1,0),(2,2),(0,1),(0,2)]
    print("native d=12 and reflected chart require nonsquare 2; independent plus 307 control")

if __name__=="__main__":
    normalization()
    fixed_ideals()
    groups()
    lattice_scalar()
    chart()
