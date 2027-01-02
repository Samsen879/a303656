"""Here: python3 -I -B -S code/jointscale.py | cmp - code/receipts/jointscale.txt"""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
from math import prod,isqrt,ceil
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordscale import fk,cap,volume,floorroot,R,UN
JOBS=((226,629674),(236,291138),(246,134657),(256,62309))
PLANS=((8,5),(128,5),(256,5),(512,8))
def Htable():
    H=[F(1)]*512
    p=fk.primes_upto(1500)[1:]
    for i in range(11):
        x=prod(p[:i])
        for k in range(100):
            z=x.bit_length()-1
            if z>=512:break
            h=F(4,3)**i*2**k
            v=min(h,max(F(4,3)**10,h/2))
            H[z]=max(H[z],v)
            x*=p[10+k]
        else:raise ValueError
    for z in range(1,512):
        H[z]=max(H[z],H[z-1])
    return H
def endpoint(x,r):
    m=floorroot((x.numerator<<96*r)//x.denominator,r)
    assert m**r*x.denominator<=x.numerator<<96*r<(m+1)**r*x.denominator
    return F(m+1,2**96)
@cache
def sigma(r):
    return endpoint(F(2**r),50)
def near(z,J,budget):
    T=max(J,(6*z+4)//5)+4
    u,r=divmod(23*(z+1),50)
    value=F(101,100)*F(16,15)*sigma(r)*budget**8
    return 80*endpoint(value*2**(u+T)/2**(9*z),9)
def values():
    assert F(7,5)**50>2**23
    assert 1+(F(7,5)+F(7,5)**2)/512+F(13,20)**9*F(1,100)<F('1.01')
    H=Htable()
    q=F(5,64*511)+F(1,1<<179)
    for z in range(18,512):
        q+=5*H[z]*isqrt(1<<(z-18))/2**z
    # Alternative lowest-bin assumption, using hg>=2^27.
    light=5*H[18]/(1<<18)
    heavy=5*H[27]*(F(1,1<<27)+F('2.08')/(1<<18))
    assert H[27]==F(4,3)**10 and H[28]==F(64,3)
    assert light<heavy<F(706,10**6)
    assert (H[28]/H[27])**3<4
    print('z18 charges x1e12',ceil(light*10**12),ceil(heavy*10**12),
          'extra',ceil((heavy-light)*10**12),'total base',ceil(q*10**12))
    for J,refund in JOBS:
        rows=(R/'exactsum.txt').read_text().splitlines()
        base,=[list(map(int,x.split()[2:6])) for x in rows if x.startswith(str(J)+' matched ')]
        for G,t in PLANS:
            rate=F(G,1<<34)
            cases=0
            for z in range(18,512):
                V=G*volume(z,J,1)
                cost=5*H[z]*V/(1<<z)
                if z>=63:
                    price=near(z,J,V)+cost/(1<<t)
                    if price<cost:cost=price;cases+=1
                rate+=cost
            total=rate+q+cap(J)
            due=ceil(total*UN)
            more=ceil((total+heavy-light)*UN)
            print('plan',J,G,t,'used',cases,'x1e12',ceil(rate*10**12),
                  'due',due,more,'base',*(v+refund-due for v in base),
                  'low',*(v+refund-more for v in base),flush=True)
def rawbins():
    vals=Counter()
    for a,b in [(0,32),(32,256)]:
        for line in (R/f'ordbins_{a}_{b}.csv').read_text().splitlines()[1:]:
            j,d,w,u,*rest=map(int,line.split(','))
            if 3*(d+w)<5*j:
                vals[j,min(d,d//2+w-3)]+=u
    return vals
def test(vals,lo,hi):
    for t in (5,8):
        groups=0;large=0;summary={}
        for J in range(lo,hi+1):
            tab=Counter();base=Counter();exc=Counter()
            for (j,z),n in vals.items():
                if j<J:continue
                step=max(0,j-max(J,(6*z+4)//5))//4
                tab[z]+=n<<min(step,t)
                base[z]+=n
                if step>=t:exc[z]+=n
            g,z=max((v/volume(z,J,0),z) for z,v in tab.items())
            u=ceil(g*UN)
            assert tab[z]>F(u-1,UN)*volume(z,J,1)
            groups+=len(tab);large+=sum(exc.values())
            summary[J]=(u,z,base[z],tab[z],sum(base.values()),sum(tab.values()),sum(exc.values()))
        print('test',t,'J Gx1e8 z base weighted total totalW capped')
        print('groups',groups,'capped',large,'largest',*max(summary.values()))
        for J,row in summary.items():print(J,*row)
if __name__=='__main__':
    values()
    test(rawbins(),23,38)
