#!/usr/bin/env python3
"""Here: python3 -I -B -S code/cosets.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,divisors,fk

def certificate(p,x,y):
    assert x>=y and (p-1)%x==(p-1)%y==0
    c=Counter((pow(a,x,p),pow(1-a,y,p)) for a in range(1,p) if a!=1)
    H=x*y
    assert sum(c.values())==p-2
    assert sum(t*(t-1) for t in c.values())==(x-1)*(y-1)-(gcd(x,y)-1)
    s=mass=sq=0
    poly=0;maxs=0
    for i,t in enumerate(sorted(c.values(),reverse=True),1):
        s+=t;mass+=t;sq+=t*t
        # Even the average of the first i satisfies 1+4K.
        w=s-i
        assert (w**3<=64*H*i*i or p*w<=4*H*i)
        excess=p*sq-2*(p+4*H)*mass
        assert excess<=0 or excess**2<=400*p*p*H*mass
        # y>4K, U>16 both tested without floating point.
        if (i*y**3>64*H and y*p>4*H and H>16**3*i and p*p>16*i*H):
            poly+=1;maxs=i
    return len(c),poly,maxs

def parameters():
    # At x=y=4K, xy/K=16K and U<=K. Intervals t<=U/3,
    # t>(1/3-1/16)U are used in the text.
    c=F(92,100)
    assert c*c/2>F(5,12)
    assert c+F(2,3*16)<1
    assert F(2,3)*(c+F(1,4))<1
    assert c/(F(1,3)-F(1,16))+F(1,16)<4
    assert 4*96<400
    for i in range(1601,160001):
        U=F(i,100)
        t=U//3
        assert t>=5 and F(13,48)*U<t<=U/3
        assert c*c*U*t>2*t*t+t*(t-1)//2
        assert c*U/t+2/U<4+1/U

def project(p):
    h,g=fk.periods(p)
    H=max(h,g);f=min(h,g)
    u=gcd(h,g)
    r=Cell(h,g).r
    n=z0=0
    for a,b in fk.CLASSES:
        hits=Counter()
        pairs=[]
        for i in range(h):
            z=pow(3,a+2*i,p)
            for j in range(g):
                k=(z+pow(5,b+2*j,p))%p
                hits[k]+=1
                pairs.append((i,j,k))
        for d in divisors(r):
            v=gcd(d,u)
            m=gcd(h,d);l=gcd(g,d);x=h//m;y=g//l
            assert m*l==d*v and x*y*d*v==H*f
            cnt=Counter((i%m,j%l,k) for i,j,k in pairs)
            squares=Counter()
            for (i,j,k),w in cnt.items():
                squares[k]+=w*w
            for k,s in squares.items():
                R=F(H*s,f*x*y)
                assert R<=d
                if k==0:
                    assert hits[k]==u and R==F(d*H**2,(H*f//u)**2)
                    z0+=1;continue
                e=p*s-2*(p+4*x*y)*hits[k]
                assert e<=0 or e*e<=400*p*p*x*y*hits[k]
                gap=R-2*F(d*v,f)-8*F(H,p)
                assert gap<=0 or gap**2<=400*F(H*d*v,f*f)
                n+=1
    return n,z0

def panel():
    from batch import histories
    from energy import inflation,multiplier
    from math import lcm
    runs=0
    for group in ((7,19,163,487,1459),(11,31,151,251,751),(43,71,211,491,1471),
                  (23,67,331,727,3631),(23,67,331,463,727,2311),(79,131,547,911,2731),(223,2591)):
        cells={p:Cell(*fk.periods(p)) for p in group}
        r=lcm(*(a.r for a in cells.values()))
        q=cells[group[0]].ell
        V=histories(r)
        for c in fk.CLASSES:
            for mode in range(3):
                G=Counter();T=Counter();total=0
                for p,a in cells.items():
                    assert q==a.ell
                    z=0 if mode==0 or (mode==2 and p%3==1) else (3**c[0]+5**c[1])%p
                    pts=fk.fibre(p,c,z)
                    for d in divisors(a.r):
                        m=gcd(a.h,d);n=gcd(a.g,d)
                        S=Counter((i%m,j%n) for i,j in pts)
                        R=F(a.H*a.H*m*n,(a.h*a.g)**2)*sum(w*w for w in S.values())
                        T[d]+=F(inflation(a.r),a.H)*R
                        total+=F(inflation(a.r),a.H)
                        if d==a.r:
                            for i,j in V:G[i,j]+=F(S[i%m,j%n]*m*n,a.h*a.g)
                result=multiplier(q)*sum(w*G[i,j]**2 for (i,j),w in V.items())/(r*r)
                assert result<=2*max(T.values())*total
                runs+=1
    print('panels',runs)

def main():
    parameters()
    panel()
    tests=rows=m=0
    for p in fk.primes_upto(600):
        if p<=2:continue
        for x in divisors(p-1):
            for y in divisors(p-1):
                if y>x:continue
                a,b,c=certificate(p,x,y)
                tests+=1;rows+=a;m+=b
    print('all cosets',tests,rows,m)
    for p,x,y in ((65537,512,512),(65537,2048,256),(786433,4096,4096),
                  (196831,10935,6561),(196831,6561,729),(196831,2187,729)):
        assert all(p%d for d in range(2,isqrt(p)+1))
        print('polynomial branch',p,x,y,*certificate(p,x,y))
    n=z0=0
    for p in fk.primes_upto(400):
        if fk.is_inert(p):
            a,b=project(p);n+=a;z0+=b
    print('projections',n,z0)

if __name__=='__main__':
    assert __debug__
    main()
