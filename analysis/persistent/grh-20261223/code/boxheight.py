"""Here: python3 -I -B -S code/boxheight.py | cmp - code/receipts/boxheight.txt"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import ceil,prod,isqrt,gcd
from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk,floorroot
from plainpower import up2
r=Path(__file__).parent/'receipts'
sp=fk.primes_upto(31)[1:]
lp=fk.primes_upto(2000)[len(sp)+1:]
assert lp[0]==37 and len(sp)==10
def params(j):
    return ceil(F(j*50,317)),ceil(F(j*125,1161))
def steps(u,v):
    # Minimum positive contributions of each of the two successive exponent gaps.
    a=b=1;k=2
    while a<u and b<v:
        if a>v.bit_length() or b>u.bit_length():break
        a,b=a+2*5**(2*b-1),b+9**a
        if a<u and b<v:k+=1
    return k
def test():
    assert 9**100<2**317 and 25**250<2**1161
    assert 4*317*1161<59*100*250 and 9**11>2**34 and 2*5**19>2**34
    assert 5**32>2**34*32
    n=tracks=nonzero=inc=dec=0
    for idx,row in enumerate(csv.reader((r/'sel.csv').open())):
        p,q,h,g=map(int,row)
        j=p.bit_length()-1;u,v=params(j)
        assert u<=h and v<=g and 9**(u-1)*25**(v-1)<p and 59*u*v>=j*j
        assert steps(u,v)<=3+j.bit_length()//34
        n+=1
        if idx%31:continue
        assert fk.periods(p)==(h,g)
        T={}
        for a in range(u):
            for b in range(v):
                x=9**a;y=25**b
                for i in range(a):
                    for l in range(v):
                        if l==b:continue
                        dx=x-9**i;dy=y-25**l
                        m=dy*pow(dx,-1,p)%p
                        z=(y-m*x)%p
                        m0=F(dy,dx);z0=y-m0*x
                        assert z and z0
                        t=T.setdefault((m,z),(m0,z0,set()))
                        assert t[:2]==(m0,z0)
                        t[2].update(((a,b),(i,l)))
                        tracks+=1
        for m,z,pairs in T.values():
            a=sorted(pairs)
            if m<0:
                assert len(a)==2;dec+=1
            else:
                assert len(a)<=steps(u,v);inc+=1
        nonzero+=len(T)
    print('actual',n,'pairs',tracks,'lines',nonzero,'increasing',inc,'decreasing',dec)
    assert n==46030 and inc and dec
    for t in range(1,101):
        assert (25**t-1)%(3**(1+val(t,3)))==0
        assert val(25**t-1,3)==1+val(t,3)
        assert val(9**t-1,5)==(1+val(t,5) if t%2==0 else 0)
    for j in range(1,25001):
        u,v=params(j)
        assert u*v*59>=j*j and steps(u,v)<=3
    for s in range(7,300):
        u,v=params(2**(s+1)-1)
        assert steps(u,v)<=3+s//34
    # Test exact small collinearity over Q in both directions.
    found=0
    for a in range(1,128):
        for b in range(1,128):
            X=9**a;Y=25**b
            for t in range(1,128-a):
                v=(Y-1)*(9**t-1)*X
                d=(X-1)*Y
                if v%d:continue
                q=1+v//d
                while q%25==0:q//=25
                if q==1:found+=1
    print('positive triples, both spans <128',found)
def val(n,p):
    a=0
    while n%p==0:n//=p;a+=1
    return a
@cache
def prim(i,k):
    d=prod(sp[:i])*prod(lp[:k])
    I=F(4,3)**i*2**k
    return d,min(I,max(F(4,3)**10,I/2))
@cache
def exact(d):
    # 1/d + 2.08 d^(-2/3)
    Q=1<<360
    a=floorroot(Q**3//(d*d),3)
    assert a**3*d*d<=Q**3<(a+1)**3*d*d
    return F(1,d)+F('2.08')*F(a+1,Q)
@cache
def costs(s):
    j=1<<s
    B=F(59*(3+s//34),j*j)
    best=F(0);arg=None
    for i in range(11):
        for k in range(211):
            d,v=prim(i,k)
            t=5*v*min(B,exact(d))
            if t>best:best=t;arg=(i,k)
            if exact(d)<=B:break
        else:raise AssertionError
    return best,arg
def cap(s):
    return floorroot(2**(3*s),2)
def remainder(s0,end=128):
    # V <= 735*(59*(3+s/34))^(41/50)*3.08^(9/50)*2^(-41s/25)
    assert end==128 and end>=s0
    a=F(41,50)
    k=F(3)+F(end,34)
    assert (735**50)*(F(59)*k)**41*F('3.08')**9<125000**50
    assert ((1+1/(34*k))**41)*F(1,128)<F('.92')**50
    return 125000*up2(-F(7*end,50)-F(3*s0,2))/F('.08')
def budgets():
    for s in [10,12,14,15,16,17,18,19,20,24,28,32,48,64,96,127]:
        b,(i,k)=costs(s)
        print('s',s,'v times 1e40',ceil(b*10**40),'attained upper at',i,k)
    for s0 in range(12,23):
        early=sum(cap(s-s0)*costs(s)[0] for s in range(s0,128))
        late=remainder(s0)
        print('from',s0,'1e12 finite tail',ceil(early*10**12),ceil(late*10**12),
              '1e8 total',ceil((early+late)*10**8))
if __name__=='__main__':test();budgets()
