#!/usr/bin/env python3
"""Here: python3 -I -B -S code/odd_contact.py"""
from math import gcd,lcm,comb,prod
from functools import cache
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from neighbour_mass import phi
from energy import fk

def v2(x):
    if not x:return 10**8
    return (x&-x).bit_length()-1

def alpha(k):
    a=0
    for t in range(k):
        m=1<<(t+4)
        if pow(9,a,m)!=25%m:a+=1<<t
        assert pow(9,a,m)==25%m
    return a

def field(poly):
    n=1<<(poly.bit_length()-1)
    a=[1]
    for i in range(n-1):
        t=a[-1]<<1
        a.append(t^poly if t>=n else t)
    assert a[-1]==1 and set(a)==set(range(1,n))
    return a[:-1]

def contact(support,field):
    m=len(field)
    k=2
    while True:
        a=alpha(k)
        powers=[(i+j*a)%(1<<k) for i,j in support]
        if len(set(powers))==len(powers):break
        k+=1
    @cache
    def get(x,y):
        vec=[field[(i*x+j*y)%m] for i,j in support]
        for z in range(1<<k):
            w=0
            for v,t in zip(vec,powers):
                if z&t==z:w^=v
            if w:return z
        raise AssertionError()
    return get

def transfer():
    c=Counter()
    for h in (11,19,37,67):
        a=field(h);m=len(a)
        f=contact(((0,0),(0,1),(1,0)),a)
        for p in (3,5,7):
            if m%p==0:continue
            for j in (1,2,3):
                z=Counter()
                for x,y in product(range(m),repeat=2):
                    r=m//gcd(m,x,y)
                    H=[f(x*s%m,y*s%m) for s in (p**i for i in range(j+1))]
                    J=min(sum(f(x*s*k%m,y*s*k%m) for s in (p**i for i in range(j)))
                          for k in range(1,r+1) if gcd(k,r)==1)
                    z['J']+=J
                    for i in range(j):
                        z[i]+=min(H[i],H[j])
                    c['points']+=1;c['positive']+=int(J>0)
                assert z['J']<=sum((j-i)*z[i] for i in range(j))
                assert all(z[i]<=p**(i+j) for i in range(j))
                c['chains']+=1
        for u,v in ((1,-1),(1,1),(3,-1),(1,3),(-5,7),(7,-3)):
            t=contact(((u,v),(0,0)),a)
            w=1<<v2(u+v*alpha(40))
            for x,y in product(range(m),repeat=2):
                assert t(x,y)==(w if (u*x+v*y)%m==0 else 0)
                c['binomial']+=1
    print(c)

def mul(A,B):
    C=Counter()
    for (i,j),a in A.items():
        for (u,v),b in B.items():C[i+u,j+v]+=a*b
    return {k:a for k,a in C.items() if a}

def tree():
    c=Counter()
    def example(groups):
        # P(x,Z)=prod_i(prod_{a in L_i}(x-8a)+2^e_i Phi_{q_i}(Z)).
        F={(0,0):1};roots=[]
        for q,e,L in groups:
            G={(0,0):1}
            for u in L:G=mul(G,{(1,0):1,(0,0):-8*u})
            for i,v in enumerate(phi(q)):G[0,i]=G.get((0,i),0)+v*(1<<e)
            F=mul(F,G)
            roots.append((len(phi(q))-1,L))
        D=max(j for i,j in F)
        def visit(t,b):
            # x=8(t+2^b z)
            T=Counter();mod=1<<b
            for (i,j),z in F.items():
                for k in range(i+1):T[k,j]+=z*8**i*comb(i,k)*t**(i-k)*mod**k
            s=-min((v2(x),-i) for (i,j),x in T.items())[1]
            count=sum(h*min(s,sum((v-t)%mod==0 for v in L)) for h,L in roots)
            assert count<=4*D*s
            c['balls']+=1;c['positive']+=int(s>0)
            if s:
                assert b<250
                s0=visit(t,b+1);s1=visit(t+mod,b+1)
                assert s0+s1<=s
                c['loss']+=s-s0-s1
                c['splits']+=int(bool(s0*s1))
            return s
        old=c['loss'];s=visit(0,0)
        assert s==c['loss']-old
    for e in (1,9,32,60):
        for r in (1,2,5):
            example([(1,e,[-1,0,1]),(3,e+r,[r,2*r]),(5,2*e+1,[r,4*r,8*r])])
            example([(3,e,[0,1,2,3]),(7,2*e,[2,18]),(9,3*e,[4,8,16])])
    print(c)

def remainder(a,g):
    a=a[:]
    while len(a)>=len(g):
        i=len(a)-len(g)
        if a[-1]:
            s=a[-1]
            for j,b in enumerate(g):a[i+j]-=s*b
        a.pop()
    return a

def choose(k,m):
    return comb(k,m) if k>=0 else (-1)**m*comb(m-k-1,m)

def saturation():
    c=Counter()
    for m,r in ((1,8),(1,9),(2,8),(3,8)):
        u=1<<r
        for J in (128*m,129*m, m*u):
            b=1<<((J//(16*m)).bit_length()-1)
            # x=8i, (U,V)=((1+x)^u,1+x)
            # F=(U-1)^m - remainder of (V^u-1)^m at all J centres
            A=[0]*(m*u+1);C={}
            for l in range(m+1):
                A[l*u]=C[0,l]=comb(m,l)*(-1)**(m-l)
            g=[1]
            for i in range(J):g=[y-(1+8*i)*z for y,z in zip([0]+g,g+[0])]
            R=remainder(A,g)
            assert not any(a%2 for a in R)
            for n,z in enumerate(R):C[n,0]=C.get((n,0),0)-z
            sums=Counter()
            for (n,l),a in C.items():
                for i in range(2*m+1):sums[n,i]+=a*(u*l//b)**i
            v,n0,j=min((v2(y),n,i) for (n,i),y in sums.items())
            assert v<=m*(1+r-v2(b)) and v<10**8
            k=b*(j+1)-1;assert 3*k<J
            vals=Counter()
            for (n,l),a in C.items():
                y=n+u*l-n0
                vals[n]+=a*choose(y-1,b-1)**(j+1)*y**j
            q=v+j*v2(b)
            assert min(map(v2,vals.values()))==q
            assert all(n%b==n0%b for n,y in vals.items() if v2(y)==q)
            assert v2(sum(vals.values()))>q
            c['dense']+=1;c['roots']+=J
            for n in (0,1,2,b-1,b,b+1,120,12345):
                x=n-n0
                if x%b:
                    assert v2(choose(x-1,b-1))>=v2(b)-v2(x)
                else:assert choose(x-1,b-1)%2
                c['filters']+=1
    print(c)

def true_points():
    c=Counter()
    for a,b,k in product((-7,-2,0,1,9),(2,3,5,11),(1,3,5,7,9)):
        X,Y=Q(9)**a,Q(25)**a
        U,V=Q(9)**b,Q(25)**b
        d,e,h=Y-V,U-X,X*V-U*Y
        D=lcm(d.denominator,e.denominator,h.denominator)
        i,j,z=(int(x*D) for x in (d,e,h))
        t=gcd(i,j,z);i//=t;j//=t;z//=t
        assert i%2 and j%2 and not z%2
        assert i*X+j*Y+z==i*U+j*V+z==0
        assert (1<<v2(k*(1-alpha(32))))>=2
        c['curves']+=1;c['roots']+=2*k*k
    print(c)

if __name__=='__main__':
    transfer()
    tree()
    saturation()
    true_points()
