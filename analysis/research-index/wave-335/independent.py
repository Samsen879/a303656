"""Independent rational guards, support sieve, Gauss and physical window controls."""
from collections import Counter
from fractions import Fraction as F
from math import ceil,factorial,gcd,isqrt
from itertools import product

H,T,Z=24400,2**29,2**26
LO,HI,EPS=F(693147,10**6),F(693148,10**6),F(27,10000)


def pow3_upper(x):
    grid=2**40
    left,right=0,grid
    while left+1<right:
        m=(left+right)//2
        if m*m*grid+x*m**3>=grid**3:
            right=m
        else:
            left=m
    return F(right,grid)


def order(base,p):
    assert p>2 and all(p%d for d in range(2,isqrt(p)+1))
    n=p-1
    k=n
    for d in range(2,isqrt(n)+1):
        if n%d!=0:
            continue
        while n%d==0:
            n//=d
        while k%d==0 and pow(base,k//d,p)==1:
            k//=d
    if n>1:
        while k%n==0 and pow(base,k//n,p)==1:
            k//=n
    return k


def band():
    c,lam=F(493,200),F(200,191)
    V=48*H
    a,m=F(159,200),F(319,200)
    assert c*H>200**2 and V<1100**2 and c**3<16
    assert 1/(a*m)+F(8,5)*lam<c
    assert F(4,5*29)+F(V,T)<F(9,200)
    assert F(43,2)**3<10001 and F(259,50)/F(43,2)<F(241,1000)
    assert F(102,10)**6<V
    assert F(995,1000)**2+lam*F(10001*1100,4*T)*F(995,1000)**3<1
    assert F(241,2435)*F(102,10)*F(995,1000)>1
    p1,p2=540092867,81944351
    assert T<p1 and Z<p2<T and p1%4==p2%4==3
    assert (order(3,p1),order(5,p1),order(3,p2))==(25643,540092866,24461)
    assert 841**3<H**2 and 156**2<H
    assert F(1099,1000)+F(21056,H)<2
    assert sum(F(51,5)**j/factorial(j) for j in range(41))>H
    top=33859934
    actual=33838634
    d=F(top,512)
    def row(p):
        z=pow3_upper(lam*F(10001*156,4*p))
        unit=F(66,5*29)*(F(1,10001*H)+F(241,1000*841*156)*z)
        return F(891,3700)*(unit+2*lam*(HI+F(3,29))/p)/(p-1)
    charge=ceil(d*10**24*sum(row(T+max(0,(d*i*LO-2*EPS*T)/(1+EPS))) for i in range(512)))
    assert charge==12560791574484172
    assert 363352844221111871+charge==375913635795596043
    b=418766661-actual+1
    ell=2*(b+231)
    assert b==384928028 and ell==769856518
    assert F(ell,1600)-3*25820-400==F(322640259,800)
    c0=F(99,100)*LO*ell
    assert 2**28<c0 and F(99,100)*HI*ell<2**29
    assert F(621,1000)*c0>2**28
    print("protected band guards",p1,p2,b,ell,charge)


def segmented_inert_count(top):
    # Independent segmented progression over p == 3 modulo 4.
    base=[p for p in range(3,isqrt(top)+1,2)
          if all(p%d for d in range(3,isqrt(p)+1,2))]
    n=(top-3)//4+1
    stride=1<<18
    total=0
    for start in range(1,n,stride):
        length=min(stride,n-start)
        mark=bytearray(length)
        low=4*start+3
        high=low+4*(length-1)
        for p in base:
            if p*p>high:
                break
            u=max(start,p*p//4)
            k=u+(-3*pow(4,-1,p)-u)%p
            if k<start+length:
                mark[k-start::p]=b"\1"*((length-1-(k-start))//p+1)
        total+=mark.count(0)
    return total


def totient_surviving(top):
    ans=list(range(top+1))
    for p in range(2,top+1):
        if ans[p]==p:
            for k in range(p,top+1,p):
                ans[k]-=ans[k]//p
    return sum(ans[n] for n in range(1,top+1) if n%4)


def lattice():
    count=segmented_inert_count(Z)
    assert count==1979314
    s3,s5=totient_surviving(24400),totient_surviving(1500)
    assert (s3,s5)==(150805152,570032)
    l3=ceil((F(1099,1000)*s3+24400)/LO)
    l5=ceil((F(161,100)*s5+1500)/LO)
    b=26*count+l3+l5+169818+21301+8+10
    assert b==292119629
    ell=640000000
    assert F(384928028,8)+256*29<50000000
    assert b-ell//2==-27880371
    assert F(ell,1600)-3*25820-400==322140
    assert int(2**28/(F(621,1000)*F(99,100)*LO))+1==629923392
    errors=(4+22+25820+60000000+50000000-ell//2,
            73+(50000000-60000000)//2,
            22+32+384928028-ell,
            3+22+b-ell//2)
    assert errors==(-209974154,-4999927,-255071918,-27880346)
    assert max(errors)<-300
    for d in range(2,41):
        for a in range(1,d):
            if gcd(a,d)==1:
                assert sum(2*a*t%d==0 for t in range(d))==gcd(d,2)
    # Literal shaped-lattice main distributions, normalized exactly, and
    # per-class counts in a noninteger real window with repeated labels.
    labels=[3**u+5**v for u in range(4) for v in range(3)]
    assert labels.count(28)==2
    X=F(1201,4)
    L,U=X//1,(2*X)//1
    N=U-L
    assert N==300 and X/N==F(1201,1200)
    def profile(q):
        square=Counter(a*a%q for a in range(q))
        counts=Counter()
        for a,b in product(range(q),repeat=2):
            for tag in labels:
                counts[(a+b+tag)%q]+=square[a]*square[b]
        return [F(counts[i],q*q*len(labels)) for i in range(q)]
    high=profile(120)
    for q in (1,8,15,24,60):
        assert [sum(high[i::q]) for i in range(q)]==profile(q)
        assert all(abs(F((U-r)//q-(L-r)//q)-X/q)<1 for r in range(q))
    assert all((2*X-s)//1-(X-s)//1==N for s in labels)
    print("exact signed support and norm budgets",count,s3,s5,b,errors)
    print("noninteger weighted-window denominator",X,N,X/N,labels.count(28))


def pair_mul(a,b,m):
    return ((a[0]*b[0]+10*a[1]*b[1])%m,(a[0]*b[1]+a[1]*b[0])%m)


def pair_power(base,exponent,m):
    out=(1,0)
    while exponent:
        if exponent&1:
            out=pair_mul(out,base,m)
        base=pair_mul(base,base,m)
        exponent//=2
    return out


def clock():
    p=199
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert pow(11,(p-1)//2,p)==p-1
    j,n,S=99,35101060,157081129293072600000
    gamma,beta=(7969,2520),(39480499,12484830)
    assert gamma[0]**2-10*gamma[1]**2==31**2
    assert beta[0]**2-10*beta[1]**2==1
    def scaled(t,mod):
        x,y=pair_mul(pair_power(gamma,j,mod),pair_power(beta,n+S*t,mod),mod)
        d=pow(31,2*j,mod)
        assert (x*x-10*y*y)%mod==d
        return (100*y**4+900*d*y*y+3125*d*d)%mod
    for t in range(p):
        assert scaled(t,p*p)==p*(82+178*t)%p**2
    assert -82*pow(178,-1,p)%p==165
    assert scaled(165,p**3)==625*45*p**2%p**3
    print("kernel clock separate modular control",p,625,82,178,165,45)


if __name__=="__main__":
    band()
    lattice()
    clock()
