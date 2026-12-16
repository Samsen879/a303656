# python3 -I -B code/phase_norm.py
"""Primitive shells, local cost of stripping X, and two archimedean estimates."""
from math import comb,gcd,prod
from collections import Counter
from functools import cache
from sympy import Poly, symbols
X=symbols("X")
C=Counter()
def mul(a,b):
    t=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):t[i+j]+=x*y
    return t
def divide(a,b):
    a=a[:];q=[0]*(len(a)-len(b)+1)
    assert abs(b[-1])==1
    for k in reversed(range(len(q))):
        z=q[k]=a.pop()*b[-1]
        for j,t in enumerate(b[:-1]):a[k+j]-=z*t
    assert not any(a)
    return q
@cache
def cyclo(n):
    a=[-1]+[0]*(n-1)+[1]
    for i in range(1,n):
        if n%i==0:a=divide(a,cyclo(i))
    return a
def evaluate(a,x):
    z=0
    for t in reversed(a):z=z*x+t
    return z
def val(a,p):
    assert a
    k=0
    while a%p==0:k+=1;a//=p
    return k
# Norm by the integral polynomial resultant, using subresultants.
def resultant(f,g):
    a,b=[Poly.from_list(c[::-1],gens=X,domain='ZZ') for c in (f,g)]
    return abs(int(a.resultant(b)))
def shift1(a):
    return [sum(y*comb(j,i) for j,y in enumerate(a)) for i in range(len(a))]
def mulpow(f,u):
    a=[1]
    for _ in range(u):a=mul(a,f)
    return a
for d in sorted({2**i*3**j*5**k for i in range(2) for j in range(8) for k in range(6)
                 if 30<=2**i*3**j*5**k<=600}):
    E=[d//t for t in [1,2,3,6] if d%t==0]
    n=sum(len(cyclo(e))-1 for e in E)
    assert 45*n>=32*d and 3**n>=2**d
    C['tables']+=1
    for e in E:
        f=cyclo(e);q=len(f)-1
        assert 45*q>=2*d and q>=2 and e>=5
        assert 8*evaluate(f,2)>=2**q and 6*evaluate(f,9)>=5*9**q
        C['shells']+=1
        if d>180:continue
        g=[(-1)**j*comb(d,j)*2**(d-j) for j in range(d+1)]
        g[0]-=1
        w=resultant(f,g)
        assert w>=2**q*evaluate(f,1)**2*evaluate(f,2)**(d-2)
        C['norms']+=1
        l=evaluate(f,1)
        if l!=1:
            assert l in (3,5)
            assert val(w,l)<=q*val(d,l)+2
            C['strip']+=1
            w//=l**val(w,l)
        assert w*(d*2**74)**q>=2**(d*q)
    if d>180:continue
    f=[(-1)**i*comb(d,i) for i in range(d+1)];f[0]-=1
    g=list(map(abs,f))
    H=[1]
    for e in E:
        H=mul(H,[(-1)**i*z for i,z in enumerate(shift1(cyclo(e)))])
    # Membership in I^u is guaranteed by construction. Include minimizers
    # with j in {0,1,...,u} and extra factors X at different depths.
    for u in range(1,4):
        for j in range(u+1):
            F=mul(mulpow(f,j),mulpow(g,u-j))
            for s in range(j):
                F=divide(F,H)
            for s in range(j):F=mul(F,H)
            T0=next(i for i,z in enumerate(F) if z)
            for v in (0,3):
                Fv=[0]*v+F
                T=T0+v
                L=sum(abs(a)*4**i for i,a in enumerate(Fv))
                M=sum(abs(a)*3**i for i,a in enumerate(shift1(Fv)))
                # Test a stronger rational version with exp(50) replaced by 128.
                assert L*(128*d)**u>=4**T*2**(d*u)
                assert M*(128*d)**u>=3**T*2**(d*u)
                C['orders']+=1
print(dict(C))
