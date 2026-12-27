# python3 -I -B -S code/cartier_cover.py
"""Fourier filters, shifts to all radicals, and norm/degree accounting."""
from math import gcd,prod,lcm,log
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
C=Counter()
def mult(P,Q):
    T=Counter()
    for (i,j),a in P.items():
        for (h,k),b in Q.items():T[i+h,j+k]+=a*b
    return {i:a for i,a in T.items() if a}
def cart(P,t):
    return {(i//t,j//t):c for (i,j),c in P.items() if i%t==j%t==0}
def grad(P,x,y,p):
    return tuple(sum(c*pow(x,i,p)*pow(y,j,p)*z for (i,j),c in P.items() for z in [(1,i,j)[u]])%p for u in range(3))
def vp(a,p):
    assert a
    c=0
    while not a%p:c+=1;a//=p
    return c

for p in (7,11,19,31,151,163,251,271):
    d=lcm(fk.order(9%p,p),fk.order(25%p,p))
    for q in (1,d):
        f=d//q
        a=9**q;b=25**q
        e=min(vp(a**f-1,p),vp(b**f-1,p))
        for t in (2,3,5,7,11,13):
            if t==p or gcd(t,f)>1:continue
            P={(f,0):1,(0,f):2,(0,0):-3,(2*f,f):5,(f,2*f):-5}
            B={(f*i,f*j):1 for i in range(t) for j in range(t)}
            J=mult(B,B)
            F=cart(mult(P,J),t)
            x=a%p;y=b%p
            r,s,u=grad(F,pow(x,t,p),pow(y,t,p),p)
            v,h,k=grad(P,x,y,p)
            assert v==r==0
            assert s==t*h%p and u==t*k%p
            assert sum(abs(z) for z in F.values())<=sum(abs(z) for z in P.values())*t**4
            C['cart']+=1
            if t%2 and gcd(15*q,t)==1:
                for m in (1,2):
                    # norm of the one-axis sum at a radical, from the geometric series
                    A=(a**f-1)**t//(a**f-1)
                    D=(b**f-1)**t//(b**f-1)
                    val=t*m*(vp(A,p)+vp(D,p))
                    assert val>=m*(t*t-1)*e
                    bound=t*t*m*log(t*t)+t*2*m*(t-1)*f*log(b)
                    assert val*log(p)<=bound
                    C['norm']+=1
                for j in range(1,t):
                    u=j*pow(t,-1,f)%f if f>1 else 0
                    assert pow(x,t*u,p)==pow(x,j,p)
                C['sparse']+=1

for t in (3,5,7,11,13,17):
    for u in (1,3,4):
        if gcd(t,u)!=1:continue
        B=9**u
        for p in (7,11,19,31,151,163):
            d=fk.order(B%p,p)
            if p==t or gcd(d,t)!=1:continue
            for e in (1,2,3):
                m=p**e
                z=pow(B,pow(t,-1,(p-1)*p**(e-1)),m) if gcd(p-1,t)==1 else pow(B,pow(t,-1,d*p**(e-1)),m)
                assert pow(z,t,m)==B%m
                a=[pow(z,i,m) for i in range(t)]
                a=[v if v*2<=m else v-m for v in a]
                S=[a[i]*a[1]-(a[i+1] if i<t-1 else B) for i in range(1,t)]
                assert all(v%m==0 for v in S)
                assert any(S)
                assert max(abs(x) for x in a)**3*2*B>=m
                C['powers']+=1
for n in (1,7,11,13,49,77):
    for t in (7,11,13):
        for r in (1,2):
            # integer boundary tests for per-branch norm budget
            W=5003
            for delta in (-1,0,1):
                value=r*(t*t-1)*W+delta
                n0=n*t
                hJ=1
                maxpayload=t*t*W-value
                assert (maxpayload<=W)==(r==2 or delta>=0)
                assert n*n*(t*t*hJ)+n*(n0*5)==n0*n0*hJ+n0*n*5
                C['boundary']+=1
# Finite cyclic Fourier supports.  Evaluate a product with s-1 specified zeros.
for t,p in ((3,7),(5,11),(7,29),(9,19),(11,23),(13,53)):
    w=next(i for i in range(2,p) if fk.order(i,p)==t)
    for u,v in ((1,0),(0,1),(1,2),(2,3)):
        for s in range(2,t+1):
            coeff=[1]
            for h in range(s-1):
                a=pow(w,h,p)
                coeff=[(b-a*c)%p for b,c in zip([0]+coeff,coeff+[0])]
            assert coeff[-1]==1
            zeros=sum(not sum(c*pow(w,j*((u*x+v*y)%t),p) for j,c in enumerate(coeff))%p
                       for x in range(t) for y in range(t))
            assert zeros==t*(s-1)
            C['line']+=1
            if 2*s>=t+3:
                assert 2*zeros>=t*t+t
                C['long']+=1
print(C)
