"""Here: python3 -I -B -S code/gapdata.py levels"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import isqrt,ceil,gcd,prod
def floorpow(m,n,j,a=1,b=1):
    x=a**n<<m*j;y=b**n
    l,h=0,1<<max(2,(m*j)//n+a.bit_length()+3)
    assert h**n*y>x
    while l+1<h:
        k=(l+h)//2
        if k**n*y<=x:l=k
        else:h=k
    return l
def shape(j):
    return (floorpow(143,1000,j),floorpow(143,500,j),floorpow(341,1000,j),
            floorpow(1,125,j,21,10),floorpow(3,125,j,1<<60))
if sys.argv[1:]==['levels']:
    for j in range(23,39):print(*shape(j))
    raise SystemExit

import csv
from collections import defaultdict
from math import lcm
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors
unit=10*59049*2**52
def rows(name):
    with open(name)as f:
        for s in csv.reader(f):
            if s[0]=='counts':yield s
            else:yield list(map(int,s))
def cube(v):
    a=0;b=1<<((v.bit_length()+2)//3+1)
    while a+1<b:
        n=(a+b)//2
        if n**3<=v:a=n
        else:b=n
    return a
def first():
    j=23;ls=[0]*9
    lows=[0]*5;ups=[0]*5;x=2**j;Q=1<<90
    for p in fk.inert_primes(10**7+1,(1<<24)-1):
        h,g=fk.periods(p)
        M=p//2;D=lcm(h,g)
        A,B=sorted([M//h,M//g])
        C=gcd(A,B);P=A*B
        ls[0]+=1
        old=P**3>M
        if old:ls[1]+=1
        if 10000*P**2<=M:continue
        zero=C**6>x
        high=10000*P**2>M
        rem=P**250>M**125*x**3 and (10*A)**125>21**125*x
        ls[2]+=zero;ls[3]+=high;ls[4]+=rem;ls[5]+=zero and rem
        ff=fk.factorize(D);q=max(ff)
        if high and not rem:
            def mid(d):
                return (d**1000>x**143 and (d**500<=x**143
                        or (fk.is_prime(d)and d**1000<=x**341)))
            if B**1000<=x**143:ls[6]+=1
            elif any(map(mid,set(divisors(A))|set(divisors(B)))):ls[7]+=1
            else:
                ls[8]+=1
                assert q**1000>x**341
        c=5*prod((F(4,3)if l<=31 else F(2)) for l in ff if l!=q)
        if q<=31:c*=F(4,3)
        inv=F(1,D)
        a=cube(Q**3//(h*g)**2)
        for u,out in enumerate((lows,ups)):
            w=F(21*(a+u),10*Q)
            rates=[old*max(inv,w),zero*inv,rem*w,max(zero*inv,rem*w),max(zero*inv,high*w)]
            for i,v in enumerate(rates):out[i]+=ceil(v*c*Q)if u else int(v*c*Q)
    return ls,[(F(a,Q),F(b,Q))for a,b in zip(lows,ups)]

def verify(root,key,acc,check_first):
    orig=rows('code/receipts/ordbins_'+key+'.csv')
    data=rows(root+'/gaphigh_'+key+'.csv')
    sub=rows(root+'/gapdata_'+key+'.csv')
    assert next(sub)==next(rows(root+'/gaphigh_'+key+'.csv'))
    assert next(orig)==next(data)
    ref=defaultdict(lambda:[0]*3)
    for j,d,f,n,a,b,c,h in orig:
        ref[j][0]+=n;ref[j][1]+=a+b+c;ref[j][2]+=h
        assert d+f>=20
    for j,*v in data:
        assert len(v)==19
        n,old,c,m,p,b,small,div,top=v[:9]
        assert ref.pop(j)==[n,m,c]
        assert m==p+small+div+top and m>=old and b<=min(c,p)
        j0,*sv=next(sub)
        assert j==j0 and sv[:3]==v[:3] and sv[3]==old and sv[4:6]==v[4:6]
        assert sv[9:17]==v[9:17]and all(x<=y for x,y in zip(sv[6:9],v[6:9]))
        assert all(0<=v[i]<=v[i+1]for i in range(9,19,2))
        assert v[15]<=v[18]and v[15]<=v[10]
        assert v[11]<=v[16] and v[13]<=v[16] and v[15]<=v[12]+v[14]
        if j==23 and check_first:
            ls,rr=first()
            assert ls==v[:9]
            for i,(lo,hi)in enumerate(rr):
                assert v[9+2*i]<=lo*unit<=hi*unit<=v[10+2*i]
            print('fibrekit j=23',*ls,'5 interval checks PASS')
        acc[j]=[x+y for x,y in zip(acc[j],v)]
    assert not ref

def printall(acc):
    h=10**15
    print('j n old C6 high rem both small div top old Z P new partial (each [lo,hi] x 1e15)')
    def pr(t,v):
        out=v[:9]+[(a*h+(unit-1 if i%2 else 0))//unit for i,a in enumerate(v[9:])]
        print(t,*out)
    for j in sorted(acc):pr(j,acc[j])
    w=[sum(v)for v in zip(*acc.values())]
    pr('total',w)
    for t,x in [('total',w),('38',acc[38])]:
        if not x[9]:continue
        print('new / old, Z / new, P / new, new / partial x 1e6',t,
              *(y for a,b in [(15,9),(11,15),(13,15),(15,17)]for y in
              [10**6*x[a]//x[b+1],ceil(F(10**6*x[a+1],x[b]))]))
    print('PASS')
if __name__=='__main__':
    acc=defaultdict(lambda:[0]*19)
    if sys.argv[1:]==['first']:verify('.work','0_32',acc,True)
    else:
        assert len(sys.argv)==1
        for k in ('0_32','32_256'):verify('code/receipts',k,acc,True)
        assert sum(v[0]for v in acc.values())==10575634156
    printall(acc)
