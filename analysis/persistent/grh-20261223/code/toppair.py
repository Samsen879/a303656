"""From here: python3 -I -B -S code/toppair.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from capped import panels,fibre,invI
from selector import line

ct=Counter()

def face(A,B,x,y):
    if x<y:return face(B,A,y,x)
    c=(A&B).bit_count()
    return y*(B.bit_count()-c)*(x*A.bit_count()-y*c)

def check_sets():
    # Top universe has four equally likely atoms. Integer weights represent thirds.
    bits=(1,2,4,8)
    for A,B,x,y in product(range(16),range(16),range(1,4),range(1,4)):
        def f(A,x,t):
            return x if A&t else 0
        direct=sum(max(0,f(A,x,s)*f(B,y,t)-max(f(A,x,s)*f(A,x,t),
            f(B,y,s)*f(B,y,t))) for s in bits for t in bits)
        c=(A&B).bit_count()
        assert direct==face(A,B,x,y)
        norm=sum(max(f(A,x,s),f(B,y,s)) for s in bits)
        assert norm**2==(x*A.bit_count())**2+(y*B.bit_count())**2-(min(x,y)*c)**2+2*direct
        ct['two']+=1
    for A,B,C in product(range(16),repeat=3):
        for x,y,z in product(range(1,4),repeat=3):
            d=(x*A.bit_count())**2+(y*B.bit_count())**2+(z*C.bit_count())**2
            loss=sorted(((min(x,y)*(A&B).bit_count())**2,(min(x,z)*(A&C).bit_count())**2,
                         (min(y,z)*(B&C).bit_count())**2))
            u=d-sum(loss[1:])+2*(face(A,B,x,y)+face(A,C,x,z)+face(B,C,y,z))
            v=sum(max(x if A&t else 0,y if B&t else 0,z if C&t else 0) for t in bits)
            assert v*v<=u
            ct['tree']+=1
            ct['strict']+=int(v*v<u)

@lru_cache(None)
def lift(p,o,k,Q):
    points,D,r,_,_=fibre(p,o,k)
    N=D//r
    assert Q%N==0
    d=defaultdict(int)
    for x,y in points:
        for a in range(x%N,Q,N):
            for b in range(y%N,Q,N):d[x%r,y%r]|=1<<(a*Q+b)
    assert sum(A.bit_count() for A in d.values())*N*N==len(points)*Q*Q
    assert all(A.bit_count()*N<=Q*Q for A in d.values())
    return d

@lru_cache(None)
def hist(p,o,k,e):
    points,D,r,_,_=fibre(p,o,k)
    return Counter((x%e,y%e) for x,y in points)

def actual(p,t,o,k,n):
    P,D,r,_,_=fibre(p,o,k);T,H,s,_,_=fibre(t,o,n)
    a=D//r;b=H//s;Q=max(a,b);e=gcd(r,s);R=lcm(r,s)
    A=lift(p,o,k,Q);B=lift(t,o,n,Q)
    v=hist(p,o,k,e);u=hist(t,o,n,e)
    summ=0;top=Counter()
    for x in range(R):
        for y in range(R):
            X=A.get((x%r,y%r),0);Y=B.get((x%s,y%s),0)
            summ+=X.bit_count()*Y.bit_count()
            if X and Y:top[X,Y]+=1
    avg=F(summ,Q**4*R**2)
    assert avg==F(sum(c*v[z] for z,c in u.items())*e*e,D**2*H**2)
    ct['crt']+=1
    if k or n or not P or not T or p==t:return
    c=len(line(p,e)&line(t,e))
    h=len(line(p,min(a,b))&line(t,min(a,b)))
    assert avg==F(c,D*H)
    assert all((X&Y).bit_count()*a*b==h*Q**2 for X,Y in top)
    assert sum(top.values())*r*s==c*R*R
    ct['zeros']+=1
    for i,j in product(range(1,4),repeat=2):
        u,v=sorted(((i,a),(j,b)),reverse=True)
        (w,L),(z,M)=u,v
        cross=F(sum(f*face(X,Y,i,j) for (X,Y),f in top.items()),Q**4*R**2)
        assert cross==avg*z*w*(1-F(h,L))*(1-F(z*h,w*M))
        loss=F(sum(f*(min(i,j)*(X&Y).bit_count())**2 for (X,Y),f in top.items()),Q**4*R**2)
        child=F(i*i,r*a*a)-loss
        assert child==F(i*i,r*a*a)-F(min(i,j)**2*c*h*h,r*s*a*a*b*b)>=0
        assert child/invI(R)>=child
        ct['weights']+=1

if __name__=='__main__':
    check_sets()
    for qs in panels.values():
        for p,t in product(qs,repeat=2):
            for o in product((0,1),repeat=2):
                for k,n in product(range(4),repeat=2):
                    if p!=t or n==k:actual(p,t,o,k,n)
    print(dict(ct))
    assert ct['zeros']>0 and ct['tree']==110592
