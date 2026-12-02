"""Independent order, constant, endpoint and factor controls for Wave 178."""
from fractions import Fraction as F
from math import gcd, isqrt, prod

def order_and_budgets():
    limit=1<<18
    bits=bytearray(b"\1")*limit
    bits[:2]=b"\0\0"
    for p in range(2,isqrt(limit)+1):
        if bits[p]:
            bits[p*p::p]=b"\0"*((limit-1-p*p)//p+1)
    primes=[p for p in range(2,limit) if bits[p]]
    def factors(n):
        for p in primes:
            if p*p>n:
                break
            if n%p==0:
                yield p
                while n%p==0:
                    n//=p
        if n>1:
            yield n
    scale=1<<40
    lo=hi=0
    for p in primes:
        if p==3:
            continue
        fs=tuple(factors(p-1))
        q=p-1
        for r in fs:
            while q%r==0 and pow(6561,q//r,p)==1:
                q//=r
        assert pow(6561,q,p)==1 and all(pow(6561,q//r,p)!=1 for r in fs if q%r==0)
        x,rem=divmod(scale,p*q)
        lo+=x
        hi+=x+bool(rem)
    assert hi==984279177382
    upper=F(hi,scale)+F(1,3)+F(15,64)
    assert upper<F(3,2)
    assert F(5,4)**3<2 and 3/(1-F(4,5))==15
    # e^4>54, and exact domination of the integrated double-exponential tail.
    assert F(2718,1000)**4>54
    assert 6840<5*2**16
    assert 3**18+5*3**8<2**37
    assert 4*F(7,6)**2<8
    # Lower-mass budget: pool /128, m >= 2^-12 sqrt(mu L),
    # p >=1/4 and a factor 1/2 to absorb the cell endpoint count.
    assert (2**25)**2 >= (128*4096*4*2)**2*32
    eps=F(1,2**100)
    assert (2**85)*eps<F(1,128)
    assert F(1,2**25)*eps*(eps/32)**2/2==F(1,2**336)
    assert F(1,2**336)/2**40==F(1,2**376)
    assert {pow(3,8*j,7)+pow(5,8,7) for j in range(3)}=={5,6,8}
    assert pow(5,80,7)==pow(5,8,7)
    print("independent orders",len(primes)-1,lo,hi,"mean upper",upper)
    print("annuli, exponential tail, open mod-7 classes, exact decrement arithmetic checked")

def shifted_fixture():
    M,a,k=1512,287,443
    s,t=3**8+5**8,3**16+5**8
    n,P,q1,q2=6000204455,13543583,24979,238471
    A=k*M
    base=q2%A
    prime0=(q1*base+t-s)//k
    j=(q2-base)//A
    assert n==s+k*(prime0+q1*M*j)==t+q1*(base+A*j) and n%M==a
    def roots(slope,constant,p):
        if slope%p:
            return {-constant*pow(slope,-1,p)%p}
        return set() if constant%p else set(range(p))
    panel=[2,3,7,5,41,k,q1,11]
    assert [len(roots(A,base,p)|roots(q1*M,prime0,p)) for p in panel]==[0,0,0,1,1,1,1,2]
    assert 6000000000<n<=6002000000
    print("exact switched prime root matrix",[0,0,0,1,1,1,1,2])

def endpoint_controls():
    assert 1+8+194*3<600
    assert 10**26*10**194*600**2*(6+229*3)<10**229
    controls=[]
    for c in (8,-1,9):
        q=5
        controls.append((36*q*q-20*q*c,5*q*q-c*c))
    assert controls==[(100,61),(1000,124),(0,44)]
    assert {n*n%7 for n in range(7)}=={0,1,2,4}
    assert [c%7 for _,c in controls[:2]]==[5,5]
    assert 55**2<3036<56**2
    assert 2*30**6*3**5*16*3*10**10*200<10**26
    # Independent e=8 Pell walk and alternate Cornacchia sign.
    u,z=1,0
    a,b=39480499,2496966
    for _ in range(8):
        u,z=a*u+250*b*z,b*u+a*z
    w=100*z**4+36*z*z+5
    q,r=w,-pow(2,(w-1)//4,w)%w
    while r*r>w:
        q,r=r,q%r
    x,y=sorted((r,isqrt(w-r*r)),reverse=True)
    h=10*z*z+1-x
    assert x*x+y*y==w and 0<=h<=10*z*z+1
    assert y*y==(16+20*h)*z*z+4+2*h-h*h >= (16+10*h)*z*z+4+h
    print("endpoint cut 229, exact three branches, genuine off-orbit coordinate inequality")

def factor_gate():
    cases=splits=0
    for C in range(17,258,8):
        for c in range(2,isqrt(C)+1,4):
            for d in range(4,isqrt(C)+1,4):
                N,B=C-c*c,C-d*d
                if min(N,B)<2 or gcd(C,c*d)>1 or gcd(N,B)>1:
                    continue
                for D in range(1,24,2):
                    if gcd(D,2*N*B*C)>1:
                        continue
                    M=N*B*D*D
                    for y in range(1,isqrt(M//C)+1):
                        x=isqrt(M-C*y*y)
                        if x*x+C*y*y!=M or gcd(x,y)>1:
                            continue
                        w=x*pow(c*d*D,-1,C)%C
                        f=gcd(w+1,C)
                        assert w*w%C==1 and gcd(f,C//f)==1
                        assert f%4==C//f%4==(3 if D%4==1 else 1)
                        cases+=1
                        splits+=D%4==1
    assert cases>10 and splits>=1
    # Exact saturation at C with a nontrivial prime-power factor.
    norm_cases=0
    for C in (33,41,297):
        for u in range(1,80):
            for v in range(0,25):
                if gcd(u,v)!=1:
                    continue
                t=u*u+C*v*v
                a,b=F(u*u-C*v*v,t),F(2*u*v,t)
                if gcd(a.denominator*b.denominator,C)!=1:
                    continue
                f=gcd(u,C)
                assert gcd(f,C//f)==1
                r=a.numerator*pow(a.denominator,-1,C)%C
                assert gcd(r+1,C)==f
                norm_cases+=1
    print("exhaustive small primitive symbol gates",cases,splits,"integral rotations",norm_cases)

order_and_budgets()
shifted_fixture()
endpoint_controls()
factor_gate()
