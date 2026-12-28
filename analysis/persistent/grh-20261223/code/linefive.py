"""Here: python3 -I -B -S code/linefive.py
Local Haar counts for 3-line depths 1,2,3, parity 10 and fixed old targets.
"""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from pathlib import Path
from math import gcd,lcm,ceil
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import cap,inflate,fk
from three import root,sq
def old5():
    n=10**7
    co=bytearray(n+1)
    for p in range(2,3163):
        if not co[p]:co[p*p::p]=b'\x01'*(1+(n-p*p)//p)
    P={}
    for p in range(11,n,20):
        if co[p]:continue
        t=(p-1)//2
        while t%3==0:t//=3
        while t%5==0:t//=5
        d=(p-1)//(2*t)
        if pow(9,d,p)==1 and pow(25,d,p)==1:
            h,g=fk.periods(p)
            if lcm(h,g)%5==0:
                assert d%lcm(h,g)==0
                P[p]=h,g
    assert len(P)==20
    return P
def g5():
    rows=[]
    for p,q,h,g in (map(int,r) for r in csv.reader((root/'sel.csv').read_text().splitlines())):
        if q!=5:continue
        assert 10**7<p<=2**39 and p%4==3 and fk.periods(p)==(h,g)
        r=d=lcm(h,g)
        assert d%5==0
        while r%5==0:r//=5
        assert set(fk.factorize(r))<={3}
        rows.append((r,F(cap(d,h,g),d)))
    assert len(rows)==27
    return F(4,3)*sum(inflate(lcm(a,b))*gcd(a,b)*x*y for (a,x),(b,y) in product(rows,repeat=2))
def lines(m):
    # X=2a+1, Y=2b. Each point in one cell has the same weight.
    for k in range(m+m//3):
        w=[(u,k*u) if k<m else (3*(k-m)*u,u) for u in range(m)]
        yield k,[tuple((((x-1)*pow(2,-1,m))%m,y*pow(2,-1,m)%m) for x,y in w[r::3]) for r in range(3)]
def local(p,h,g,m,c):
    # Conditional probability table by CRT.  Never fix a digit not present in the axis.
    a=gcd(h,m);b=gcd(g,m)
    K=Counter((i%a,j%b) for i,j in c)
    t=Counter()
    for (i,j),mult in K.items():
        X=[3*pow(9,r,p)%p for r in range(i,h,a)]
        Y=[pow(25,s,p) for s in range(j,g,b)]
        for x in X:
            for y in Y:t[(x+y)%p]+=mult
    n=(h//a)*(g//b)*len(c)
    assert sum(t.values())==n
    return t,n
def up(x):return ceil(x*10**15)
def main5():
    P=old5()
    for p,(h,g) in P.items():print('old',p,h,g)
    G=g5()
    print('q5',G,up(sq(G)))
    baseline=F(3,4)+F(3,25)+F(7,625)+F(16,3125)
    # Charge d_5 against 151 when this prime has a zero target.
    assert baseline==F(11079,12500)
    for m in [3,9,27]:
        slack=sum(F(m,max(h,g)) for p,(h,g) in P.items() if p>4051)
        seen={}
        for k,C in lines(m):
            bs=[];r31=[];r271=[]
            for c in C:
                b=baseline+slack
                for p,(h,g) in P.items():
                    if p>4051:continue
                    t,n=local(p,h,g,m,c)
                    z=t[0]
                    w=max(v for i,v in t.items() if i)
                    seen[p]=max(seen.get(p,0),F(max(z,w),n))
                    if p==31:
                        assert n==5*len(c) and all(u==len(c) for u in t.values())
                        r31.append(set(t))
                    elif p in (11,151,251):
                        assert (p==151 or not z) and F(w,n)<={11:F(3,25),151:F(7,625),251:F(16,3125)}[p]
                    elif p==271:
                        assert h==15 and g==27
                        r271.append((t,n))
                    else:b+=F(max(z,w),n)
                bs.append(b)
            zct=sum(0 in a for a in r31)
            ct=max(sum(z in a for a in r31) for z in range(1,31))
            assert zct in (1,3) and ct<=2
            # A missing prime is covered by z=31.
            assert len(r271)==len(r31)==3
            # The target at 271 is fixed across cells as well.
            slack271=[[max(F(0),1-b-5*(1-baseline)*F(t[z],n))
                       for (t,n),b in zip(r271,bs)] for z in range(272)]
            gain,v,w=min((max(row[i] for i in range(3) if z not in r31[i]),z,w)
                         for z in range(32) if z or zct<3 for w,row in enumerate(slack271))
            print('five',m,k,zct,ct,*map(up,bs),int(gain*10**15),v,w)
        print('maxima',m,up(slack),*(f'{p},{up(x)}' for p,x in seen.items()))
if __name__=='__main__':main5()
