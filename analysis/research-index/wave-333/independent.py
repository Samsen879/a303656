"""Independent Wave 333 directed guards and mixed-cofactor supplement."""
from fractions import Fraction as F
from functools import cache
from math import gcd,isqrt,lcm,prod

Z,H=2**26,27225


def ceil(x,d=1):
    return -((-x)//d)


def root_floor(x,k):
    x=int(x)
    u=1<<((x.bit_length()+k-1)//k)
    l=0
    while u-l>1:
        m=(u+l)//2
        if m**k>x:
            u=m
        else:
            l=m
    return u if u**k<=x else l


PLOG=10**44


def atanh_series(v):
    # Bounds 2*atanh(v), 0<=v<=1/3, on a directed integer scale.
    lo,hi=v*PLOG//1,ceil(v*PLOG)
    r2lo=lo*lo//PLOG
    r2hi=ceil(hi*hi,PLOG)
    pl,ph=lo,hi
    y,z=0,0
    for k in range(56):
        y+=2*pl//(2*k+1)
        z+=ceil(2*ph,2*k+1)
        pl=pl*r2lo//PLOG
        ph=ceil(ph*r2hi,PLOG)
    assert 2*PLOG*F(1,3)**113/(113*(1-F(1,9)))<1
    return y,z+1


L2=atanh_series(F(1,3))


@cache
def ln_exact(x):
    q=F(x)
    assert q>=1
    e=q.numerator.bit_length()-q.denominator.bit_length()
    if q<2**e:
        e-=1
    y=q/F(2)**e
    a,b=atanh_series((y-1)/(y+1))
    return F(a+e*L2[0],PLOG),F(b+e*L2[1],PLOG)



def order(b,p):
    assert p>2 and all(p%d for d in range(2,isqrt(p)+1))
    k,n=p-1,p-1
    factors=[]
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            factors.append(d)
            while n%d==0:
                n//=d
    if n>1:
        factors.append(n)
    for d in factors:
        while k%d==0 and pow(b,k//d,p)==1:
            k//=d
    return k


def small_reservoir(base,h):
    # Independent direct LCM and literal valuations on small inputs.
    ref=lcm(*(base**n-1 for n in range(1,h+1)))
    phi=[1]
    for j in range(1,h+1):
        z=prod(phi[i] for i in range(1,j) if j%i==0)
        d,r=divmod(base**j-1,z)
        assert r==0
        phi.append(d)
    return ref,prod(phi)


def modulus_guards():
    for b in (3,5,6):
        for h in (1,2,8,17,30):
            a,c=small_reservoir(b,h)
            assert a==c
    B=523994786
    Rbits=13395334
    full=2*(B+231)
    thin=2*(B-Rbits+1+231)
    reserve=4*25820+400
    assert full==1047990034 and thin==1021199368
    assert F(full,8192)-reserve==F(99321737,4096)
    assert F(thin,8192)-reserve==F(21481601,1024)
    assert (B-1)-(249*2**21)==1803937
    assert 251*2**22-full==4780270
    assert 250*2**22-full==585966
    assert full-thin==26790666 and 249*2**22-thin==23182328
    assert order(3,285529759)==95176586 and order(5,285529759)==9937
    assert order(3,67516079)==33758039 and order(5,67516079)==9151
    print("earlier exact exponents",full,thin,"reserves",F(full,8192)-reserve,F(thin,8192)-reserve)


def supplement():
    T,H,B0=2**28,27225,13395334
    u,v=F(199,250),F(399,250)
    assert u**3>F(1,4)
    # The adaptive proof continues to both orders >= 9001.
    assert 40*H<9001**2 and F(4,5)+F(40*H,T)<1
    assert F(2,75)+F(40*H,T)<F(9,200)
    assert F(4,3)**2*F(493,200)**3<F(259,50)**2
    assert F(104,5)**3<9001 and F(259,50)/F(104,5)<F(1,4)
    assert 1/(u*v)+F(8,5)/(1-F(2,75))<F(487,200)
    assert F(487,200)**6<F(1,4)**6*40*H
    assert ln_exact(H+13625)[1]<11
    assert ln_exact(2)[1]<F(693148,10**6)
    assert 904**3<H**2 and 165**2==H
    intercept=F(137,100)
    normalized=F(891,3700)*(
        (11+intercept)*(F(1,9001*H)+F(1,4*904*165))
        +3*(28*F(693148,10**6)+F(13625,T)+intercept)/T)
    upper=ceil(F(B0,28)*normalized*10**24/(T-1))
    assert upper==9019253511962215
    baseline=303400698639514451
    assert baseline+upper==312419952151476666
    # An additional isolated check rounds the prime count down and
    # uses directed logs and roots, without changing the frozen ledger.
    simple=F(B0//28,T-1)*F(891,3700)*(
        (ln_exact(H+13625)[1]+intercept)*(F(1,9001*H)+F(1,4*904*165))
        +3*(ln_exact(T+13625)[1]+intercept)/T)
    assert ceil(simple*10**24)<upper
    print("directed mixed supplement",upper,"complete tail",baseline+upper)


def floor_check():
    X=F(401,4)
    N=(2*X)//1-X//1
    assert N==100 and X/N==F(401,400)
    for t in (0,28,28,126):
        assert (2*X-t)//1-(X-t)//1==N
    print("real floor control",X,N,X/N)


if __name__=="__main__":
    modulus_guards()
    supplement()
    floor_check()
