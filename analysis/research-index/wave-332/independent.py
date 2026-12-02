"""Independent Wave 332 directed arithmetic and exact controls."""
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



def guard():
    Z,H,U,V=2**26,27225,7*27225,40*27225
    alpha,beta=F(199,250),F(399,250)
    c,C=F(487,200),F(493,200)
    L=F(200,191)
    assert F(39,25)**2 < c < C and F(39,25)*165>250
    assert H>30**3 and U<437**2 and V<10000**2
    assert U*437/(alpha*F(39,25))<Z and F(8,5)*V<Z
    assert F(2,75)+F(V,Z)<F(9,200)
    assert F(4,5)+F(V,Z)<1
    assert 1/(alpha*beta)+F(8,5)/(1-F(2,75))<c
    assert 1/(alpha*beta)+F(8,5)*L<C and 2*L<3
    for constant, bound in ((c,F(240,1000)),(C,F(241,1000))):
        assert (F(4,3)**2 * constant**3)**3 < bound**6 * 10000**2
    ratio=F(2407,1000)
    assert F(6,25)**6*U<ratio**6<F(241,1000)**6*V
    ell=251*2**22
    assert 2**30-ell==20971520
    def room(k):
        return F(693147,10**6)*k/2-F(1003,1000)*Z-F(29658580089,100)-230*F(7,10)
    assert room(ell)==F(60383529459,62500)>900000
    assert room(250*2**22)<0
    assert F(ell,2**13)-4*25820-400==24832
    c0=F(99,100)*F(693147,10**6)*ell
    assert c0>=2**29 and F(621,1000)*c0>2**28
    print("earlier lattice and AP",ell,room(ell),24832,"lower lattice slack",room(250*2**22))


def roots(x,k):
    scale=10**13
    d=F(root_floor(x*scale**k,k),scale)
    return d,d+F(1,scale)


def price(h,adaptive,upper):
    q=1-upper
    U=7*H
    bound=F(240,2407)
    old=(max(bound/roots(h,2)[q],1/roots(F(U*U),3)[q])
         if h<=U else 1/roots(h*h,3)[q])
    return min(old,F(241,2407)/roots(h,2)[q]) if adaptive else old


def area(adaptive):
    alpha,B,delta=F(17,50),F(909,500),F(27,10000)
    E=(1-delta)*Z
    C=F(891,3700)*F(2407,1000)*F(Z,Z-1)*(1+delta)
    M=2**19
    def envelope(x,upper,integer=False):
        def branch(y,disc):
            den=root_floor(y*y,3) if integer else roots(y*y,3)[1-upper]
            return (ln_exact(y+13625)[upper]+F(137,100)-disc)/den
        return branch(x,0) if x>M else max(branch(M,0),branch(x,F(2155,1000)))
    T=Z*2**20
    s=F(7,9)
    assert T>alpha*M**2 and root_floor((T/B)**2,3)>40*H
    rem=F(2,root_floor(T**7,9))*((ln_exact(T/alpha)[1]/2+3)/s+F(1,2)/s**2)
    left=F()
    acc=0
    for k in range(-8,20):
        base=Z*F(2)**k
        for j in range(1,129):
            right=base*(1+F(j,128))
            m=max(H,isqrt(left//alpha))
            h=max(m,root_floor((left/B)**2,3))
            w=(right-left)/(E+left)
            cell=envelope(m,1,True)*(w-w*w/2+w**3/3)*price(F(h),adaptive,1)
            acc+=ceil(cell*10**38)
            left=right
    gross=ceil(C*(F(acc,10**38)+rem)*10**24/ln_exact(Z)[0])
    credits=[]
    for j in range(1,11):
        acc=0
        for k in range(128):
            l=F((128*j+k)*H,128)
            r=l+F(H,128)
            low,high=(B*r*q for q in roots(r,2))
            m_hi=max(F(H),roots(high/alpha,2)[1])
            if m_hi>=l/j:
                continue
            width=max(F(),low-B*l*roots(l,2)[1])
            g=max(F(),envelope(m_hi,0)-envelope(l/j,1))
            v=max(F(),price(r,adaptive,0)-price(F((j+1)*H),adaptive,1))
            acc+=int(10**42*width*g*v/(E+high))
        credits.append(int(C*F(acc*10**24,10**42)/ln_exact(Z)[1]))
    net=gross-sum(credits)
    tail=net+sum((2801378708131500,6874886269932490,22402026693381137))+1
    expect=(272299321605990201,976914637920878,303400698639514451) if adaptive else (
            296393318913945052,912391726969322,327559218858420858)
    assert (gross,sum(credits),tail)==expect,(gross,sum(credits),tail)
    print("directed tail",int(adaptive),gross,sum(credits),net,tail)


def prefix():
    # Exact cycle variance and the refund with a lower literal prefix length.
    # Use both tight and censored terms, including upper ranks beyond 4A.
    A=F(10021,7)
    ranks=((F(3,5),2048),(F(19,23),4096),(F(7,12),2**16))
    M=sum(w for w,k in ranks)
    T=sum(w*k for w,k in ranks)
    actual=sum(w*max(1/A-k/(4*A*A),0) for w,k in ranks)
    assert actual > M/A-T/(4*A*A) and ranks[-1][1]>4*A
    for mass,k in ranks:
        for cycle in (k//2,k-1,k):
            for length in (ceil(A),ceil(A)+1,2*k,3*k+101):
                # Direct histogram variation from the uniform distribution.
                q,r=divmod(length,cycle)
                x=F(q+1,length)-F(1,cycle)
                y=F(q,length)-F(1,cycle)
                d=r*x*x+(cycle-r)*y*y
                assert d==F(r*(cycle-r),cycle*length**2)
                assert d<=min(1/A,k/(4*A*A))
    x=F(401,4)
    N=(2*x)//1-x//1
    labels=(28,28,126,0)
    assert N==100 and x/N==F(401,400)
    for label in labels:
        a=[n-label for n in range(-130,205) if x<n<=2*x]
        b=[u for u in range(-130,205) if x-label<u<=2*x-label]
        assert len(a)==N and a==b
    print("exact cyclic-prefix variance, censored refund, and repeated labels",N,x/N)


if __name__=="__main__":
    guard()
    area(False)
    area(True)
    prefix()
