"""Here: python3 -I -B -S code/indexholder.py | cmp - code/receipts/indexholder.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from loggrid import up,lnlo,lnhi,T,R,p0
from functools import lru_cache
# H=(I*tau)^3=1*b. Keep the small-prime powers using a formal rational series.
def geom(vec,m,p):
    w=list(vec)
    for i in range(m,len(w)):w[i]+=up(w[i-m],p)
    return w

def small(g,p,m):
    a,b=(64,27) if p<=31 else (8,1)
    h=geom(g,m,p);j=geom(h,m,p);k=geom(j,m,p)
    w=g.copy()
    for i in range(m,len(w)):w[i]+=up((8*a-b)*g[i-m],b*p)
    for t,c,v in [(2,19,h),(3,18,j),(4,6,k)]:
        den=p**t*b;step=t*m
        for i in range(step,len(w)):w[i]+=up(c*a*v[i-step],den)
    return w

limit=1024
@lru_cache(None)
def cubemass(n=limit):
    assert T==4
    N=T*n
    g=[R]+[0]*N
    v=[0]*(N+1)
    err=0
    for p in p0:
        if p>=1<<16:break
        m=(p**T).bit_length()-1
        if p<=127:g=small(g,p,m)
        else:
            v[m]+=up(63*R,p)
            err+=up(156*R,p*p)
    err+=up(156*R,65535)
    assert err<R//4
    v[T*16]+=up(63*R*17,1000)
    for i in range(16*T,N+1):
        v[i]+=up(63*R*(6*i*i-3*i+2),6*i**3)
    h=[R]+[0]*N
    v=[i*x for i,x in enumerate(v)]
    start=next(i for i,x in enumerate(v) if x)
    for j in range(1,N+1):
        h[j]=up(sum(h[j-i]*v[i] for i in range(start,j+1)),j*R)
    for j in range(1,N+1):h[j]+=h[j-1]
    B=[up(sum(g[i]*h[j*T-i] for i in range(j*T+1)),R-err) for j in range(n+1)]
    return B

def constants():
    # Large prime tail and exact local identities
    r=F(1,128)
    assert 8*(19/(1-r)+18*r/(1-r)**2+6*r*r/(1-r)**3)<156
    for p in (3,31,37,127):
        a=F(64,27) if p<=31 else F(8)
        for i in range(2,2049):
            assert (i+1)**3*a-i**3*a==a*(19+18*(i-2)+3*(i-2)*(i-3))
    assert 4*F(3691,10**4)*F(136,100)<F(201,100)
    assert 120*256*lnhi<2**25
    assert F(1,10)*256*lnlo>1
    assert F(102,100)/(1-F(1,2**62))**2<F(1021,1000)
    assert F(21,10)**3*F(201,100)**2*F(1021,1000)<F(338,100)**3
    print("large prime bound and GRH coefficients PASS")

def checks(B):
    # Evaluate H from scratch on all odd n<2^17 and test the
    # masses in 17 dyadic windows and in the associated prefixes.
    Q=1<<17
    T0=1<<60
    h=[1]*(Q//2);b=h.copy()
    for p in p0:
        x=F(64,27) if p<=31 else F(8)
        step=p
        i=1
        while step<Q:
            a=8*x-1 if i==1 else x*(3*i*i+3*i+1)
            for k in range(step,Q,2*step):
                if k%(step*p)==0:continue
                h[k//2]*=x*(i+1)**3
                b[k//2]*=a
            i+=1;step*=p
    conv=[F(0)]*(Q//2)
    pref=[0]*18;win=pref.copy()
    for d in range(1,Q,2):
        v=b[d//2]
        for x in range(d,Q,2*d):conv[x//2]+=v
        j=d.bit_length()
        pref[j]+=ceil(F(v*T0,d))
        win[j]+=ceil(F(h[d//2]*T0,d))
    assert h==conv
    for j in range(1,18):
        assert sum(pref[:j+1])*R<=B[j]*T0
        assert win[j]*R<=B[j]*T0
    print("odd n",len(h),"convolution and 17 windows PASS")
def run():
    constants();B=cubemass();checks(B)
    print('ceil B')
    for j in (64,128,144,160,168,176,192,224,256,320,384,448,512,640,768,896,1024):
        print(j,up(B[j],R))
if __name__=="__main__":run()
