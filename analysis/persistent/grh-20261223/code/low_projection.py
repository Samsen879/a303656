"""Here: python3 -I -B -S code/low_projection.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors

def constants():
    assert F('1.416')**2>F('2.0025') and F('2.0025')*4<9
    for inv,z,r,full,big,d0 in ((100,'.5142','.718','.515','.265',5),
                               (30,'.5472','.74','.72','.72',3),
                               (20,'.571','.756','1','1',9)):
        z=F(z);r=F(r);full=F(full);big=F(big);e=F(1,inv)
        assert F(1,2)+F('1.416')*e<=z<r**2
        assert z+e**2<full
        assert z/3+e*r<big
        assert 25*e*r+z*z/d0<big
        assert max(z*z/d+F('2.0025')*e*e*d for d in range(1,d0,2))<big
        print("L <=",e,"uniform",full,"q|n",big)

def real():
    stats=Counter()
    def run(p,large):
        h,g=fk.periods(p);M=p//2;D=lcm(h,g);n=gcd(h,g);k=D//n
        A=M//max(h,g);B=M//min(h,g);C=M//D
        q=fk.top_prime(p);r=D;m=1
        while r%q==0:r//=q
        while n%(m*q)==0:m*=q
        ell2=F((A*B)**2,M)
        stats['labels']+=1
        assert ell2==F(k*k*C**3,D)
        for i,j in (fk.CLASSES if not large else ((1,0),)):
            U=[pow(3,2*a+i,p) for a in range(h)]
            V=[pow(5,2*b+j,p) for b in range(g)]
            hits={}
            if large:
                left=sorted((x,a) for a,x in enumerate(U))
                right=sorted(((1-y)%p,b) for b,y in enumerate(V))
                ix=0;pts=[]
                for z,b in right:
                    while ix<h and left[ix][0]<z:ix+=1
                    if ix<h and left[ix][0]==z:pts.append((left[ix][1],b))
                hits[1]=pts
            else:
                for a,x in enumerate(U):
                    for b,y in enumerate(V):
                        z=(x+y)%p
                        if z:hits.setdefault(z,[]).append((a,b))
            for z,pts in hits.items():
                if not pts:continue
                E=len(pts);Z=F(C*E,n)
                assert max(0,Z-F(1,2))**2<=ell2*F(p,M)
                for d in divisors(r):
                    a=gcd(h,d);b=gcd(g,d);v=gcd(n,d)
                    W=F(C*C*v*sum(t*t for t in Counter((x%a,y%b) for x,y in pts).values()),n*n)
                    R=W-Z**2/d
                    assert 0<=R<=F(p,M)*ell2*v
                    assert W<=C*Z*v/n+F(C*C*k,d)
                    assert max(0,W-2*C*Z*v/n-4*Z/d)**2<=400*ell2*Z*v/d
                    stats['projections']+=1
                    if (F(v,n)*C)**2*Z>=ell2:
                        z1=W-C*Z/m
                        assert W**2<=4*ell2*Z or (z1<=m*ell2/C and max(0,z1)**2<=ell2*Z)
                        stats['ratio']+=1
                    else:
                        assert R**2<=625*ell2*Z
                        stats['coset']+=1
                    for cut,c1,c2 in ((100,515,265),(30,720,720),(20,1000,1000)):
                        if ell2*cut**2<=1:
                            assert W<F((c1 if m==1 else c2)*C,1000)
                            stats[str(cut)]+=1
    for p in fk.inert_primes(11,140):run(p,False)
    n=0
    for p in fk.inert_primes(20001,65000):
        h,g=fk.periods(p)
        q=fk.top_prime(p)
        if h!=g or q>60 or not ((p//2)%(q*q)):continue
        run(p,True);n+=1
        if n==12:break
    assert n==12
    for p in (20023,20107,20323,20747,20899,20939,21727,22067,22279,22447,22679):
        if fk.is_prime(p) and fk.top_prime(p)>60:run(p,True)
    assert stats['ratio'] and stats['coset']
    print("ordered congruence tests",sorted(stats.items()))
if __name__=='__main__':constants();real()
