from collections import defaultdict
from decimal import Context, Decimal, ROUND_FLOOR, ROUND_CEILING, MAX_EMAX, MIN_EMIN
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import ceil, floor, isqrt
from runpy import run_path

previous = run_path("checked-baseline.py")
J = previous["J"]
unit = previous["positive_unit"]
series = previous["series"]
logunit = previous["logunit"]
log2 = previous["LOG2"]
log5 = previous["LOG5"]

@cache
def log(x):
    e = x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**e:
        e -= 1
    a,b = series(x/F(2)**e)
    return a+e*log2[e<0],b+e*log2[e>=0]

def trace(j,B,h,labels):
    hi = F(1,5**min(j,104))
    lo = F(0) if j>104 else hi
    values = [B+c*r for c,r in product((min(labels),max(labels)),(lo,hi))]
    x,y = min(values),max(values)
    t,s = (h*lo)**2,(h*hi)**2
    assert x>0
    return 2*x+t/(2*x+t/(2*x)),2*y+s/(2*y)

def range_n(j,B,h,p,band):
    L,U = band
    ctr = 2*B
    a,b = log(F(ctr,h))
    elo,ehi = logunit(p)
    lower = j*log5[0]+a+1-F(ctr,L)
    upper = j*log5[1]+b+F(U,ctr)-1
    A = ceil(min(lower/e for e in (elo,ehi))-F(1,2))
    B = floor(max(upper/e for e in (elo,ehi))+F(1,2))
    return range(max(A,0),B+1)

contexts = [Context(prec=80,rounding=r,Emin=MIN_EMIN,Emax=MAX_EMAX)
            for r in (ROUND_FLOOR,ROUND_CEILING)]

def dpow(a,n,ctx):
    z = Decimal(1)
    for bit in bin(n)[2:]:
        z = ctx.multiply(z,z)
        if bit=="1":
            z=ctx.multiply(z,a)
    return z

@cache
def ratio(j,p,n):
    bounds = []
    scale = 1<<300
    a = p*scale+isqrt((p*p-1)*scale*scale)
    for h,ctx in enumerate(contexts):
        eps = ctx.divide(Decimal(a+h),Decimal(scale))
        numerator = dpow(eps,n,ctx)
        denominator = dpow(Decimal(5),j,contexts[1-h])
        value = ctx.divide(numerator,denominator)
        assert value.is_finite() and value>0 and abs(value.adjusted())<400
        bounds.append(F(value))
    return bounds

def range_x(j,h,p,n,band):
    a,b = ratio(j,p,n)
    L,U = band
    g,k = L/b,U/a
    def f(x):
        return (x-h*h/x)/2
    return ceil(f(g)),floor(f(k))

def transfers(t):
    out = defaultdict(set)
    B = t*t+1
    for x0,y0 in product(range(33),repeat=2):
        A=x0*x0+y0*y0
        if isqrt(A)**2==A:
            continue
        for x,y in product({x0,-x0},{y0,-y0}):
            h,c = abs(x-t*y),t*x+y
            if h:
                assert A*B-c*c==h*h
                out[B,h].add(c)
    return out

def scan(name,groups,N,C):
    readouts=[]
    for (B,h),labels in sorted(groups.items()):
        d = 1
        for p,e in previous["factoring"](B):
            d *= p**(e%2)
        p,_ = unit(d)
        band = trace(J,B,h,labels)
        ns = list(range_n(J,B,h,p,band))
        assert len(ns)==1
        n, = ns
        interval = range_x(J,h,p,n,band)
        assert interval[0]>interval[1]
        readouts.append((B,h,ns[0],interval))
        if (B,h)==(661,7590):
            assert interval==(-91038935855,-91038935856) and n==1453471151205
    assert len(readouts)==N and sum(map(len,groups.values()))==C
    print("Native",name,N,C,"one exponent per group, all integer seed intervals empty",flush=True)

def finite(t,groups,expected):
    B = t*t+1
    truth=set()
    for x,y in product(range(-32,33),repeat=2):
        A=x*x+y*y
        h,c=abs(x-t*y),t*x+y
        if not h or isqrt(A)**2==A:
            continue
        val=(x+5*t)**2+(y+5)**2
        k=isqrt(val)
        if k*k==val:
            truth.add((h,c,k))
    actual=set()
    p,r=unit(B)
    for (_,h),labels in groups.items():
        band=trace(1,B,h,labels)
        for n in range_n(1,B,h,p,band):
            a,b=range_x(1,h,p,n,band)
            for x in range(a,b+1):
                if 2*x*x>h*h*(p-1) or (2*x*x==h*h*(p-1) and x>=0):
                    continue
                y=isqrt((x*x+h*h)//B)
                if x*x+h*h!=B*y*y:
                    continue
                for _ in range(n):
                    x,y=p*x+B*r*y,r*x+p*y
                if x-5*B in labels:
                    actual.add((h,x-5*B,y))
    assert actual==truth and len(truth)==expected
    print("Direct physical q=5 squares and exact canonical reconstruction",B,len(actual),flush=True)

def boundary():
    q=5**24
    k=(q+40)//80
    h,x,y=k,1599*k-20*q,80*k-q
    assert abs(x-20*y)==h
    C=20*x+y
    labels={C-401,C+401}
    raw=[]
    for s in (-1,0,1):
        a,b=x+20*s,y+s
        assert abs(a-20*b)==h and (20*a+b)==C+401*s
        norm=(a+20*q)**2+(b+q)**2
        raw.append(isqrt(norm)**2==norm)
    assert raw==[False,True,False]
    band=trace(24,401,h,labels)
    p,r=801,40
    assert list(range_n(24,401,h,p,band))==[1,2]
    assert [range_x(24,h,p,n,band) for n in (1,2)]==[(20*h,20*h),(-20*h,-20*h)]
    wide_l=2*401+F(2*min(labels),q)
    wide_u=2*401+F(2*max(labels),q)+F(h*h,q*q)/wide_l
    loose=(wide_l,wide_u)
    assert sum(max(0,hi-lo+1) for n in range_n(24,401,h,p,loose)
               for lo,hi in [range_x(24,h,p,n,loose)])==7257806
    assert 2*(20*h)**2==h*h*(p-1)
    seed=(-20*h,h)
    X,Y=seed
    for _ in range(2):
        X,Y=p*X+401*r*Y,r*X+p*Y
    assert X-401*q==C and Y==1601*k and C not in labels
    print("B=401 independent: 7257806 -> 2 -> 1 canonical -> 0 signed-label hits",
          "delta",h,"excluded middle C",C,flush=True)

if __name__=="__main__":
    scan("small",previous["small_groups"](),954,2312)
    scan("B=661",previous["big_groups"](),2519,3307)
    for t,N,C,s in ((10,351,3959,117),(14,479,3970,94),(16,543,3976,90)):
        g=transfers(t)
        scan(t*t+1,g,N,C)
        finite(t,g,s)
    boundary()
