#!/usr/bin/env python3
"""From here: python3 -I -B -S code/matrix_profile.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import divisors
from sharp import charts,projection
from skew import norm,dot,det
from rank_angles import dirs

def transform(A,v):
    return dot(A[0],v),dot(A[1],v)
def pair(x,y):return x[0]-y[0],x[1]-y[1]
def phi(d):return d//3*2 if d%3==0 else d
def totient(d):
    d=phi(d)
    return d//5*4 if d%5==0 else d

def geom():
    trials=0;distinct=0;norms=0
    for u,t,V in product((1,2,3,5,15,45),(1,3,5,9,15,45,75,225,675,3375),
                         (((1,0),(0,1)),((1,-5),(2,-9)),((-3,5),(-5,8)))):
        assert abs(det(*V))==1
        dlt=u*u*t
        out=defaultdict(dict);moves=defaultdict(Counter)
        for a,b in product(range(4),range(4)):
            D=3**a*5**b;g=gcd(D,u);d=D//g;k=gcd(t,d)
            allpts=dirs(D)
            classes=defaultdict(list);N=Counter()
            for z in allpts:
                x,y=transform(V,z)
                l=gcd(x,k)
                assert gcd(u*x,u*t*y,D)==g*l
                e=d//l
                image=(e,projection((x//l,(t*y)//l),e))
                classes[image].append(z)
                N[l]+=1
                out[g,image][d]=F(k,t)
                trials+=1
            for (e,ang),ps in classes.items():
                l=d//e
                assert len({projection(w,d*l//k) for w in ps})==1
                assert len(ps)<=2*g*k//l
            for l in N:assert N[l]<=2*D//l
            if a*b==0:continue
            mu=F(13,37)
            chosen=[p((7+i)%n) for n,p in charts(a,b) for i in range(int(n*mu))]
            # Remove some points via a prefix; rho=1 is a safe bound.
            chosen=[z for z in chosen if z[0]%3 or z[1]%5]
            h=Counter();m=Counter()
            for z in chosen:
                x,y=transform(V,z)
                l=gcd(x,k);e=d//l
                v=e,projection((x//l,(t*y)//l),e)
                h[v]+=1;m[l]+=1
                moves[g][v]+=1
            for (e,ang),size in h.items():
                assert size<=4*(1+mu*g*k/(d//e))
            for l,size in m.items():assert size<=4*(1+mu*D/l)
            cost=sum(F(c*c,totient(e)) for (e,ang),c in h.items())
            assert cost<=8*F(g,D)*(sum(l*c for l,c in m.items())+mu*g*k*len(chosen))
            assert sum(l*c for l,c in m.items())<=8*k+20*mu*D*isqrt(k-1)+20*mu*D
            assert dlt>=g*g*k
            norms+=1
        for (g,key),vals in out.items():
            z=sum(1+isqrt(x.numerator*10**20//x.denominator) for x in vals.values())
            assert z<5*10**10
            if len(vals)>1:distinct+=1
    print('actual orbit images, multiple source orders, norm bounds',trials,distinct,norms)

def fixed_order():
    count=0
    for q in (3,5):
        for b in range(20):
            ns=defaultdict(set)
            for n in range(35):
                for a in range(n+1):
                    for c in (range(n+1) if not a else [0]):
                        # Input valuations a,c truncated at n, min(a,c)=0.
                        j=min(a,b,n)
                        e=n-j;r=min(c+b-j,e)
                        if n>=b:ns[e,r].add(n)
                        count+=1
            assert all(len(t)<=1 for t in ns.values())
            assert sum(1+isqrt(10**20//q**k) for k in range(b+1))<10**10*(237 if q==3 else 181)//100
    print('local valuations',count)

def reduce(v,w):
    # The two columns v,w of supports define the linear forms on a character.
    H=((v[0],w[0]),(v[1],w[1]))
    U=[(1,0),(0,1)]
    for k in range(100):
        a,b=[(dot(v,x),dot(w,x)) for x in U]
        if dot(a,a)>dot(b,b):U.reverse();continue
        if 2*abs(dot(a,b))<=dot(a,a):return U
        j=(2*dot(a,b)+dot(a,a))//(2*dot(a,a))
        U[1]=pair(U[1],(j*U[0][0],j*U[0][1]))
    raise RuntimeError(H)

def width(P):return max(x+y for x,y in P)-min(x for x,y in P)-min(y for x,y in P)
def support():
    tests=0
    for a,b,c in product(range(1,11),range(1,9),range(-3,8)):
        P=[(0,a),(b,0),(c,4),(1-c,a-3),(3,b)]
        diff=set(pair(p,q) for p,q in product(P,repeat=2))
        z,v,w=max((abs(det(v,w)),v,w) for v,w in product(diff,repeat=2))
        if not z:continue
        assert z<=width(P)**2
        U=reduce(v,w)
        assert abs(det(*U))==1
        p=[transform(U,r) for r in diff]
        i=max(x for x,y in p);j=max(y for x,y in p)
        assert i*j<=32*z and width([transform(U,r) for r in P])<=16*z
        for T in [((2,-3),(1,4)),((a,b),(c,a))]:
            if not det(*T):continue
            Q=[transform(T,p) for p in P]
            assert width(Q)**2>=abs(det(*T))*z
            tests+=1
    print('support transforms',tests)

def sylvester(F,G):
    n,m=len(F)-1,len(G)-1
    rows=[]
    for vec,size in [(F,m),(G,n)]:
        for j in range(size):
            rows.append([0]*j+vec+[0]*(size-1-j))
    sig=u=1
    for i in range(n+m):
        h=next(k for k in range(i,n+m) if rows[k][i])
        if i!=h:rows[i],rows[h]=rows[h],rows[i];sig*=-1
        for k in range(i+1,n+m):
            for j in range(i+1,n+m):
                v=rows[k][j]*rows[i][i]-rows[k][i]*rows[i][j]
                assert v%u==0
                rows[k][j]=v//u
        u=rows[i][i]
    return sig*u

def check_res():
    tests=0
    for a,b,m,x in product(range(1,5),range(1,6),range(1,4),(0,2,3,13)):
        def vals(k):
            t=k*b
            u=x**(a*k)+1
            from math import comb
            return [comb(m,i//t)*u**(m-i//t) if i%t==0 else 0 for i in range(t*m+1)]
        R=sylvester(vals(1),vals(2))
        assert R==(2*(x**(2*a)+x**a+1))**(b*m*m)
        tests+=1
    print('repeated roots on one vertical',tests)

if __name__=='__main__':
    assert __debug__
    fixed_order();geom();support();check_res()
