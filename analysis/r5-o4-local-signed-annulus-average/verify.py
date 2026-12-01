from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

H,L=215444,300000
P=range(2,isqrt(10**8+24)+1)
P=[p for p in P if all(p%d for d in range(2,isqrt(p)+1))]
@lru_cache(None)
def h(n):
    w=F(1)
    for p in P:
        if p*p>n: break
        e=0
        while n%p==0: n//=p; e+=1
        if p%4==3 and e%2: return F(0)
        if p%4==1 and e:
            w*=e+1
            if p<=5: w*=F(p-2,2*p-1)
    if n>1:
        if n%4==3: return F(0)
        if n%4==1:
            w*=2
            if n<=5: w*=F(n-2,2*n-1)
    return w

# Integrated beta(2,2) density; only a finite endpoint identity is tested.
def cdf(t):
    if t<=0:return F(0)
    if t>=1:return F(1)
    return 3*t*t-2*t*t*t

def test(alpha,a):
    b=a+L
    rows={}
    for m in range(a+1+(alpha-a-1)%216,b+H+1,216):
        U=h(m)*h(m+24)
        V=[sum(h((m+s)//p)*h(m+24-s) for s in (0,24) if (m+s)%p==0)-2*U/F(p+1) for p in (13,17)]
        rows[m]=(U,*V)
    direct=[F(0)]*3
    sweep=[F(0)]*3
    active=[F(0)]*3
    events={a:[F(0)]*3,b:[F(0)]*3}
    for m,w in rows.items():
        begin,stop=m-H,m
        coeff=cdf(F(stop-a,L))-cdf(F(begin-a,L))
        for i,v in enumerate(w):
            direct[i]+=v*coeff
        for z,sgn in ((max(begin,a),1),(min(stop,b),-1)):
            if a<=z<=b:
                q=events.setdefault(z,[F(0)]*3)
                for i,v in enumerate(w):q[i]+=sgn*v
    xs=sorted(events)
    for n,x in enumerate(xs[:-1]):
        end=xs[n+1]; mass=cdf(F(end-a,L))-cdf(F(x-a,L))
        for k,val in enumerate(events[x]):
            active[k]+=val
            sweep[k]+=active[k]*mass
    assert direct==sweep and direct[0]>0
    signs=tuple((1 if x>0 else -1 if x<0 else 0) for x in direct[1:])
    assert signs==({73:(1,1),181:(-1,1)}[alpha])
    print(alpha, signs)
for alpha,a in ((73,97406569),(181,94989637)):test(alpha,a)
