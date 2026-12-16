#!/usr/bin/env python3
"""Here: python3 -I -B -S code/two_motions.py"""
from collections import Counter
from itertools import product
from math import comb,prod
from random import Random

def ring(p,A,B):
    def mul(x,y):
        z={}
        for (a,b),s in x.items():
            for (c,d),t in y.items():
                e=(a+c,b+d)
                if e[0]<A and e[1]<B:z[e]=(z.get(e,0)+s*t)%p
        return {k:u for k,u in z.items() if u}
    return mul

def pw(mul,x,n):
    y={(0,0):1}
    while n:
        if n%2:y=mul(x,y)
        n//=2
        if n:x=mul(x,x)
    return y

def plus(p,x,y,t=1):
    z=x.copy()
    for a,b in y.items():z[a]=(z.get(a,0)+t*b)%p
    return {a:b for a,b in z.items() if b}

def scale(p,x,c):return {a:b*c%p for a,b in x.items() if b*c%p}

def lift(p,z,A,B,sign=1):
    # ((t+v)/(1+u*t))-t, t=z+1/z. z' = z (1+w).
    t=(z+pow(z,-1,p))%p
    d={(i,0):t*pow(-sign*t,i,p)%p for i in range(1,A)}
    if B>1:d.update({(i,1):sign*pow(-sign*t,i,p)%p for i in range(A)})
    h=pow(z*z-1,-1,p);w={}
    for i in range(A):
        for j in range(B):
            if not (i or j):continue
            s=z*d.get((i,j),0)
            for (a,b),u in w.items():
                sd=(i-a,j-b)
                s+=u*(z*d.get(sd,0)-z*z*w.get(sd,0))
            if s%p:w[i,j]=s*h%p
    v={(0,0):1,**w}
    m=ring(p,A,B)
    assert plus(p,scale(p,w,z*z-1),scale(p,m(w,w),z*z))==scale(p,m(d,v),z)
    return v

def rank(p,columns):
    E={}
    for col in columns:
        z=col.copy()
        for i,c in E.items():
            if i in z:z=plus(p,z,c,-z[i])
        if z:
            i=min(z)
            E[i]=scale(p,z,pow(z[i],-1,p))
    return len(E)

def vecs(p,V,f,b,A,B):
    m=ring(p,A,B);cols=[{(0,0):1}]
    for v in V:
        r=[pw(m,v,f*j) for j in range(b)]
        cols=[m(t,x) for t in cols for x in r]
    return cols

def jets():
    rng=Random(761);c=Counter()
    for p,f in ((1009,7),(3001,15),(65537,11),(1000003,29),(1000003,229)):
        for b,g in ((2,1),(2,2),(2,3),(3,1),(3,2),(4,1)):
            if p<=2**g*f*g*b:continue
            M=b**g
            for _ in range(2):
                z=rng.sample(range(2,p-1),2*g)
                x=[(a+pow(a,-1,p))%p for a in z]
                if not all((i-j)%p not in (0,4,p-4) for k,i in enumerate(x) for j in x[:k]):continue
                U=[{(i,0):pow(-a,i,p) for i in range(M)} for a in z[:g]]
                # Inverse of 1+z_i*u
                V=[lift(p,a,1,M) for a in z[g:]]
                for T,A,B in ((U,M,1),(V,1,M)):
                    r=rank(p,vecs(p,T,f,b,A,B))
                    assert r<=M
                    c['univariate full']+=r==M
                W=[lift(p,a,M,M) for a in z]
                r=rank(p,vecs(p,W,f,b,M,M))
                c['bivariate']+=1;c['bivariate full']+=r==M*M
                c['columns']+=M*M
    print(c)

def extract(p,q,H,r):
    # Semilinear T, on powers of a single variable, directly by coefficient extraction
    A=q*(r-1)+1
    for sign in (-1,1):
        for z in H:
            v=lift(p,z,A,A,sign)
            m=ring(p,A,A);t=ring(p,r,r)
            v0=lift(p,pow(z,q,p),r,r,sign)
            def T(V):
                return {(a//q,b//q):x for (a,b),x in V.items() if not (a%q or b%q)}
            for a,b in ((1,1),(2,3),(3,2),(0,7)):
                assert T(pw(m,v,a+b*q))==t(T(pw(m,v,a)),pw(t,v0,b))
    return 8*len(H)

def inverse(p,A,B):
    # Compose the two motions on a chosen branch, using the inverse trace
    # equation to solve for the final root. Truncation uses a rectangle.
    m=ring(p,A,B); unit={(0,0):1}
    def inv(h):
        c=pow(h[0,0],-1,p)
        u=plus(p,unit,h,-c)
        t=scale(p,unit,c);w=t.copy()
        for i in range(A+B):
            t=m(u,t);w=plus(p,w,t)
        assert m(h,w)==unit
        return w
    C=0
    for z in range(2,min(p-1,6)):
        for sign in (-1,1):
            w=scale(p,lift(p,z,A,B,sign),z)
            r=plus(p,w,inv(w))
            y=m(plus(p,r,{(0,1):1},-sign),
                inv(plus(p,unit,m(r,{(1,0):1}),-sign)))
            assert y==scale(p,unit,z+pow(z,-1,p))
            # Unique branch with constant term z.
            C+=1
    return C

def params():
    c=Counter()
    for g in range(2,501):
        for a in range(1,12):
            delta=1<<a
            f=delta*2**14*g*g*(3**g)
            a=f//3**g
            assert (a+12)**(2*g)*delta<=(delta+1)*a**(2*g)
            assert 16*g*g*3**g*delta*4<f
            c['dimension']+=1
    for p,q in ((5,5),(7,7),(11,11),(5,25)):
        c['extractions']+=extract(p,q,list(range(2,min(p-1,5))),2)
        c['compositions']+=inverse(p,7,8)
    print(c)

if __name__=='__main__':
    jets();params()
