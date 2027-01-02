"""Here: python3 -I -B -S code/exacttap.py test
Replay row file: python3 -I -B -S code/exacttap.py price code/receipts/anchor_0_226_256.txt
"""
import sys
from pathlib import Path
from math import prod,ceil
from fractions import Fraction as F
from functools import lru_cache
from resource import getrusage,RUSAGE_SELF
from time import process_time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bycount import R,S,G,top,ratio
from counttap import parse,real,stretch,total,read
from thirdprice import group,weighted
from fineslack import R as e, U, params, coins,p2,over
# State 0: 3|C,3 not dividing d. 1: sign with 3 not dividing Cd.
# 2: 3|d, unrestricted. 3: same as 1, but only sign 10 (or 00 borrowed).
s=(F(19,20),F(19,40),F(19,20),F(19,40))
ratio3=(F(1,27),F(1,18),F(1,9),F(1,9))
eta=(F(2,3),F(1),F(2,3),F(1))
def primes(i):return (3,7,11,13,17) if i==1 else (3,5,7,11,13)
@lru_cache(4)
def slopes(i):
    # R is the product of the first g filtering primes.
    out=[]
    mass=s[i]
    for g in range(6):
        L=0 if g==0 else prod(primes(i)[:g]).bit_length()
        if g:mass*=1-(ratio3[i] if g==1 else F(1,primes(i)[g-1]**3))
        slope=eta[i]*(1<<g)*(3150+41*L)
        out.append((ceil(mass*S),slope.numerator,1000*slope.denominator))
    return out
def direct(i,x,o):
    if o>0:
        # No secondary filters when the simple degree bound is exceeded.
        c=eta[i]
        return ceil(s[i]*S)+top(c.numerator*(3150+27*o)*x,1000*c.denominator)
    return min(m+top(n*x,v) for m,n,v in slopes(i))
@lru_cache(None)
def start(k):
    return tuple(direct(i,p2(-k),max(0,top(-k,e))) for i in range(4))
@lru_cache(120)
def rec(B,H,E):
    assert H>=100 and 1<=E<=42
    m=B*e
    A,V=coins(B)
    x=list(map(list,zip(*(start(k) for k in range(-m,0)))))
    for k in range(U*e+1):
        w=[min(t[-1],a) for t,a in zip(x,start(k))]
        if k>=m-12*e:
            d=H*e+k
            o=top(801*p2(-k,2*e),100)
            g=top(over(E,k)*e,d)
            if k>=m:g=min(g,top(25*p2(m-k),2*B))
            t=m+k
            a=b=c=f=o*S
            z=0
            X,Y,Z,W=x
            for l,v,u in A:
                j=t-l
                a+=v*X[j]; b+=v*Y[j]; c+=v*Z[j]; f+=v*W[j]; z+=u*Z[j]
            if any(r*e<d*S*q for r,q in zip((a,b,c,f),w)):
                for l,v,u in V:
                    if l>k:break
                    j=t-l
                    a+=v*X[j]; b+=v*Y[j]; c+=v*Z[j]; f+=v*W[j]; z+=u*Z[j]
                z0=top(2*z,3)
                for i,r in enumerate((a+z0,b+z,c+z0,f+z)):
                    w[i]=min(w[i],top(r*e,d*S)+g)
        assert 0<w[3]<=w[1] and 0<w[2]<=w[0]
        for l,r in zip(x,w):l.append(r)
    return [t[m:] for t in x]
@lru_cache(38000)
def fixed(a,r,i):
    # a = k - u*R; use the same fractional upper bound as fineprice.
    q,z=divmod(a,R)
    w=ratio(z,r)
    return direct(i,w<<q if q>=0 else top(w,1<<(-q)),max(0,top(a,R)))
def table(B,u,r,H,E):
    assert 36<=u<=116 and 0<=r<G and G*e%R==0
    P=rec(B,H,E)
    T=[[] for _ in P]
    for a in range(-u*R,8*R+1):
        k=(r*e-a*(G*e//R))//G
        for i,x in enumerate(P):
            v=fixed(a,r,i)
            if k>=0:v=min(v,x[k])
            assert not T[i] or T[i][-1]<=v
            T[i].append(v)
    return T
def newtables(l,B,u,r,H,E):
    a,b,c,f=table(B,u,r,H-1,E)
    v=group(l)
    t=[[] for _ in range(6)]
    for k in range(len(c)):
        x=y=z=w=h=g=0
        for j,r0,r1 in v:
            pos=max(0,k-j)
            other=max(0,pos-50)
            x+=a[pos]*r0
            y+=c[pos]*r0
            z+=b[pos]*r1
            w+=min(c[pos],2*b[other])*r1
            h+=f[pos]*r1
            g+=min(c[pos],2*f[other])*r1
        for u0,v0 in zip(t,(x,top(2*y,3),z,w,h,g)):u0.append(v0)
    return ((t[2],t[3]),(t[0],t[1])),((t[4],t[5]),(t[0],t[1]))
def price(j,l,B,pair):
    u,r,H,E=params(j,l,B)
    t,f=newtables(l,B,u,r,H,E)
    x,y=total(B,u,pair,t)
    w,z=total(B,u,(pair[0],{}),f)
    assert w==0 and 0<=z<=y
    return x,y,z
def run(file):
    with Path(file).open() as f:
        for (L,B,a,h,t),pair in parse(f):
            for j in range(a,h):
                l=real(j,L)
                u,r,H,E=params(j,l,B)
                v=stretch(pair,B,j*G-l,t,u)
                yield (L,B,j),price(j,l,B,v)
def check():
    for (j,l,B),_,pair in read(Path(__file__).parent/'receipts/countcover.txt'):
        old,base=weighted(j,l,B,pair)
        x,y,z=price(j,l,B,pair)
        assert 0<x<=old and 0<z<=y<=base
        def up(t):return top(t*10**9,S*S)
        print(j,l,B,'before after sign10 x1e9',up(old+base),up(x+y),up(x+z),
              'gains ppm',10**6*(old+base-x-y)//(old+base),10**6*(old+base-x-z)//(old+base),flush=True)
if __name__=='__main__':
    if sys.argv[1]=='test':check()
    elif sys.argv[1]=='price':
        for file in sys.argv[2:]:
            for key,p in run(file):print('exact',*key,*p,flush=True)
            print('cpu',round(process_time(),2),'RSS',getrusage(RUSAGE_SELF).ru_maxrss,file=sys.stderr)
    else:raise ValueError('mode')
