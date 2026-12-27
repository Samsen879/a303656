# python3 -I -B -S code/witt_probes.py
"""Exact Hilbert circuits, logarithmic derivatives, and lifted monomial tests."""
from math import comb,prod,gcd
from random import Random
from collections import Counter
from itertools import product,combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from centered_products import indices
from jet_weights import piv,annihilator
C=Counter()
def rank(H,p):return len(piv(H,p))
def rows(S,m,p):return [[pow(x,i,p)*pow(y,j,p)%p for x,y in S] for i,j in indices(m)]

def circuits():
    g=Random(65121)
    for p in (13,17,23,29,31,43):
        for t in range(1,5):
            sets=[[(x,(2*x+3)%p) for x in range(p)],
                  [(x,pow(x,d,p)) for d in [2,3,4] for x in range(1,p)],
                  g.sample(list(product(range(p),repeat=2)),65)]
            for S in sets:
                S=list(dict.fromkeys(S));v=next(annihilator(rows(S,2*t,p),len(S),p),None)
                if v is None:continue
                S=[q for q,w in zip(S,v) if w];s=len(S)
                h=[0]+[rank(rows(S,i,p),p) for i in range(2*t+2)]
                a=[w-z for z,w in zip(h,h[1:])]
                assert h[-2:]==[s-1,s] and s>=2*t+2
                assert all(h[i+1]+h[2*t-i+1]<=s for i in range(2*t+1))
                d=next(i for i,v in enumerate(a) if v<i+1)
                assert a[:d]==list(range(1,d+1))
                assert all(a[j-1]>=a[j] for j in range(d,len(a)))
                if d<=t:
                    assert 2*a[t]>=d and 2*h[t+1]>=d*t
                    C['short curve circuits']+=1
                else:assert h[t+1]==(t+1)*(t+2)//2
                C['minimal circuits']+=1

