# python3 -I -B -S code/log_segments.py
"""Rational labels, short false relations, precision cost and Hermite interpolation."""
from fractions import Fraction as F
from math import gcd,lcm,comb,prod
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from puncture import vp
A=(9,25);C=Counter()
def mul(x,y):
    return tuple(F(i)*F(j) for i,j in zip(x,y))
def power(x,a):
    return tuple(F(i)**a for i in x)
def val(x):
    return F(vp(x[0],3),2)
def arc(m,Z,h,u):
    assert Z and m>2*h
    left={}
    expected={}
    for z,n in Z.items():
        for b in range(1,u+1):
            if gcd(b,m)>1:continue
            for a in range(b):
                if gcd(a,b)>1:continue
                x=(n+a*pow(b,-1,m))%m
                v=val(z)+F(a,b)
                j=(x-h)%m
                left[j]=v-h
                for k in range(-h,h+1):
                    i=(x+k)%m
                    assert expected.setdefault(i,v+k)==v+k
                    C["anchors"]+=1
    f={};w=max(left);v=left[w]
    for j in range(w,w+m):
        if j%m in left:v=left[j%m]
        f[j%m]=v;v+=1
    assert all(f[i]==v for i,v in expected.items())
    jumps={j for j in range(m) if f[j]-f[(j-1)%m]!=1}
    assert jumps<=set(left)
    assert sum(1-f[j]+f[(j-1)%m] for j in jumps)==m
    C["arcs"]+=1;C["jumps"]+=len(jumps)
def check(p,d,q,h,u,e):
    m=d//q; mod=p**e
    B=power(A,p**(e-1))
    # The normalization log_A B=p^(e-1) is removed by using fractions at A.
    theta={j:power(B,j) for j in range(min(6,d))}
    assert all(pow(i.numerator,d,mod)==1 for i in B)
    U=([(z,j,e) for j,z in theta.items()]+
       [((z[0]+p,z[1]),j,1) for j,z in theta.items()]+
       [((z[0],z[1]+mod),j,e) for j,z in theta.items()])
    for a,(z,n,w) in enumerate(U):
        for y,l,w2 in U[:a]:
            for b,c in ((1,1),(2,1),(3,2),(3,4)):
                if gcd(b*c,m)>1:continue
                for i in range(b):
                    for j in range(c):
                        k=(n+i*pow(b,-1,m)-l-j*pow(c,-1,m))%m
                        if min(k,m-k)>2*h:continue
                        if k>m//2:k-=m
                        s=b*c*k+c*(-i)+b*j
                        assert (b*c*(n-l)-s)%m==0
                        P=power(mul(z,power(y,-1)),q*b*c)
                        Q=power(B,q*s)
                        if P!=Q:
                            assert min(vp(r-t,p) for r,t in zip(P,Q))>=min(w,w2)
                            C["false"]+=1; C["deep"]+=min(w,w2)>1
                        else:
                            assert val(z)-val(y)==val(B)*(k-F(i,b)+F(j,c))
                            C["true"]+=1
for p in fk.primes_upto(2000):
    if p<=5 or p%4!=3:continue
    d=lcm(*fk.periods(p))
    if max(fac(d),default=1)>5 or d>100:continue
    for q in (1,3,5):
        if d%q or d//q<3:continue
        for e in (1,2):
            check(p,d,q,1,4,e);C["groups"]+=1
for b in (1,2,4,7,9):
    for h in (1,2,6,11):
        for m in (3**8,5**5,3**6*5,3*5**5):
            # Include both positive and negative representatives on the same segment.
            arc(m,{power(A,i):i%m for i in range(-3,4)},h,b)
def hermite(z,s,m):
    n=len(z)*m
    X={w:w[0]+s*w[1] for w in z}
    assert len(set(X.values()))==len(z)
    M=[[F(0) if j<a else comb(j,a)*F(x)**(j-a) for j in range(n)]+[val(w) if a==0 else F(0)]
       for w,x in X.items() for a in range(m)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j])
        M[i],M[j]=M[j],M[i]
        M[j]=[u/M[j][j] for u in M[j]]
        for i in range(n):
            if i!=j:M[i]=[u-M[i][j]*v for u,v in zip(M[i],M[j])]
    g=[r[-1] for r in M]; c=lcm(*(v.denominator for v in g))
    for w,x in X.items():
        for k in (0,1,2):
            T=sum(v*(x+7**k)**j for j,v in enumerate(g))
            assert vp(c*(T-val(w)),7)>=m*k
            C["thick"]+=1
for m in range(1,5):
    for n in range(2,6):
        hermite([power(A,i) for i in range(n)],3,m)
from math import log
for k in (10**8,10**9,10**10,10**12):
    r=198*log(2)+126*log(k)
    assert r<.000025*k and 2*log(k)+log(10**6)<r
    assert 30*r<.001*k
print(dict(C))
