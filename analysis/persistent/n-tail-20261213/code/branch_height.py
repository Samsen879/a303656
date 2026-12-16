# python3 -I -B -S code/branch_height.py
"""Integral weights, finite jet modules, and exact Pluecker tests."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,comb,prod
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from dilation_centres import mul,add
C=Counter()
x={(1,0):1};y={(0,1):1};one={(0,0):1}
def pw(A,n):
    G=one
    for _ in range(n):G=mul(G,A)
    return G

def shift(P,b):
    out={}
    Z=add(y,b)
    for (i,j),v in P.items():
        out=add(out,mul({(i,0):v},pw(Z,j)))
    return out

def scale(P):
    b=lcm(*(v.denominator for v in P.values()))
    return {t:int(b*v) for t,v in P.items() if v}
def tri(d):
    return [(i,k-i) for k in range(d+1) for i in range(k+1)]

def hasse(P,s):
    for u,v in tri(max(sum(z) for z in P)):
        T={(i-u+s*(u+v),j-v):w*comb(i,u)*comb(j,v)
           for (i,j),w in P.items() if i>=u and j>=v and w}
        if T:yield T

def reduce_row(B,T):
    A=scale(T)
    while A:
        k=min(A,key=lambda z:(sum(z),z[1]))
        g=gcd(*A.values()); A={m:t//g for m,t in A.items()}
        if k not in B:break
        b=B[k]; d=A[k]
        A=add({m:t*b[k] for m,t in A.items()},b,-d)
    return (k,A) if A else (None,{})

def span_ideal(polys,h):
    B={}
    for v in polys:
        for i,j in tri(h-min(sum(z) for z in v)):
            k,T=reduce_row(B,mul(v,{(i,j):1},h+1))
            if T:B[k]=T
    return B

def weight(P,a,b):
    v=min(i*a+j*b for i,j in P)
    L=[(i,j) for i,j in P if a*i+b*j==v]
    return v,L

def ideals():
    for s,b in [(2,{(1,0):F(3,2)}),(3,{(1,0):F(5,3),(2,0):-2}),
                (4,{(2,0):F(2,7),(3,0):F(-3,5)})]:
        for l,v in ((1,0),(2,0),(2,1),(3,2)):
            for vertical in (0,1):
                T=add(add(y,b,-1),{(s,0):2})
                Z=add(y,b,-1)
                P=mul(pw(T,l),pw(x if vertical else add(y,x,2),v))
                P=scale(add(P,{(2+s*(l+v),0):3}))
                r=weight(P,1,1)[0]
                H={z:u for z,u in P.items() if sum(z)<=s*r}
                G=shift(H,b)
                R,U=weight(G,1,s)
                q=2*l-r
                assert max(j for i,j in U)==l and q>0 and R<=s*r
                J=list(hasse(H,s))
                assert all(weight(shift(A,b),1,s)[0]>=R for A in J)
                for a,c in product(range(1,7),range(1,21)):
                    mu,L=weight(G,a,c)
                    if c>=s*a:assert mu>=R*a
                    else:
                        if c==a:
                            assert all(j>=l for i,j in L)
                        if c>=a:assert all(l<=j<=r for i,j in L)
                        else:assert all(i<=r-l for i,j in L)
                        assert mu+(r-l)*(s*a-c)<=R*a-q*(s*a-c)
                    C['valuations']+=1
                for a in ((1,2) if R<=7 else (1,)):
                    h=R*a+q*a+3
                    T=[v for v in J if min(sum(z) for z in v)<=h-(a-1)*r]
                    if a==2:T=[mul(V,W,h+1) for i,V in enumerate(T) for W in T[:i+1]]
                    B=span_ideal([V for V in T if V],h)
                    for j in range(q*a+1):
                        w=mul(pw(x,R*a-s*j),pw(Z,j))
                        for delta in range(4):
                            if not reduce_row(B,mul(w,pw(x,delta),h+1))[1]:break
                        else:raise AssertionError((s,b,l,v,a,j))
                        C['need extra X']+=int(delta>0)
                        C['inclusions']+=1
                    C['powers']+=1
                C['ideals']+=1
                C['vertical']+=int(vertical and v>0)

    # The monomials need not be in J, even in low degree.
    for s in range(3,8):
        b={(1,0):2};Z=add(y,b,-1)
        P=mul(pw(Z,2),add(Z,pw(x,s-1),-1))
        R=3*s-1;h=R+3;B=span_ideal(list(hasse(P,s)),h)
        for k in (0,1):
            w=mul(pw(x,R-s*k),pw(Z,k))
            least=next(i for i in range(4) if not reduce_row(B,mul(w,pw(x,i),h+1))[1])
            assert least==((0 if s==3 else 1)+k)
            C['delayed examples']+=int(least>0)

def modrank(rows,p):
    B={}
    for V in rows:
        A={z:c%p for z,c in V.items() if c%p}
        while A:
            k=min(A)
            if k not in B:
                B[k]=A;break
            t=A[k]*pow(B[k][k],-1,p)%p
            A={z:c%p for z,c in add(A,B[k],-t).items() if c%p}
    return len(B)

def minors():
    # Use rational b in primitive coordinates. Normalize with the common denominator.
    for s,b in ((2,[F(7,2)]),(3,[F(3,2),F(-4,5)]),(5,[0,F(17,23),0,F(2,3)]),
                (4,[10**8,-10**12,9**9]),(3,[1,-1])):
        D=lcm(*(w.denominator for w in b))
        B={(i+1,0):int(D*t) for i,t in enumerate(b) if t}
        M=max(D,max(map(abs,B.values())))
        for L in (1,2,3,4,5,8,9,12,16,20):
            K=(3*L+3)//4;S=s*L+2
            rows=[];heights=[]
            for k in range(K,L+1):
                Z=pw(add(y,B,-1),k)
                for t in range(k-K+1):
                    A=mul({(S-s*k+t,0):1},Z)
                    for (i,h) in A:
                        u=i+s*h-S
                        assert u<0 or h-u>=K
                    rows.append({(i,h):v for (i,h),v in A.items() if h<=L-K})
                    heights.append(k)
            u=len(rows)
            assert u==(L-K+1)*(L-K+2)//2 and 32*u>=L*L and 2*(2*K-L)>=L
            for p in (2,3,5,7,11,13,23,101):
                if any(v%p for v in B.values()):
                    assert modrank(rows,p)==u
                    C['residue minors']+=1
                    C['at denominators']+=int(D%p==0)
            G=[[sum(a*W.get((i,h),0)*D**(2*h) for (i,h),a in V.items()) for W in rows]
               for V in rows]
            g=det(G)
            assert g and g*(2**15*s*s)**(2*u*L)*(S+1)**u>=M**(2*u*(2*K-L))
            C['Arch wedges']+=1
    for L in range(1,51):
        K=(3*L+3)//4
        A=[[comb(i,j) for j in range(L-K+1)] for i in range(K,L+1)]
        assert det(A)==1
        C['Pascal']+=1

if __name__=='__main__':
    ideals();minors();print(C)
