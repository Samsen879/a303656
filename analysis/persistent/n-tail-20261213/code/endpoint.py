#!/usr/bin/env python3
"""Here: python3 -I -B -S code/endpoint.py"""
from fractions import Fraction as F
from itertools import product,permutations
from math import prod, gcd, isqrt
from decimal import Decimal as D, localcontext
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from log_gap import log_int

def subsets(points):
    return [tuple(a for a,k in zip(points,b) if k)
            for b in product((0,1),repeat=len(points))]

def pairs():
    L=(3,5,7,11,13); N=W=0
    for U in subsets(L):
        if not U: continue
        q=U[-1]; m=prod(U)
        for order in permutations(U):
            z=order[-1]
            delta={p:F(2+((i+1)*p)%4,10) for i,p in enumerate(order)}
            I=prod(1/(1-d) for d in delta.values())
            S=sum(delta.values()); A=sum(delta[p]*p/q for p in U)
            assert I>=1+S and A>=delta[z]*z/q
            rate=I/(4*delta[z]*m*z)
            def parse(seq,base):
                return tuple(prod([base]+[p for p,both in zip(seq[0],seq[1]) if both!=cut])
                             for cut in [1,2])
            for co in product([0,1,2],repeat=len(U)-1):
                r=tuple(p for p in U if p!=z)
                d,e=parse((r,co),z)
                g=gcd(d,e)
                assert d*e==g*m
                for mode in (0,1,2):
                    u=g//z if mode!=1 else g
                    v=g//z if mode!=2 else g
                    C=min(F(u*v,d*e),F(1,d*max(e//u,e//v)),F(1,e*max(d//u,d//v)))
                    if d==e:assert C==F(1,d*z)
                    assert C*I/(4*delta[z])==rate
                    N+=1
            old={}
            for co in product([0,1,2],repeat=len(U)-1):
                d,e=parse((U[:-1],co),q)
                new=tuple(x*(z if x%z else 1) for x in (d,e))
                assert gcd(*new)%z==0 and new[0]*new[1]//gcd(*new)==m
                old[new]=old.get(new,0)+1
                W+=1
            assert max(old.values())==(3 if z!=q else 1)
    print("last prime and split-axis pair checks",N,"maps",W)

def weights():
    total=0
    for L in ((3,5,7),(3,5,7,11,13),(7,11,13,17,19,23)):
        A={p:F(isqrt(p<<72),1<<36)/p for p in L}
        B={p:F(1,p) for p in L}
        U={p:1+A[p]+2*B[p] for p in L}
        Z=prod(U.values())
        v={p:F(p%7+1,7) for p in L}
        # test moments for arbitrary rational substitute for log p
        m=sum(v[p]*(A[p]+B[p])/U[p] for p in L)
        V=sum(v[p]**2*(A[p]+B[p])*(1+B[p])/U[p]**2 for p in L)
        D0=sum(2*v[p]**2*B[p]/U[p] for p in L)
        T=X=Y=C=0
        for co in product([0,1,2,3],repeat=len(L)):
            a=prod((1,A[p],B[p],B[p])[j] for p,j in zip(L,co))
            x=sum(v[p] for p,j in zip(L,co) if j in (1,2))
            y=sum(v[p] for p,j in zip(L,co) if j in (1,3))
            T+=a; X+=a*x; Y+=a*(x-m)**2; C+=a*(x-y)**2
            total+=1
        assert T==Z and X==Z*m and Y==Z*V and C==Z*D0
    for p in (3,5,7,13,19,23,73):
        for i in (F(1),F(4,3),F(2)):
            for sh in (F(1),F(17,16),F(9,8)):
                if sh**8>p:continue
                a=sh**2/p;b=sh/p
                f=1+i*((1+2*b/(1-b))/(1-a)-1)
                assert f<8 and a+2*b<2
                assert f<=1+i*(a+2*b)+36*a*a
                M=[0]*4; N=[0]*4
                for u,v in product(range(12),repeat=2):
                    w=F((i if u+v else 1)*sh**(u+v),p**max(u,v))
                    for k in (1,2,3):
                        M[k]+=w*u**k
                        if max(u,v)>=2:N[k]+=w*u**k
                for k in (1,2,3):
                    assert N[k]<4096*a*a and M[k]<=i*(a+b)+4096*a*a
    print("squarefree configurations",total,"and unbounded local checks PASS")

def saddle(x):
    one=D(1); a=x.ln(); b=2*((x+1).sqrt()-1).ln(); s=b/x
    def w(y):return y.exp()+2*(y/2).exp()
    t=(x-w(s))/s
    sp=(1+1/(x+1).sqrt()-b)/(x*x)
    dt=1/s-sp*(t+s.exp()+(s/2).exp())/s
    G=3*x.ln(); num=D(1)
    for k in range(1,int(5*a)+500):
        num*=b/k
        step=num*(1+2*D(1/2)**k)*(1-x**(-k))/k
        G+=step
        if k>2*a and step<G*D('1e-55'):break
    assert x**2/(2*a)<t<x**2*2/a and x/a<dt<4*x/a
    assert a*a/(8*x**3)<-sp/dt<a*a/x**3
    assert G<x/10 and G<6*x/a
    return a,b,s,t,x+s*t-G,G

def scales():
    with localcontext() as ctx:
        ctx.prec=70
        for k in [2048,4096,8192,16384]:
            x=D(2)**k
            a,b,s,t,f,G=saddle(x)
            for gamma in range(3):
                logR=a.ln()/2-2*a-gamma*a.ln().ln()
                c=(f+logR)**2/(2*t)-t.ln()-t.ln().ln()
                assert abs(c+2+D(2).ln()-a.ln()/(2*a))<3/a
                assert c>-2-D(2).ln()
            for j in (D(1)/2,D('0.9'),D('1.1'),D(2)):
                t1,f1=saddle(j*x)[3:5]
                diff=f+s*(t1-t)-f1
                assert (t1-t)**2*a**2/(256*x**3)<diff<16*(t1-t)**2*a**2/x**3
            print("x=2^",k,"Lambda*a/x, T*a/x^2, f/x",
                  *(str(round(v,18)) for v in (G*a/x,t*a/x**2,f/x)))
        for A in (1024,2048,10**4,10**5):
            # all large-scale comparisons here follow by monotonic ratios
            assert (1<< (A//2))>10**40*A**12
        assert log_int(2,32)[0]*2048>1400
        assert 20*sum((F(1,2)**j)*j**4 for j in range(2,300))<4096
        assert 4*sum(F(j,2**j) for j in range(2,60))<10
    print("elementary comparisons PASS")

if __name__=='__main__':
    pairs()
    weights()
    scales()
