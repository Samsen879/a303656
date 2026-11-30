from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import isqrt
import baseline as old

J = old.J
W = 192
S = 1 << W

def ceil(x):
    return -(-x.numerator // x.denominator)

def trace_band(j, B, delta, cs):
    h = F(1, 5**min(j, 96))
    l = h if j <= 96 else F(0)
    values = [2*c*r for c in (min(cs),max(cs)) for r in (l,h)]
    lo, hi = 2*B+min(values), 2*B+max(values)
    assert lo>0
    return lo, hi+delta**2*h*h/lo

def exp2(e):
    return F(1 << e) if e >= 0 else F(1, 1 << -e)

def log2floor(x):
    e=x.numerator.bit_length()-x.denominator.bit_length()
    return e-(x<exp2(e))

@cache
def log_bounds(x):
    e=log2floor(x)
    a,b=old.log_series(x/exp2(e))
    u,v=old.ln2 if e>=0 else old.ln2[::-1]
    return old.enclose((a+e*u,b+e*v))

def n_band(j, B, delta, eps, band):
    low,high=band
    a,b=old.logunit(eps[0])
    center=2*B
    lo,hi=log_bounds(F(center,delta))
    u=j*old.L5[0]+lo + min(0, (old.S*(1-center/low))//1)
    v=j*old.L5[1]+hi + max(0, ceil(old.S*(high/center-1)))
    assert a>0
    return range(max(0,ceil(F(u,b if u>=0 else a)-F(1,2))),
                 (F(v,a if v>=0 else b)+F(1,2))//1+1)

def scaled(z, e, up):
    # z is a positive integer representing z*2**e.
    k=z.bit_length()-1-W
    if k>0:
        z=(z+((1<<k)-1 if up else 0))>>k
    else:
        z <<= -k
    e+=k
    if z==2*S:
        return S,e+1
    assert S<=z<2*S
    return z,e

def mul(a,b,up):
    return scaled(a[0]*b[0],a[1]+b[1],up)

def power(a,n,up):
    z=(S,-W)
    while n:
        if n&1:
            z=mul(z,a,up)
        a=mul(a,a,up)
        n//=2
    return z

@cache
def ratio(j,p,n):
    a=p*S+isqrt((p*p-1)*S*S)
    ep=(scaled(a,-W,False),scaled(a+1,-W,True))
    q=scaled(5,0,False)
    u,v=(power(ep[i],n,i) for i in (0,1))
    l,h=(power(q,j,i) for i in (0,1))
    e,f=u[1]-h[1],v[1]-l[1]
    # Stop explicitly if the exponent difference is too large to materialize.
    assert max(abs(e),abs(f))<=1024
    return F(u[0],h[0])*exp2(e),F(v[0],l[0])*exp2(f)

def integer_band(j,delta,eps,n,band):
    a,b=ratio(j,eps[0],n)
    lower,upper=band
    g,h=lower/b,upper/a
    f=lambda t:(t-delta**2/t)/2
    return ceil(f(g)),f(h)//1

def scan(groups, setup=None, j=J):
    count=Counter(groups=len(groups), signed=sum(map(len,groups.values())))
    for (B,delta),cs in sorted(groups.items()):
        d,e=old.sf(B)
        ep=old.unit(d)
        band=trace_band(j,B,delta,cs)
        ns=n_band(j,B,delta,ep,band)
        count['indices']+=len(ns)
        count['max_width']=max(count['max_width'],len(ns))
        if setup:
            rows=setup(d,delta,ep)
        for n in ns:
            l,h=integer_band(j,delta,ep,n,band)
            count['integer_x']+=max(0,h-l+1)
            if setup:
                count['seed_hits']+=sum(l<=x<=h for x,y in rows)
    return dict(sorted(count.items()))

def transfer_groups(t):
    B=t*t+1
    assert B>100 and B!=661 and all(B%p for p in range(2,isqrt(B)+1))
    groups=defaultdict(set)
    signed=0
    for x,y in product(range(-32,33),repeat=2):
        A=x*x+y*y
        delta=abs(x-t*y)
        if isqrt(A)**2==A or not delta:
            continue
        C=t*x+y
        assert A*B-C*C==delta**2
        groups[B,delta].add(C)
        signed+=1
    return groups,signed

def literal_seeds(d,delta,ep):
    p,r=ep
    limit=delta*(isqrt(2*p)+1)//2+1
    ymax=isqrt((limit**2+delta**2)//d)
    out=[]
    for y in range(1,ymax+1):
        u=d*y*y-delta**2
        if 0<=u<=limit**2:
            x=isqrt(u)
            if x*x==u:
                out.extend((k,y) for k in sorted({x,-x}))
    return out

def finite_oracle(t,j,groups):
    B=t*t+1
    q=5**j
    true=set()
    reconstructed=set()
    for (B0,delta),cs in groups.items():
        assert B0==B
        ep=old.unit(B)
        band=trace_band(j,B,delta,cs)
        ns=n_band(j,B,delta,ep,band)
        for C in cs:
            A=(delta**2+C*C)//B
            m=isqrt(A+2*C*q+B*q*q)
            if m*m==A+2*C*q+B*q*q:
                true.add((delta,C,m))
        rows=literal_seeds(B,delta,ep)
        for n in ns:
            l,h=integer_band(j,delta,ep,n,band)
            # Independent exact exponent for this bounded oracle only.
            p,r=1,0
            for _ in range(n):
                p,r=p*ep[0]+B*r*ep[1],p*ep[1]+r*ep[0]
            for x,y in rows:
                if l<=x<=h:
                    X,Y=x*p+B*y*r,x*r+y*p
                    if X-B*q in cs:
                        reconstructed.add((delta,X-B*q,Y))
    assert reconstructed==true
    return sorted(true)

if __name__=='__main__':
    def expect(name, result, G, C, literal=False):
        wanted=dict(groups=G,indices=G,integer_x=0,max_width=1,signed=C)
        if literal:
            wanted['seed_hits']=0
        assert result==wanted,(name,result)
        print(name,result,flush=True)

    expect('small',scan(old.groups100()),954,2312)
    expect('large',scan(old.groups661(512)),2519,3307)
    B,delta=661,7590
    cs=(-15306,-11134,103,558,13984)
    band=trace_band(J,B,delta,cs)
    ns=list(n_band(J,B,delta,old.E,band))
    assert ns==[1453471151205]
    assert integer_band(J,delta,old.E,ns[0],band)==(-91038935855,-91038935856)
    a,b=ratio(J,old.E[0],ns[0])
    def f(x):
        return (x-delta**2/x)/2
    assert -91038935855688 < 1000*f(band[0]/b)
    assert 1000*f(band[1]/a) < -91038935855687
    print('old native depth-eight edge: bounded between consecutive integer seed coordinates')
    for t,raw0,G,C,squares in ((10,3978,351,3959,117),
                               (14,3980,479,3970,94),
                               (16,3980,543,3976,90)):
        g,raw=transfer_groups(t)
        assert raw==raw0
        expect('B='+str(t*t+1),scan(g,literal_seeds),G,C,True)
        actual=finite_oracle(t,1,g)
        assert len(actual)==squares
        if t==10:
            assert (46,-258,25) in actual and (9,11,51) not in actual
            assert 24**2+7**2==25**2
            assert 51**2 < 51**2+6**2 < 52**2
        print('q=5 full square count',squares,flush=True)
