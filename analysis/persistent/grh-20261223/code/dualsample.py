"""Here: python3 -I -B -S code/dualsample.py | cmp - code/receipts/dualsample.txt"""
from fractions import Fraction as F
from collections import defaultdict
from math import prod,ceil,gcd
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dualdiv import both,fac,fk,root,up,divisors,I,J

@cache
def coeff(t):
    # Rational b for the sample. Test the product identity without taking a limit.
    v=both(t)[1]
    return F(int(v*(1<<24)),1<<24)

@cache
def local(t):
    z=root(F(1,t),8,60)[0]
    return (1+(I(t)-1)*z**5)**2+I(t)*z**2/(1-z**2)

@cache
def split(a):
    if a==1:return ()
    ell=max(fac(a))
    if fac(a)[ell]!=1:return ()
    out=[]
    v=a//ell
    for e in divisors(v):
        d=v//e
        if gcd(d,e)>1 or any(i>1 for i in fac(e).values()):continue
        out.append((ell,d,prod([I(t)-1 for t in fac(e)],start=F(1))))
    return tuple(out)

def run(tab,Z,name):
    d1=defaultdict(F);d2=defaultdict(F)
    top=set();n=h=entries=0;units=dual=major=mass=upper=F()
    for R,u,w in tab:
        if u**3>Z:continue
        Y=F(Z,u**3);n+=1
        row=defaultdict(F);vf=F()
        mass+=w
        K=[t for t in fac(R) if t<=Y]
        T=prod([1+coeff(t) for t in K],start=F(1))
        y4=root(Y,4,64)[0]
        units+=up(w*T/y4)
        h+=R>Y and bool(K)
        for a in divisors(R):
            # Full F term for rows with admissible maximum, including all high a.
            if a==1:
                vf+=1;continue
            z=split(a)
            if not z:continue
            ell=z[0][0]
            sf=all(k==1 for k in fac(a).values())
            if sf and ell<=Y:
                vf+=prod(coeff(t) for t in fac(a))
            for l,d,b in z:
                entries+=1;assert l==ell
                d2[l,d]+=w*b
                if a<=Y:
                    row[l,d]+=b;d1[l,d]+=w*b
            if sf:top.add(a)
        assert vf==T
        # Compare with a rational lower approximation of the majorant.
        val=sum(J(d)*I(d)**2*x*x for (ell,d),x in row.items())
        assert val<=4*Y*y4*prod(local(t) for t in K)
        major+=up(w*root(F(val),2,80)[1])
    assert entries and n and top and h
    V=sum(J(d)*I(d)**2*x*x for (ell,d),x in d1.items())
    W=sum(J(d)*I(d)**2*x*x for (ell,d),x in d2.items())
    assert V<=major**2 and V<=W
    # Use only e=1. Compare the two sides of dual Cauchy before Euler bounding.
    for a in sorted(top):
        t=max(fac(a));d=a//t
        b=prod(coeff(p) for p in fac(a))
        dual+=b*d2[t,d]/root(F(t),4,64)[1]
        upper+=up(b*b/(root(F(t),2,64)[0]*I(d)**2*J(d)))
    assert units<=mass+dual and dual**2<=W*upper
    print(name,Z,n,h,entries,len(d1),len(d2),len(top),ceil(10**9*V),ceil(10**9*W))
def main():
    test=[(3**a*5**b*11*17*23,2*k+1,F(1,2*k+3))for a in range(1,5)for b in range(3)for k in range(6)]
    test+=[(3*5*7*11*13*17*19*23,3,F(1,2)),(3**16*41*43,11,F(1,4))]
    data=[];n=0
    for p in fk.inert_primes(10000001,10500000):
        n+=1;M=p//2;h,g=fk.periods(p)
        for u in divisors(gcd(M//h,M//g)):
            if u**6>1<<23:data.append((M//u,u,F(u,p)))
    print('fibrekit primes rows',n,len(data))
    print('basis Z active nontrivial terms rowsLow rowsAll sf Vup Wup x1e9')
    for Z in (1<<16,1<<20,1<<24,1<<28):
        run(test,Z,'synthetic')
        run(data,Z,'inert')
if __name__=='__main__':main()
