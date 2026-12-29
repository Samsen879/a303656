"""Here: python3 -I -B -S code/pairorbit.py | cmp - code/receipts/pairorbit.txt"""
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd,lcm,prod,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linearspectrum import fk,divisors

def constants():
    assert (1+F(11,20*547))**1000<3
    assert 547**2<300001
    for l,a,b,c in ((3,76,58,F(8,5)),(300001,F(43,10),1,F(11,20))):
        assert l*a**4>100**4 and l*b**2>100**2
        assert F(a,100)+F(1,2*l)+F(1,2)+F(b,400)<c
    assert F(21,10)**6*1000<300001
    # sqrt(1/3) < .578, sqrt(.01+.578)<.767, 100^(-3/4)<.032
    assert 3*578**2>1000**2 and 767**2>588000 and 32**4>10**6
    assert (1-F(32,1000))**2>F(101+767,1000)
    assert F(76,100)+F(5,200)<1
    for l in fk.primes_upto(4096):
        if l==2: continue
        I=F(4,3) if l<=31 else F(2)
        assert l**3>I**4
        assert ((l-I)*l/(I*(l-1)))**4>=l
        # Verify both telescoping equations and monotonicity at a rational y.
        y=F(isqrt(isqrt(l*10000**4)),10000)
        def F0(i):return (l/y)**i/(I if i else 1)
        def G0(i):return y**i
        def A(i,j):return (F0(i)-(F0(i-1) if i>j else 0))*(G0(j)-(G0(j-1) if j else 0))
        den=[1]+[F(l**i,I)-(F(l**(i-1),I) if i>1 else 1) for i in range(1,7)]
        for h in range(7):
            v=0;old=1
            for i in range(7):
                d=sum(A(i,j) for j in range(min(h,i)+1))
                v+=d
                assert v==F0(i)*G0(min(i,h))
                L=I if i==1 else 1
                cur=1 if i<=h else (l-L*y)/(l-L)/y**(i-h)
                assert cur==d/den[i] and 0<cur<=old
                old=cur
    print("constants and local factors through 4096 PASS")

def graphs():
    tab={}
    for p in fk.primes_upto(47):
        if p%4!=3 or p<7:continue
        h,g=fk.periods(p);d=lcm(h,g)
        tab[p]=h,g,d
    cells=dirs=charged=tasks=terms=0
    for p,t in combinations(tab,2):
        m=p*t
        units=[i for i in range(1,m) if gcd(i,m)==1]
        h,g,d=tab[p];a,b,f=tab[t]
        for e in divisors(gcd(d,f)):
            def group(B,h,a):
                return {(pow(B,i,p)+(pow(B,j,t)-pow(B,i,p))*p*pow(p,-1,t))%m
                        for i,j in product(range(h),range(a)) if (i-j)%gcd(e,h,a)==0}
            X=group(9,h,a);Y=group(25,g,b)
            J=len(X&Y)
            c=sum(pow(9,i*d//e,p)==pow(25,j*d//e,p) and pow(9,i*f//e,t)==pow(25,j*f//e,t)
                  for i,j in product(range(e),repeat=2))
            assert e%c==0 and J*d*f==len(X)*len(Y)*c
            totals=Counter((x+y)%m for x in X for y in Y)
            k=d//gcd(h,g);kp=f//gcd(a,b)
            for z,n in totals.items():
                W=F(d*f*n,len(X)*len(Y))
                assert W**4<=k**2*kp**2*e**3*c
                tasks+=1
            cells+=1;dirs+=int(c<e)
            for A,B in ((X,Y),(Y,X)):
                H=len(A);G=len(B)
                tau=min(H//len({x%p for x in A}),G//len({x%p for x in B}))
                tau+=min(H//len({x%t for x in A}),G//len({x%t for x in B}))-1
                dh=sum(gcd(w-1,m)==1 for w in A)
                dg=sum(gcd(w-1,m)==1 for w in B)
                dist=Counter((x-y)%m for x in B for y in B if gcd(x-y,m)==1)
                assert sum(dist.values())==dg*G
                E={w:sum(r*dist[w*x%m] for x,r in dist.items()) for w in units}
                assert sum(E.values())==G**2*dg**2
                assert sum(E[w] for w in A)<=J*G*dg**2
                sums=Counter()
                for w in A:
                    if gcd(1-w,m)!=1:continue
                    inv=pow(1-w,-1,m)
                    M=Counter((x-w*y)*inv%m for x in B for y in B)
                    for z,r in M.items():
                        if gcd(z,m)!=1:continue
                        assert G*r*(r-(G-dg))<=E[w]
                        sums[z]+=r;terms+=1
                for z in units:
                    N=totals[z];M=sums[z]
                    assert M*(M-dh*(G-dg))<=dh*J*dg**2
                    assert N*(N-tau)<=M
                    charged+=int(N>tau)
    print("CRT cells directions-lost targets ratio-tests N>tau",cells,dirs,tasks,terms,charged)

def large():
    for ex in ((85,49,0),(116,86,13)):
        e=prod(l**i for i,l in zip(ex,(3,5,7)))
        d=11*e;c=1
        logs=[]
        for l in (3,5,7):
            if e%l:continue
            z=l
            while True:
                assert z<=100 and e%z==0
                def slope(f):
                    p=2*f+1
                    i,=[i for i in range(z) if pow(9,f//z,p)==pow(25,i*f//z,p)]
                    return i
                a,b=slope(d),slope(3*d)
                logs.append((z,a,b))
                if a!=b:break
                c*=l;z*=l
        assert c==(1 if ex[0]==85 else 3)
        Q=10**40
        y=isqrt(isqrt(c*Q**4//e))+1
        z=F(y,Q)*(1+F(11,20*isqrt(d)))
        assert z**4>F(c,e)
        print("powers",*ex,"slopes",logs,"c",c,"2401-up x1e40",-(-z.numerator*Q//z.denominator))
if __name__=="__main__":
    constants();graphs();large();print("PASS")
