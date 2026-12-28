"""Here: python3 -I -B -S code/dualcheck.py sample | cmp - code/receipts/dualtest.txt"""
from fractions import Fraction as F
from math import lcm,gcd,ceil,isqrt
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstcap import up
from ordscale import R,fk
from divcheck import divisors
from feeaudit import tables
def sample():
    sums=[[0]*4 for _ in range(3)]
    X=1<<23;total=0
    for p in range(10000003,10500001,4):
        if not fk.is_inert(p):continue
        total+=1
        M=p//2
        D=divisors(M)
        h,g=fk.periods(p)
        # Evaluate the split congruences, rather than factoring either index.
        A=[d for d in D if pow(9,M//d,p)==1]
        B=[d for d in D if pow(25,M//d,p)==1]
        assert sorted(A)==sorted(divisors(M//h)) and sorted(B)==sorted(divisors(M//g))
        high=[(d,e) for d in A for e in B if 20000*(d*e)**2>X]
        H=set(A)&set(B)
        a=[u for u in H if u**6>X and u**64<=X**11]
        b=[u for u in H if u**64>X**11]
        assert max(H)==M//lcm(h,g) and not set(a)&set(b)
        for i,terms in enumerate((a,b,high)):
            if not terms:continue
            m=X*(1<<32)//p
            if i==2:
                l=sum(isqrt(d*e*(1<<40)) for d,e in terms)
                r=l+len(terms)
            else:l=r=sum(terms)
            t=sums[i]
            t[0]+=1;t[1]+=len(terms);t[2]+=l*m;t[3]+=r*(m+1)
    data=[23,total]+sum(sums,[])
    assert data==list(map(int,(R/'dualrows_0_1_10500000.txt').read_text().split()))
    print('independent',*data,'PASS')
def rows(a,b):
    f=R/f'dualrows_{a}_{b}_0.txt'
    price=tables(R/f'oldprice_{a}_{b}.fees')
    expected={}
    cash={int(r[0]):tuple(map(int,r[1:4])) for r in map(str.split,(R/f'rowsold_{a}_{b}.cash').read_text().splitlines())}
    for l in (R/'ordmoment.txt').read_text().splitlines():
        p=l.split()
        if p[0].isdigit():expected[int(p[0])]=int(p[1])
    for line in f.read_text().splitlines():
        j,n,*r=map(int,line.split())
        assert len(r)==12 and n==expected.pop(j)
        x=F();y=F();z=F();w=F()
        for i in range(3):
            m,t,l,h=r[4*i:4*i+4]
            assert 0<m<=n and m<=t and 0<l<h
            if i==0:
                d=F(1,1<<32)
                x=l*d;y=h*d
            if i==1:
                z=l*d;w=h*d
            if i==2:
                A=F(l,1<<52)
                B=F(h,1<<52)
        # j <= 38, so C^6>X implies both product cutoffs.
        assert max(r[0],r[4])<=cash[j][0]<=r[0]+r[4]
        assert r[8]>=cash[j][1]==price[j,3][0]
        assert r[4]<=r[8] and r[5]<=r[9]
        denom=10**9
        def ratio(lo,hi,s,k):
            return (int(denom*lo/up(s*j,k)),ceil(denom*hi*up(-s*j,k)))
        rr=ratio(x,y,27,32);ss=ratio(z,w,27,32);tt=ratio(A,B,29,32)
        v=ss[0]+tt[0],ss[1]+tt[1]
        print(j,n,r[0],r[4],r[8],r[1],r[5],r[9],*rr,*ss,*tt,*v)
        yield j,n,r[1]+r[5]+r[9],v[1]
def full():
    print('j total counts(3) summands(3) low high product combined intervals (x1e9)')
    row=list(rows(0,32))+list(rows(32,256))
    assert [j for j,*_ in row]==list(range(23,39))
    assert sum(t[1] for t in row)==10575634156
    print('summands',sum(t[2] for t in row),'max combined',*max((c,j) for j,n,r,c in row))
if __name__=='__main__':{'sample':sample,'full':full}[sys.argv[1]]()
