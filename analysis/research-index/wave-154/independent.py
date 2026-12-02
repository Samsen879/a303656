from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent


def subgroup():
    budget=F(8885,9016)+F(65,4802)+F(273,8*7**7)+F(1,6*7**18)+F(1,6*7**57)
    assert budget<F(9991,10000)
    for t in range(2,1000):
        D=t*t//2
        assert D*t*t+D*(D-1)//2<t**4
    p=14407
    assert all(p%d for d in range(2,isqrt(p)+1))
    for a in (9,25):
        assert pow(a,7**4,p)==1 and pow(a,7**3,p)!=1
    X={pow(9,147*u,p) for u in range(49)}
    Y={pow(25,147*u,p) for u in range(49)}
    n=292753295
    assert (n%216,n%343,n%p)==(71,51,3055)
    assert X==Y and len(X)==49 and p**3>27*49**4
    counts=Counter((a+b)%p for a,b in product(X,Y))
    assert max(counts.values())==counts[3055]==2 and sum(counts.values())==2401
    assert all((n-pow(9,147*u,343)-pow(25,147*v,343))%343==49 for u,v in product(range(49),repeat=2))
    powers=[pow(a,p-1,p*p) for a in (3,5)]
    assert any(x!=1 for x in powers)
    print("1729: budget floor at 10^6",int(budget*10**6),"balanced hit max",max(counts.values()),"Wieferich powers",powers)


