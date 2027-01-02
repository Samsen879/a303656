"""Here: bash code/shortreal.sh 0 4 or python3 -I -B -S code/shortreal.py"""
from fractions import Fraction as F
from functools import lru_cache
import sys
from pathlib import Path
from math import floor,ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linegrid import pw
S=1<<16
@lru_cache(None)
def root9(t):
    n=(1<<(9*40))*t
    z=0
    for k in reversed(range(50)):
        if (z+(1<<k))**9<=n:z+=1<<k
    assert z**9<=n<(z+1)**9
    return F(z,1<<40),F(z+1,1<<40)
@lru_cache(None)
def sub(j,r,c):
    a=(r+32)<<(j-6);b=(r+33)<<(j-6)
    t=j*120//9-60
    assert pw(t,120)<16
    lo=min(1,F(c,1)/pw(t,120)) if c else 1
    hi=min(1,c*pw(-t,120)) if c else 1
    return floor(root9(a)[0]*S*lo/F('1.4111')),ceil(root9(b)[1]*S*hi/F('1.4111'))
if __name__=='__main__' and len(sys.argv)==1:
    for j in range(23,39):
        for r in range(32):
            for c in range(16):
                print(*sub(j,r,c))
def verify(N):
    import csv
    from math import gcd
    from axiscredit import capwt
    from pairmoment import root
    assert 0<N<=256 and N%32==0
    bins=[0]*35
    rows={};small={}
    for k in range(0,N,32):
        with (root/f'shortreal_{k}_{k+32}.csv').open() as f:r=list(csv.reader(f))
        assert r[0][0]=='counts' and len(r[0])==36
        assert sum(map(int,r[0][1:]))==sum(int(v[1]) for v in r[1:-1])
        bins=[x+int(y) for x,y in zip(bins,r[0][1:],strict=True)]
        if k==0 or N==256:
            ref=root/('primefield_0_32.csv' if k==0 else 'primefield_32_256.csv')
            if k==0:
                assert r[0]==next(csv.reader(ref.open()))
                first=bins[:]
        for v in r[1:-1]:
            j=int(v[0])
            assert 23<=j<=38 and len(v)==10
            a=[int(x) for x in v[1:]]
            assert a[2]<=a[1]<=a[0] and a[3]<=a[0]
            assert 0<a[-3]<=a[-2]<=(a[4]+a[5])*S and a[-1]<=a[-2]
            rows[j]=[x+y for x,y in zip(rows.get(j,[0]*9),a)]
        assert r[-1][0]=='0'
        small[k]=list(map(int,r[-1][1:]))
    if N==256:
        assert [x-y for x,y in zip(bins,first)]==list(map(int,next(csv.reader((root/'primefield_32_256.csv').open()))[1:]))
    got={k:[0]*9 for k in small}
    for row in csv.reader((root/'sel.csv').open()):
        p,q,h,g=map(int,row);j=p.bit_length()-1
        k=(p>>36)*32
        if k>=N:continue
        m=p//2;a,b=sorted([m//h,m//g]);c=gcd(a,b)
        assert m%a==m%b==0 and q<=31 and m**2<(a*b)*(1<<96)
        w=int(capwt(m//c))
        u=10000*b**4>m
        v=10000*(a*b)**2>m
        y=(m>> (j-6))-32
        lo,hi=sub(j,y,0 if v or c>=16 else c)
        raw=(b*u+c*c)*S
        # Exact check of weights including M^(1/9) and the scaled joint cutoff.
        t=a if v else c
        x=t*lo;z=t*hi
        power=120*j//9-60
        c0=1 if v or (c**120>=1<<power) else c
        exp=0 if c0==1 and (v or c>1) else power
        den=(14111)**360*(1<<(3*exp))
        num=(t*c0*S*10000)**360*m**40
        assert (x**360)*den<=num<=(z**360)*den
        x=min(x,raw);z=min(z,raw)
        a0=[1,u,v,c>1,b*u*w,c*c*w,x*w,z*w,z*w*v]
        for i,e in enumerate(a0):got[k][i]+=e
    assert got==small
    print('blocks',N,'small check',sum(r[0] for r in small.values()),'all',sum(bins),'PASS')
    print('j n largeB largeP C>1 R B C2 reducedLo reducedHi nonzeroHi x1e6')
    for j in sorted(rows):
        n,B,P,C,b,c,low,high,v=rows[j]
        d=2*3**10*(1<<j)
        print(j,n,B,P,C,*(ceil(F(e*10**6,d)) for e in (b+c,b,c)),
              low*10**6//(S*d),ceil(F(high*10**6,S*d)),ceil(F(v*10**6,S*d)))
if __name__=='__main__' and len(sys.argv)>1:verify(int(sys.argv[1]))
