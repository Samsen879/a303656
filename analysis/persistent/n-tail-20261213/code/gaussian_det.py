# python3 -I -B -S code/gaussian_det.py
"""Weighted interpolation, complex rank via one reduction, local invariant factors."""
from collections import Counter
from itertools import product
from math import isqrt,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tangent_form import slope,val
def rot(w,z):
    r,s=w;a,b=z
    return r*a-s*b,r*b+s*a
from energy import fk

C=Counter()
def columns(A,T,M,L,uv,q):
    x,y=pow(9,L,q),pow(25,L,q)
    U,V=uv
    for i,j in product(range(M),repeat=2):
        a=pow(x,i,q)*pow(y,j,q)%q
        b=pow(x,j,q)*pow(y,-i,q)%q
        z=(i*U+j*V)%q
        base=[pow(a,u,q)*pow(b,v,q)%q for u,v in product(range(T),repeat=2)]
        yield [pow(z,h,q)*c%q for h in range(A) for c in base]

def rank(A,T,uv):
    N=A*T*T;M=isqrt(9*N-1)+1
    p=1000003
    B={}
    for u in columns(A,T,M,1,uv,p):
        for i in range(N):
            if u[i]:
                if i not in B:
                    v=pow(u[i],-1,p)
                    B[i]=[v*x%p for x in u]
                    break
                a=u[i];u=[(x-a*y)%p for x,y in zip(u,B[i])]
        if len(B)==N:break
    return len(B)

def local(A,T,L,p,w,delta):
    N=A*T*T;M=isqrt(2*N-1)+1
    e=min(val(9**L-1,p),val(25**L-1,p))
    assert e>0
    swap,t=slope(9**L,25**L,p,e,delta+2)
    U,V=rot(w, (t,1) if swap else (1,t))
    if U%p:V+=p**delta
    else:U+=p**delta
    q=p**delta
    W=list(columns(A,T,M,L,(U,V),q))
    r,s=w
    sizes=Counter(r*j-s*i for i,j in product(range(T),repeat=2))
    h=0;k=0;total=0
    while h<delta:
        for i in range(k,len(W)):
            u=W[i]
            j=next((l for l,z in enumerate(u) if z%p),None)
            if j is None:continue
            v=pow(u[j],-1,q);u=[x*v%q for x in u]
            W[i],W[k]=W[k],W[i]
            k+=1
            for t in range(k,len(W)):
                y=W[t];a=y[j]
                W[t]=[(x-a*z)%q for x,z in zip(y,u)]
        h+=1
        bound=sum(min(A*m,A+(h-1)//e) for m in sizes.values())
        assert k<=bound,(A,T,p,w,h,e,k,bound)
        C['levels']+=1;C['nonzero']+=bound<N
        C['sharp']+= k==bound<N
        total+=N-k
        q//=p
        W=W[:k]+[[x//p for x in y] for y in W[k:]]
    if T>=8*max(map(abs,w)):
        sigma=A*T//(8*max(map(abs,w)))
        assert 2*total>=N*min(delta,e*sigma)
        C['uniform']+=1
    C['contact']+=1

def count():
    for A,T in product(range(1,221),repeat=2):
        N=A*T*T
        m=isqrt(64*N-1)+1
        assert (m*m-A)**2>A*T*T*(m-1)**2 and m*m>9*T*max(A,T)
        assert m*m>27*N and 3*(m-1)<isqrt(1024*N-1)+1
        R=T//8
        if R:
            s=A*T//(8*R)
            assert 4*R*T*(A+s-1)<=N
        C['sizes']+=1
    for A,T in product(range(1,7),repeat=2):
        d=3*A*T
        b=[1]+[0]*(30*d)
        for w in (1,T,A,A):
            for i in range(w,len(b)):b[i]+=b[i-w]
        for _ in range(3):
            b=[x-y for x,y in zip(b,[0]*d+b)]
        assert b[-1]==27*A*T*T
        C['Hilbert']+=1

def budget():
    # Set a=ceil(2^16*l*k*R^2/(j0*theta)), theta=u/v.
    for l,R,k,(u,v) in product((1,5,777),(1,2,100),(8,13,67),((1,19),(1,1),(219,100))):
        for j0 in (1,R*R,9*R*R):
            a=(2**16*l*k*R*R*v+u*j0-1)//(u*j0)
            A=a*a;N=A*k*k*R*R;M=32*a*k*R
            assert 2*N*N*(2*M)**2<= (2*M)**8
            assert 11*9*R**2*a+22*M*k*R*k<=706*a*k**3*R**2
            assert 32*706*l*k*R*R*v<a*u*j0
            assert 16*(A*k//8)>=A*k and A>=2
            C['budget']+=1

if __name__=='__main__':
    count();budget()
    for A,T in product(range(1,6),range(1,5)):
        for uv in ((1,0),(0,1),(1,1),(1,2),(3,-7),(-5,-13),(10,7)):
            k=rank(A,T,uv)
            if max(map(abs,uv))**2*T*T>A:
                assert k==A*T*T
                C['rank']+=1
            else:C['excluded']+=1
    for p in (7,11,19):
        d=lcm(*fk.periods(p))
        for L in (d,p*d):
            for w in ((1,0),(0,1),(1,1),(2,-1)):
                for A,T in ((3,3),(2,5),(2,8)):
                    local(A,T,L,p,w,8)
    print(dict(C))
