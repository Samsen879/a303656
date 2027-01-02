"""Here: python3 -I -B -S code/divcheck.py | cmp - code/receipts/divcheck.txt"""
from pathlib import Path
from math import gcd,lcm,prod
from itertools import combinations
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from holdcheck import samples,scalar,fk,R
def inflate(p):
    return F(4,3) if p<=31 else 2
def subs(P):
    for k in range(len(P)+1):yield from combinations(P,k)
def divisors(m):
    out=[1]
    for q,z in fk.factorize(m).items():
        out=[n*q**j for n in out for j in range(z+1)]
    return out
def sample(i):
    j=i.bit_length()+30
    X=1<<j
    n=t=b=most=peak=s=lo=hi=positions=skips=0
    def work(p,h,g):
        nonlocal n,t,b,most,peak,s,lo,hi,positions,skips
        M=p//2
        n+=1
        # Test the Kummer conditions before restricting u,v to exact index divisors.
        L=divisors(M)
        U=[u for u in L if pow(9,M//u,p)==1]
        V=[v for v in L if pow(25,M//v,p)==1]
        assert set(U)==set(divisors(M//h)) and set(V)==set(divisors(M//g))
        T=F()
        at=0
        for u in U:
            for v in V:
                P=u*v
                if p>=2*P**3:continue
                a=gcd(u,v);m=lcm(u,v);k=m//a
                z=1
                while z<P:z*=2
                f=1
                while X*f**3<32*z**2:f*=2
                b+=f>a
                assert max(f,a)**3>=F(21,10)**3*P**2/M
                I=prod(inflate(q) for q in fk.factorize(k))
                c=F()
                for D in subs(fk.factorize(M//m)):
                    d=prod(D)
                    if gcd(d,k)>1:skips+=1;continue
                    assert M%(m*d)==0 and d<=X//m
                    positions+=1
                    c+=I*prod(inflate(q)-1 for q in D)*(1+(max(fk.factorize(k*d),default=1)<=31))
                if (u,v)==(M//h,M//g):
                    fac=fk.factorize(lcm(h,g))
                    cost=prod(inflate(q) for q in fac)
                    if max(fac)>31:cost/=F(2)
                    assert c>=2*cost
                T+=c*max(a,f)
                at+=1
        t+=at;most=max(most,at)
        z=T*3**10
        assert z.denominator==1 and z>0
        z=int(z)
        peak=max(peak,z);s+=z
        lo+=z*((X<<32)//p)
        hi+=z*(1+(X<<32)//p)
    scalar(i,False,work)
    q=R/f'rowsrun_{i}_{i+1}_sample.fees.rows'
    assert list(map(int,q.read_text().split()))==[j,n,t,b,most,peak,s,lo,hi]
    print('split',i,n,t,b,most,'expanded',positions,'coprime removals',skips)
    return n,t,positions,skips
if __name__=='__main__':
    rows=[sample(i) for i in samples]
    print('total',*map(sum,zip(*rows)),'PASS')
