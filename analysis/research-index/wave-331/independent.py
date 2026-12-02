"""Independent Wave 331 rational and native controls."""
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


def totient(n):
    return sum(gcd(n,j)==1 for j in range(1,n+1))


def factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
        p+=1
    if n>1:
        yield n


def order(base,p):
    k=p-1
    for v in factors(k):
        while k%v==0 and pow(base,k//v,p)==1:
            k//=v
    return k


def constants():
    log3=ln_exact(3)
    assert log3[1]<F(1099,1000)
    assert ln_exact(H)[0]>10
    # Sum the possible cyclotomic logarithmic error geometrically.
    q=F(1,3**H)
    assert q/(1-q)**2<1
    lower=sum(F(1,n) for n in range(1,1001))-ln_exact(1000)[0]
    assert lower<ln_exact(F(891,500))[0]
    shift=F(1,257)
    const=F(251,1782)+(ln_exact(F(11,10))[1]+2*(ln_exact(257)[1]+1))/257
    S=0
    for i in range(1,257):
        S+=totient(i)
        layer=F(1099,1000)*S+F(i,H)
        w=F(1,i*(i+1))
        shift+=w/layer
        const+=w*ln_exact(layer)[1]
    shift*=F(7,10)*34215
    assert ceil(shift*10**12)==13624806995210937
    assert ceil(const*10**12)==1369520238488
    assert shift<13625 and const<F(137,100)
    assert F(13625,H)+F(137,100)<3
    print("Jensen directed ceilings 13624806995210937 1369520238488 scale 10^12")


def panel():
    from array import array
    primes=[p for p in range(2,35802) if not any(p%d==0 for d in range(2,isqrt(p)+1))]
    inert=[p for p in primes if p%4==3]
    panel_orders={p:order(3,p) for p in primes if p<=12000 and p%4==1}
    assert (len(inert),len(panel_orders))==(1914,707)
    assert (2*prod(inert)*prod(panel_orders)).bit_length()==34215
    assert ln_exact(2)[1]<F(7,10)
    assert F(1099,1000)+F(7*34215,10*H)<2
    assert 2*prod(F(p,p-1) for p in inert)>F(37,5)
    # Independent exact layer sieve with a fourth log term and scale.
    scale=10**12
    weights={p:int(scale*sum(F(1,j*p**j) for j in range(1,5))) for p in panel_orders}
    high=2**19
    admitted=[array('Q',[0])*(high-H) for _ in range(13)]
    for p,k in panel_orders.items():
        for i in range(1,13):
            if k%i:
                continue
            step=k//i
            for a in range((H//step+1)*step,high+1,step):
                if gcd(a//step,i)==1:
                    admitted[i][a-H-1]+=weights[p]
    total=sum(weights.values())
    minimal=(10*scale,0)
    for offset in range(high-H):
        missing,value=total,0
        for j,row in enumerate(admitted[1:],1):
            missing-=row[offset]
            # exp(L) >= 1+L+L^2/2+L^3/6.
            numerator=6*scale**2*missing+3*scale*missing**2+missing**3
            value+=10*scale*numerator//((6*scale**3+numerator)*j*(j+1))
        minimal=min(minimal,(value,H+offset+1))
    assert minimal[0]>F(2155,1000)*scale
    print("independent panel lower bound and minimizer",*minimal,"scale 10^12")
    for p,a,b,h,credit in [(67158649,90267,60178,180534,True),
                           (67630081,211344,301920,2113440,True),
                           (67109123,193957,67109122,67109122,False)]:
        assert p>Z and not any(p%d==0 for d in range(2,isqrt(p)+1))
        assert (order(3,p),order(5,p),lcm(a,b))==(a,b,h)
        assert H<a<=high and (max(a,b)<=high)==credit
        assert a>H and b>10000
    print("actual anchor controls 67158649 67630081 67109123")


def power_bounds(x,k):
    scale=10**13
    a=F(root_floor(x*scale**k,k),scale)
    return a,a+F(1,scale)


def area_and_credit(cyclotomic):
    alpha,B,eps=F(17,50),F(909,500),F(27,10000)
    E=(1-eps)*Z
    C=F(891,3700)*F(2407,1000)*F(Z,Z-1)*(1+eps)
    s=F(7,9)
    T=Z*2**20
    M=2**19

    def numerator(x,upper):
        return (ln_exact(x+13625)[upper]+F(137,100)
                if cyclotomic else ln_exact(x)[upper]+3)

    def envelope(x,upper,integer=False):
        def ratio(y,discount):
            root=(root_floor(y*y,3) if integer else power_bounds(y*y,3)[1-upper])
            return (numerator(y,upper)-discount)/root
        if x>M:
            return ratio(x,0)
        return max(ratio(M,0),ratio(x,F(2155,1000)))

    assert T>alpha*M**2
    rem=F(2,root_floor(T**7,9))*((ln_exact(T/alpha)[1]/2+3)/s+F(1,2)/s**2)
    acc=0
    left=F(0)
    for k in range(-8,20):
        base=Z*F(2)**k
        for j in range(1,129):
            right=base*(1+F(j,128))
            m=max(H,isqrt(left//alpha))
            h=max(m,root_floor((left/B)**2,3))
            w=(right-left)/(E+left)
            inc=envelope(m,1,integer=True)*(w-w*w/2+w**3/3)/root_floor(h*h,3)
            acc+=ceil(inc*10**38)
            left=right
    gross=ceil(C*(F(acc,10**38)+rem)*10**24/ln_exact(Z)[0])
    credit=[]
    for j in range(1,11):
        inside=0
        max_next=power_bounds(F(((j+1)*H)**2),3)[0]
        for k in range(128):
            left=F((128*j+k)*H,128)
            right=left+F(H,128)
            rlo,rhi=power_bounds(right,2)
            lower,upper=B*right*rlo,B*right*rhi
            m_hi=max(F(H),power_bounds(upper/alpha,2)[1])
            if m_hi>=left/j:
                continue
            width=max(F(),lower-B*left*power_bounds(left,2)[1])
            x=max(F(),envelope(m_hi,0)-envelope(left/j,1))
            y=max(F(),1/power_bounds(right*right,3)[1]-1/max_next)
            inside+=int(10**42*width*x*y/(E+upper))
        credit.append(int(C*F(inside*10**24,10**42)/ln_exact(Z)[1]))
    expected=(
      (375777805562546620,2086923505597133,405769173728394615)
      if cyclotomic else
      (423372148090689461,2277398855707532,453173040906427057))
    full=gross-sum(credit)+2801378708131500+6874886269932490+22402026693381137+1
    assert (gross,sum(credit),full)==expected,(gross,sum(credit),full)
    print("independent tail",int(cyclotomic),gross,sum(credit),full)


def endpoint_control():
    # Equality of shifted real endpoints and exact integer denominator.
    X=F(401,4)
    labels=(28,28,126,0)
    N=int(2*X)-int(X)
    assert N==100 and X/N==F(401,400)
    for label in labels:
        rows=range(-130,205)
        first=[n-label for n in rows if X<n<=2*X]
        second=[u for u in rows if X-label<u<=2*X-label]
        assert first==second and len(first)==N
    print("physical real endpoint control",X,N,X/N,labels)


if __name__=="__main__":
    constants()
    panel()
    area_and_credit(False)
    area_and_credit(True)
    endpoint_control()