def mul(A,B,p,n):
    R=[0]*min(n,len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j in range(min(len(B),n-i)):R[i+j]+=x*B[j]
    return [v%p for v in R]
def power(A,e,p,n):
    R=[1]
    while e:
        if e%2:R=mul(A,R,p,n)
        A=mul(A,A,p,n);e//=2
    return R
def ev(F,x,p):return sum(a*pow(x,i,p) for i,a in enumerate(F))%p
def jet(F,x,p,n):
    R=[0]*n
    for c in reversed(F):
        R=[(x*R[0]+c)%p]+[(x*u+v)%p for u,v in zip(R[1:],R)]
    return R
def jrank(flist,p,n,x):
    A=[jet(f,x,p,n) for f in flist]
    return rank(A,p)
def nonzero(P,p,n):
    # P is a list of n polynomials on the X-line.
    return any(jrank(P,p,n,x)==n for x in range(1,min(18,p)))

def witt():
    for p in (17,31,43,101,167,257):
        q=p*p
        for f in ([1,-1],[1,1,1],[2,0,1],[1,2,3,1]):
            # C=Y-f(X), C-hat uses the indicated integer coefficients.
            m=p*(len(f)-1)+1
            W=power(f,p,q,m)
            for i,c in enumerate(f):W[i*p]-=c
            assert not any(w%p for w in W)
            T=[w//p%p for w in W];T1=[k*w%p for k,w in enumerate(T) if k]
            d=[k*w for k,w in enumerate(f) if k]
            for x in range(1,p):
                y=ev(f,x,p)
                if not y:continue
                X,Y=pow(x,p,q),pow(y,p,q)
                z=(Y-ev(f,X,q))%q
                assert not z%p and z//p==ev(T,x,p)
                u=-x*ev(d,x,p);v=y
                assert (x*y*ev(T1,x,p)-pow(u,p,p)*v+pow(v,p,p)*u)%p==0
                C['Teich lifts']+=1
            # Check the derivative before specializing to F_p points.
            left=mul([0]+f,T1,p,m+len(f))
            A=[0]+[-v for v in d]
            def frob(u):return [u[i//p] if not i%p else 0 for i in range((len(u)-1)*p+1)]
            right=mul(frob(A),f,p,len(left));other=mul(frob(f),A,p,len(left))
            assert left==[(a-b)%p for a,b in zip(right,other)] and any(left)
            C['delta identities']+=1
            for a,b in [(2,2),(3,2),(4,3)]:
                P=[[0]*i+power(T,j,p,m*b) for i in range(a) for j in range(b)]
                if nonzero(P,p,a*b):C['independent Witt blocks']+=1
                else:C['small characteristic exceptions']+=1
            # Exponents differing by p act by constants on Hasse jets of order <p.
            n=min(p,24)
            for e in (3,5,15,45):
                for i,j in ((1,0),(0,1),(2,1)):
                    for x in (2,3):
                        if not ev(f,x,p):continue
                        a,b=e*i,e*j
                        def h(r,s):
                            return mul(power([x,1],r,p,n),power(jet(f,x,p,n),s,p,n),p,n)
                        u,v=h(a,b),h(a%p,b%p)
                        u.extend([0]*(n-len(u)));v.extend([0]*(n-len(v)))
                        assert all((r*v[0]-s*u[0])%p==0 for r,s in zip(u,v))
                        C['reduced exponents']+=1

def layers():
    for p in (31,41,61,101):
        for t in range(1,4):
            m=3*t+3;q=p**m
            # Two components and an off-curve contaminant. C=Y-X, with lift
            # Y-X+pX^2. All roots lifted through the full precision.
            S=[(pow(x,p**(m-1),q),s) for x in range(1,p) for s in [1,-1]]
            Q=[(x,s*x%q,x) for x,s in S]+[(1,2,p**(2*t))]
            r=4*t+2
            assert r+1<p-1
            G=lambda x,y:(y+x)*(y-x+p*x*x)
            assert all(sum(w*pow(x,i,q)*pow(y,j,q) for x,y,w in Q)%p**(2*t)==0
                       for i,j in indices(r))
            for b in range(2*t+1):
                assert all(w*G(x,y)**b%p**b==0 for x,y,w in Q)
                C['division steps']+=1
            for b in range(2*t):
                V=[w*(y+x)**(2*t)*(y-x+p*x*x)**b//p**b for x,y,w in Q]
                assert all((u-(w*(y+x)**(2*t)*pow(x,2*b) if y==x else 0))%p==0
                           for u,(x,y,w) in zip(V,Q))
                assert all(sum(v*pow(x,i,p) for v,(x,y,w) in zip(V,Q))%p==0 for i in range(2*t-b+1))
                C['masked coordinates']+=1
            # Equality at the last layer may leak if the off-curve valuation is only 2t.
            assert Q[-1][2]*G(1,2)**(2*t)%(p**(2*t+1))!=0
            C['strict gaps']+=1
def shifts():
    # Ordinary blocks on the line Y=X+q; start from D=15,25,45,
    # the check with exponents reduced modulo p is in witt().
    for p in (257,769,1009):
        for D in (15,25,45):
            for a,b,q in product((2,3,5),(2,3),(1,4)):
                if (D*(b-1)+a)*2>=p:continue
                A=[]
                for i,j,k in product(range(b),range(b),range(a)):
                    pol=[0]*(2*D*b+a)
                    for t in range(D*j+1):
                        pol[i*D+k+t]=comb(D*j,t)*pow(q,D*j-t,p)%p
                    A.append(pol)
                assert rank(A,p)==len(A)
                C['ordinary blocks']+=1
    # Two-dimensional support. Degree ratios can agree at two different
    # powers, so a single degree comparison would not justify iteration.
    for a,b in product(range(1,8),repeat=2):
        d=max(a,b)
        for s,t in combinations(range(1,9),2):
            def deg(e):return e*d//(gcd(e,a)*gcd(e,b))
            if gcd(a,b)>1:continue
            assert all(e*d%(gcd(e,a)*gcd(e,b))==0 for e in (s,t))
            assert any(deg(s**j)!=deg(t**j) for j in range(1,100))
            C['power comparisons']+=1
            C['one step inconclusive']+=int(deg(s)==deg(t))

def sizes():
    # Exponent accounting proof, coarse common scale D >= H^(10^7), H>=2^100.
    for H in (2**100,2**120,2**233):
        u=H**3;B=H**15;A=2*B**2
        for c in (1,H,H*H,u):
            h=B**2//(4*c)
            assert h*c*(A+c+c*h+1)<A*B**2
            assert B*B*(A+c+c*B*B)<H**65
            assert (32*c*u*B)*H**4<h
            C['ordinary dimensions']+=1
            B1=H**2000;A1=B1**2
            for f in (1,H**130,3*H**231):
                h=B1**2//(16*c*f)
                assert A1+4*B1+4*c*h+1<2*A1
                assert h*c*f*2*A1<B1**4
                assert H**1064*100*c**3*f*H**32*H**223<B1
                assert 2*c*c*B1**6<H**13000
                C['Witt dimensions']+=1

if __name__=='__main__':
    circuits();witt();layers();shifts();sizes();print(C)
