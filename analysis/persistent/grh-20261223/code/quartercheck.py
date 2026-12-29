"""Here: python3 -I -B -S code/quartercheck.py full | cmp - code/receipts/quarterfull.txt"""
from fractions import Fraction as F
from collections import defaultdict
from math import prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import root,R,fk
from colorcheck import mainlow,inverse,divisors
from threecolors import powup
def low(x,r):
    r=F(r)
    return root(F(x)**r.numerator,r.denominator,160)[0]
def sample():
    S=defaultdict(lambda:[0]*4)
    X=1<<23;T=23*X//16
    cnt=0
    for p in range(10000003,10500001,4):
        if not fk.is_inert(p):continue
        cnt+=1
        M=p//2;h,g=fk.periods(p);w=(X<<32)//p
        ds=divisors(M)
        sums=defaultdict(list)
        for u in ds:
            split=pow(9,M//u,p)==pow(25,M//u,p)==1
            assert split==((M//u)%h==(M//u)%g==0)
            if not split or u**6<=X or u*300001>X:continue
            for s in ds:
                if s%u or s*u*u<=T or s*3>X:continue
                f=fk.factorize(s//u)
                amt=u*prod(F(4,3) for l in f if l>31)*3**9
                assert amt==int(amt)
                sums[-1].append(int(amt))
                if u**5>X:
                    sums[0].append(int(amt))
                else:
                    a=prod(F(53,50) if l<=31 else 2 for l in f)*50**10
                    assert a==int(a)
                    sums[u].append(int(a))
        for u,v in sums.items():
            s=S[u];s[0]+=1;s[1]+=len(v);s[2]+=w*sum(v);s[3]+=(w+1)*sum(v)
    data=[[23,u,cnt if u==-1 else 0]+S[u] for u in sorted(S)]
    assert data==[[int(v) for v in r.split()] for r in (R/'quarterrows_0_1_10500000.txt').read_text().splitlines()]
    print('power and order sample PASS',cnt,S[-1][1]-S[0][1],S[0][1])
def full():
    print('j n D,B,F terms; value upper x1e12; partial main lower x1e12; ratios and X^1/8 (floor) x1e6')
    count=terms=0;best=[F()]*4
    for job in ('0_32_0','32_256_0'):
        groups=defaultdict(dict)
        for row in (R/f'quarterrows_{job}.txt').read_text().splitlines():
            j,u,*raw=map(int,row.split())
            assert len(raw)==5 and u not in groups[j] and 0<raw[1]<=raw[2] and 0<raw[3]<raw[4]
            assert (u==-1)==(raw[0]>0)
            groups[j][u]=raw
        for row in (R/f'colorrows_{job}.txt').read_text().splitlines():
            j,n,*r=map(int,row.split())
            X=1<<j;T=X*j//16
            g=groups.pop(j)
            assert g.pop(-1)==[n]+r[5:9] and sum(a[2] for a in g.values())==r[6]
            assert j in range(23,39) and 14**42>F('1.664')**42*X**2
            count+=n;terms+=r[6]+r[15]
            old=g.pop(0)
            B=F(3*old[4],19683<<(32+j));Y=F(1664*r[17],1000<<(52+j))
            du=sum(a[4]*powup(u,F(25,12)) for u,a in g.items())/(50**10<<(32+j))
            assert all(u%2==1 and u**6>X>=u**5 and 300001*u<=X for u in g)
            # D prefactor (9/2) X^(-7/24+1/60).
            f=F(9,2)
            D=f*du*powup(X,F(-11,40))
            dh=bh=0
            for u in range(3,min(X//300001+1,4001),2):
                if u**6<=X:continue
                phi=u
                for l in fk.factorize(u):phi=phi//l*(l-1)
                hh=F(inverse(X//(3*u),T,u**3),2000*phi)
                if u**5<=X:dh+=low(u,F(1,12))*hh
                else:bh+=hh/u
            d=f*low(X,F(-11,40))*dh/(2*j)
            b=3*bh/(2*j)
            y=mainlow(j)[1]
            assert d*b*y>0
            w=F('.0245')*j
            # Z D* = .00092 j^2 X^(-2/15).
            k=F(12,19)
            ll=k*low(w/(F('.00092')*j*j),1-k)*low(X,F(2,15)*(1-k))
            lu=k*powup(w/(F('.00092')*j*j),1-k)*powup(X,F(2,15)*(1-k))
            assert ll<=lu
            ratios=[D/d,B/b,Y/y,(lu*D+B+Y)/(ll*d+b+y)]
            best=[max(s,t) for s,t in zip(ratios,best)]
            print(j,n,r[6]-old[2],old[2],r[15],*(ceil(a*10**12) for a in [D,B,Y]),
                  *(int(a*10**12) for a in [d,b,y]),*(ceil(a*10**6) for a in ratios),int(low(X,F(1,8))*10**6))
            assert ratios[-1]**8<X
        assert not groups
    assert count==10575634156 and terms==3290994+143335005
    print('total',count,terms,'max ratios x1e6',*(ceil(a*10**6) for a in best))
if __name__=='__main__':
    if sys.argv[1]=='small':sample()
    else:full()
