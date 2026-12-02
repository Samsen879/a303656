"""Independent exact controls for Wave 179."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt,prod

def ceiling():
    def atan_bracket(q):
        lo=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(40))
        return lo,lo+F(1,81*q**81)
    a,b=atan_bracket(2)
    c,d=atan_bracket(3)
    pi0,pi1=4*(a+c),4*(b+d)
    rt0,rt1=F(141421356,10**8),F(141421357,10**8)
    assert rt0**2<2<rt1**2
    cap0=8*rt0/3*(F(5,2)-3*pi1/4)
    cap1=8*rt1/3*(F(5,2)-3*pi0/4)
    need=pi0/2-1/(1-F(22689,10**8))
    assert F(542,1000)<cap0<cap1<F(543,1000)
    assert need-cap1>F(11,400)
    assert need-F(8,45)>F(3927,10000)
    # Squared product of normalized prime, cofactor and local constants.
    assert (F(4)*4*F(1,2)*F(1,2)/2)**2*F(1,2)==2
    assert (F(8,3)*F(2,5))**2*2*F(3,2)**3*F(1,3)**5==F(8,45)**2
    D=10000
    sieve=bytearray(b"\1")*(D+1)
    sieve[:2]=b"\0\0"
    for p in range(2,isqrt(D)+1):
        if sieve[p]:
            sieve[p*p::p]=b"\0"*((D-p*p)//p+1)
    h=3**16-3**8
    rows={1:F(1)}
    for p in range(11,D+1,4):
        if sieve[p]:
            v=F(2-(h%p==0),p)
            rows.update({p*d:a*v/(1-v) for d,a in list(rows.items()) if p*d<=D})
    G=sum(rows.values())
    res=[]
    for p in (443,11):
        full=sum(a for d,a in rows.items() if d%p)
        cut=sum(a for d,a in rows.items() if d%p and p*d<=D)
        res.append((10**6*((full-cut)/G)**2)//1)
    assert res==[283637,28784]
    print("independent ceiling enclosures and prime-product fixture weights",res)

def sectors():
    def power_walk(e):
        a,b=39480499,2496966
        u,z=1,0
        for _ in range(e):
            u,z=a*u+250*b*z,b*u+a*z
        return u,z
    U,Z=power_walk(8)
    W=100*Z**4+36*Z*Z+5
    a,r=W,-pow(2,(W-1)//4,W)%W
    while r*r>W:
        a,r=r,a%r
    x,y=r,isqrt(W-r*r)
    assert x*x+y*y==W
    counts=[0,0,0]
    for u,v in product(range(-15,16),repeat=2):
        if gcd(u,v)!=1:
            continue
        N=u*u+v*v
        if N>100:
            continue
        P,Q=u*x+v*y,u*y-v*x
        X=50*Z*Z+9
        assert (5*P)**2-N*X*X==44*N-25*Q*Q
        assert (u*P-v*Q,v*P+u*Q)==(N*x,N*y)
        assert N%11!=0 and 44*N-25*Q*Q!=0
        j=0 if isqrt(N)**2==N else (1 if N%10==0 and isqrt(N//10)**2==N//10 else 2)
        counts[j]+=1
        if j==0:
            assert Q*Q>2*isqrt(N)*Z*Z
    assert all(counts)
    cutoff=10**229
    for N,ceiling,threshold in ((10**6,20,198),(2,3,204)):
        x=N*ceiling
        assert 10**20*x*(x+1+3*10**threshold)*(6+229*3)<cutoff
    assert 100*20*5700<4000**2
    print("all primitive directions N<=100 on old e=8, by field type",counts)

def reduce_form(a,r,b):
    while True:
        # Translate into (-a/2,a/2], then swap only if strictly needed.
        rnew=(r+(a-1)//2)%a-(a-1)//2
        delta=(rnew-r)//a
        b+=2*r*delta+a*delta*delta
        r=rnew
        if b>=a:
            return (a,abs(r) if b==a else r,b)
        a,r,b=b,-r,a

def classes(D):
    out=[]
    for a in range(1,isqrt(4*D//3)+1):
        for r in range(-(a-1)//2,a//2+1):
            if 2*r<=-a:
                continue
            b,rem=divmod(r*r+D,a)
            if not rem and b>=a and (b>a or r>=0) and gcd(a,2*r,b)==1:
                out.append((a,r,b))
    return out

def square_class(D,form):
    a,r,b=form
    t=next(t for t in range(100) if gcd(a+2*r*t+b*t*t,2*D)==1)
    A=a+2*r*t+b*t*t
    R=r+b*t
    if A==1:
        return (1,0,D)
    q,rem=divmod(R*R+D,A)
    assert rem==0
    lift=R-A*q*pow(2*R,-1,A)
    return reduce_form(A*A,lift,(lift*lift+D)//(A*A))

def census(D):
    fs=classes(D)
    sq={f:square_class(D,f) for f in fs}
    assert all(x in sq for x in sq.values())
    tors={f for f,v in sq.items() if v==(1,0,D)}
    return set(sq.values()),tors

def conductor():
    rows=[]
    for D,p in ((73,11),(73,37),(153,7),(153,13)):
        assert pow(-D%p,(p-1)//2,p)==1
        sq,tor=census(D)
        A=D*p*p
        up,up2=census(A)
        assert len(up2)==2*len(tor)
        old=reduce_form(2,1,(D+1)//2)
        lifts=tuple(reduce_form(2*d,d,(d+A//d)//2) for d in (1,p*p))
        assert len(set(lifts))==2 and set(lifts)<=up2
        ok=tuple(x in up for x in lifts)
        if D==73:
            assert old in sq and ok==((False,True) if p==11 else (False,False))
        rows.append((D,p,len(tor & sq),len(up2 & up),ok))
    D=(3**540+5**270+7986363-3**113-5**200)//(441*39929)
    for p in (5,13):
        assert pow(-D%p,(p-1)//2,p)==1 and pow(2,(p-1)//2,p)==p-1
        assert pow(p-1,(p-1)//2,p)==1
    print("independent reduced-square controls including nonmaximal D=153",rows)

ceiling()
sectors()
conductor()
