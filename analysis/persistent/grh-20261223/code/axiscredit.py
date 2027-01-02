"""Here: python3 -I -B -S code/axiscredit.py
Rational upper endpoints for the three GRH / height payments.
"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil,gcd
import sys,csv
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from chargedcheck import hi67,geo,V0,loghi,ehi
from primefield import root,divisors,inflation
w=F(6,7)
def terms(J):
    def L(a):
        d,t=divmod(J*a,1)
        return geo(a)*ehi(-V0*t)/(1<<d)
    def r(a):
        return 2*hi67(a/2) if a>=2 else hi67(a)
    a=F('.200')
    b=F('.283')
    c=F('.066')
    g=F('.158')
    t=F('.174')
    z=F('.065')
    s=F(1,28)
    f=5*93
    m1=f*F('2.02')*r(F('.703')*F('.649')/199)*L(w*a-s-c)
    e1=f*F('2.02')*r(F('1.42'))*L(w*(F(1,2)-b)-s-c)
    m2=f*r(F('.351')/199)*F('.371')*L(7*g/4-s-t)
    e2=f*r(F('1.26'))*F('.61')*L(F(11,28)-(1+F(23,28))*t)
    h=7*L(z)
    return m1,e1,m2,e2,h
def constants():
    assert F(288)*V0>199 and loghi(960)<F('6.9')
    q=1+F(1,2**285)
    assert (F('.35056')+F(1,2**280))*q<F('.351')
    P=F('2.221')*q
    assert 2*P*(F('.566')+F('6.9')/199)*(1+F(1,2**70))/2<F('1.42')
    assert P*(F('.522')+F('6.9')/199)<F('1.26')
    assert F('.648')*4/7+F('.00002')<F('.371')
    assert F(14,23)+F(1,2**40)<F('.61')
    assert loghi(225)*5*(F(1,199)+F(1,4))<7
    assert ehi(F('31.66')/7)<F('92.1')
    assert F(4,3)**10<18 and F('92.1')**7+36**7<93**7
    assert F('2.01')**2>4*q and 2**18/100>F(1,2)
    b=F('.825');c=F(10,9)-b
    assert F('.174')<c<F(1,3)
    h=3*b-F(13,6)-5*c/6-F('.065')
    assert h*288>1
    print('high gap',h,'times 288',h*288)
    for J,upper,other in ((288,3358,962280),(320,612,818420)):
        a=terms(J)
        print(J,'bounds 1e12',*(ceil(x*10**12) for x in a),'sum',ceil(sum(a)*10**12))
        assert sum(a)<F(upper,10**6)
        for line in (root/f'chargeplan{J}.txt').read_text().splitlines():
            row=line.split()
            if row[:3]==['cap',str(J),'2048']:
                # other is in units 1e-9
                assert other%10==0
                print(J,'caps 1e8',*(int(x)-100*upper-other//10 for x in row[5:9]))
from axiscutoff import low
@lru_cache(None)
def bounds(j):
    return tuple(low(a,j) for a in [200,283,825,158,174])
def capwt(n):
    v=inflation(n)
    return min(2*v,max(v,2*F(4,3)**10))*3**10
def verify(lo,hi):
    lines=list(csv.reader((root/f'axiscredit_{lo}_{hi}.csv').open()))
    first=list(csv.reader((root/f'primefield_{lo}_{hi}.csv').open()))
    assert lines[0]==first[0] and [r[:2] for r in lines[1:]]==[r[:2] for r in first[1:]]
    got=[0]*16
    for row in csv.reader((root/'sel.csv').open()):
        p,q,h,g=map(int,row)
        if not (lo<<31)<p<=(hi<<31):continue
        M=p//2;A,B=sorted([M//h,M//g]);C=gcd(A,B)
        assert 2*M+1==p and M%h==M%g==0
        j=p.bit_length()-1;X=1<<j
        l,m,r,u,v=bounds(j)
        T=set(divisors(A))|set(divisors(B))
        Z=set(divisors(C))
        U=any(l<d<=m for d in T)
        V=any(u<d<=v for d in Z)
        a=[d*capwt(M) for d in T if m<d<=r]
        b=[d*d*capwt(M//d) for d in Z if d>v]
        ra=(m<B<=r)*B*capwt(M//C)
        rc=(v<C)*C*C*capwt(M//C)
        assert ra<=max(a,default=0) and rc==max(b,default=0)
        z=[1,U,V,B*B>=X,U and V,U and B>m,V and C>v,m<B<=r,C>v,B>r,
           sum(a),sum(b),max(a,default=0),max(b,default=0),ra,rc]
        for k,y in enumerate(z):got[k]+=y
    assert lines[-1][0]=='0' and got==list(map(int,lines[-1][1:]))
    print('checked small top',lo,hi,got[0])
    return [list(map(int,r)) for r in lines[1:-1]]
def stats():
    data=verify(0,32)+verify(32,256)
    assert [v[0] for v in data]==list(range(23,39))
    assert len(data[0])==17
    print('totals',*(sum(v) for v in list(zip(*data))[1:11]))
    print('j, ceil 1e6: summed, max, B+C^2, B, C^2')
    for j,n,U,V,H,uv,ub,vc,s,t,lg,a,b,ma,mc,ra,rc in data:
        assert 0<=ra<=ma<=a and 0<=rc==mc<=b
        assert uv<=min(U,V)<=max(U,V)<=n and lg<=H
        print(j,*(ceil(F(v*10**6,(2<<j)*3**10)) for v in (a+b,ma+mc,ra+rc,ra,rc)))
if __name__=='__main__':
    constants()
    if sys.argv[1:]==['check']:stats()
    print('PASS')