def center():
    p=2017
    with redirect_stdout(StringIO()):
        src=run_path(str(ROOT/"sources/1730/verify_frozen.py"))
    E0=2*(src["R"]+src["M"]*src["K"])
    step=2*src["M"]*src["T"]
    S=1009*prod(q**20*(q*q-1) for q in (2,5,7,29,31))
    E=E0+step*(346+1760575151*S)

    def pell(e,m):
        def mul(a,b):
            x,y=a
            z,w=b
            return (x*z+250*y*w)%m,(x*w+y*z)%m
        a=(1,0)
        for bit in bin(e)[2:]:
            a=mul(a,a)
            if bit=="1":
                a=mul(a,(39480499,2496966))
        return a

    def polynomial(Z,x,w,A,C):
        n=[x*x+w*w,2*(A*x+C*w),A*A+C*C]
        f=[100*Z*Z+18+11*n[0],200*p*Z+11*n[1],100*p*p+11*n[2]]
        f=[sum(n[i]*f[j-i] for i in range(3) if 0<=j-i<3) for j in range(5)]
        f[0]-=4
        L=isqrt(f[4])
        assert L*L==f[4]
        g1=F(f[3],2*L)
        G=(f[2]-g1*g1)/(2*L)
        return f[0],G,f[1]-2*g1*G

    def mod(x,m):
        x=F(x)
        return x.numerator*pow(x.denominator,-1,m)%m

    z29=pell(E,29**6)[1]
    for A,C in ((10228,5576),(11528,1676),(11596,1112)):
        valuations=[]
        for u in (1,29,0):
            x=10*((u-C)*pow(10*A,-1,29**2)%29**2)
            f,G,_=polynomial(z29,x,1,A,C)
            num,den=G.numerator,G.denominator
            val=0
            while num%29==0:
                num//=29
                val+=1
            while den%29==0:
                den//=29
                val-=1
            valuations.append(val)
        assert valuations==[-3,-1,1]
    phases=[(t,pell(E0+t*step,p)[1]) for t in range(1009)]
    assert pell(1009*step,p)==(1,0)
    assert [(t,z) for t,z in phases if ((9+50*z*z)**2+44)%p==0]==[(346,1057),(663,960)]

    A,C=11252,3016
    x,w=3958373336118539342081564437505,3911112059225496106263359515654
    det=abs(A*w-C*x)
    protect=2**8*5**6*7**4*29**4*31**4*p**4
    den=116*217**3
    z0=pell(E,p*lcm(den*protect,det))[1]
    f,G,R1=polynomial(z0,x,w,A,C)
    assert G.denominator==1 and (mod(f,p**4),mod(G,p**4))==(6090419271101,15795386430402)
    def residual(z):
        shift,rem=divmod(z-z0,p)
        assert not rem
        F0,G0,_=polynomial(z,x+A*shift,w+C*shift,A,C)
        r=F0-G0*G0
        assert r==f-G*G+R1*shift
        return r
    z6=pell(E,p**6)[1]
    assert mod(residual(z6),p**5)==342*p**4
    f5,G5,_=polynomial(z6,x,w,A,C)
    assert mod(f5-G5*G5,p**5)==342*p**4
    assert pell(S*step,p*p)==(1,1020602)
    for depth in range(5):
        m=p**(depth+3)
        z,z1=[pell(e,m)[1] for e in (E,E+step*S*p**depth)]
        assert (z1-z)%p**(depth+2)==1325*p**(depth+1)
        assert mod(residual(z1)-residual(z),m//p)==31*p**(depth+1)
        ff,gg,_=polynomial(z,x,w,A,C)
        ff1,gg1,_=polynomial(z1,x,w,A,C)
        assert mod(ff1-gg1*gg1-ff+gg*gg,m//p)==1934*p**(depth+1)
    assert mod(R1/p,p)*1325%p==31
    b=(-342*pow(31,-1,p))%p
    assert b==1030 and mod(residual(pell(E+step*S*p**3*b,p**6)[1]),p**5)==0

    # Additional phase period locks the determinant's support for primitivity.
    factorization={2:4,3:3,29:6,13907:1,836377:1,10729593748591:1}
    assert prod(q**v for q,v in factorization.items())==det
    extra=prod(q**v*(q*q-1) for q,v in factorization.items() if q not in (2,29))
    assert gcd(extra,p)==1 and pell(step*S*extra,p*det)==(1,0)
    digit=(-342*pow(31*extra,-1,p))%p
    assert mod(residual(pell(E+step*S*extra*p**3*digit,p**6)[1]),p**5)==0
    assert digit==1730
    E5=E+step*S*extra*p**3*digit
    m=p*lcm(den*protect*p,det)
    Z=pell(E5,m)[1]
    shift,rem=divmod(Z-z0,p)
    assert not rem
    X,W=x+A*shift,w+C*shift
    F5,G5,_=polynomial(Z,X,W,A,C)
    assert gcd(X,W)==1 and X%5==0 and (X*X+W*W)%20==1
    assert G5.denominator==1 and G5%5==0 and (F5-G5*G5)%(protect*p)==0
    for i,q,c in src["rows"]:
        z=pell(E5,q*q)[1]
        assert ((10*i-4)*z*z+i*i+i-1)%(q*q)==q*c
    z=pell(E5,4259**2)[1]
    assert (2*(500*z**4+180*z*z)+73)%4259**2==4259*4017
    print("1730: affine 2017^5 next digit",342,"affine/offset derivative",31,1934,"first affine correction",b,"locked correction",digit)


def divisibility():
    ds=[d for d in range(1,8722) if 8721%d==0]
    T=3**8
    W={}
    K={}
    for d in ds:
        primes=[p for p in (3,17,19) if d%p==0]
        K[d]=8*d*prod(p-1 for p in primes)//prod(primes)
        c=F(1)
        for bits in product((0,1),repeat=len(primes)):
            z=1+T**(d//prod(p for p,t in zip(primes,bits) if t))
            c=c/z if sum(bits)%2 else c*z
        assert c.denominator==1
        w=c.numerator
        W[d]=w//(w&-w)
    P=16417
    assert W[513]%P==0 and pow(T,1026,P)==1
    assert all(pow(T,1026//k,P)!=1 for k in (2,3,19))
    M=W[9]
    V={d:W[d]*pow(3,-K[d],M)%M for d in ds}
    active=[d for d in ds if d not in (1,9,17) and V[d]!=1]
    assert active==[3,27,51,153,171]
    for signature in product((-1,0,1),repeat=5):
        rho=9*V[1]*prod(pow(V[d],s,M) for d,s in zip(active,signature))%M
        assert gcd(rho*rho-1,M)==1
    b,c=3**46189,3**11305
    A,B=(b*b-c*c)//2,(b*b+c*c)//2
    assert A%P==9356 and gcd(A,W[513])==1
    rows=[]
    S=(1,27,51,171)
    for R in ((57,459),(459,)):
        e=2-sum(K[d] for d in S)+sum(K[d] for d in R)
        X,Y=3**e*prod(W[d] for d in S),prod(W[d] for d in R)
        r,s=abs(X*X-Y*Y)//2,X*Y
        rho=X*pow(Y,-1,W[513])%W[513]
        assert gcd(rho*rho-1,W[513])==gcd(r,W[513]) and B%s==0
        q=73**2
        N=(A*pow(r,-1,q))**2+(B*pow(s,-1,q))**2
        Gs=[g for g in range(1,q) if g%73 and ((r*r+s*s)*g*g-2*g+N)%q==0]
        rows.append((e,r%P,gcd(r,W[513]),Gs))
    assert rows[0][:3]==(1322,0,16417) and 806 in rows[0][3]
    assert rows[1][:3]==(1034,2794,1) and 5259 in rows[1][3]
    print("1727: independent 243 full-block signatures, actual controls",rows)


if __name__=="__main__":
    subgroup()
    center()
    divisibility()

