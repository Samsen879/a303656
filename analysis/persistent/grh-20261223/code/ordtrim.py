"""Here: python3 -I -B -S code/ordtrim.py | cmp - code/receipts/ordtrim.txt"""
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstcap import geom,up,floorroot,R
from splitvariance import fk
from jointcash import moment
from ordpay import data,sr
parts=[(216,0),(352,0)]+[(416+64*i,2*i) for i in range(10)]+[(1088+128*i,22+3*i) for i in range(8)]

def prices():
    d=data(32,2)
    tab={int(l[4:].split()[0]):int(l.split()[1]) for l in (R/'couple2_32.txt').read_text().splitlines() if l.startswith('step')}
    cost=F(0);mass=0
    print('step exponent increment power, cumulative units, step norm up x1e18')
    for j,k in parts:
        m=ceil(sr(sum(x*x for x in d[j]))*10**18)
        assert m==tab[j]
        cost+=F(m<<k,10**18)
        mass+=1<<k
        print(j,k,mass,m)
    large=[(j,h//2-20) for j,h,*_ in (map(int,s.split()) for s in (R/'caprange.txt').read_text().splitlines()[5:]) if j>=2048]
    assert len(large)==29 and large[0]==(2048,38) and large[-1]==(65536,572)
    tail=F(29,1<<20)+F(1,1<<22)
    assert tail==F(117,1<<22)
    charge=cost+tail+F(1,1<<14)
    print('main, extension, top, total x1e18',*(ceil(x*10**18) for x in [cost,tail,F(1,1<<14),charge]))
    assert charge<F('.003376')
    for (i,k),(l,_) in zip(parts[8:]+large,parts[9:]+large):
        H=sum(1<<z for b,z in parts+large if b<=i)
        assert H>=4*l
    assert parts[8]==(800,12)
    # 2^(58+sqrt(t lg(t))/2) >= 4t for all t >= 65536
    assert 65536>=4*16 and F(65536,16)>4
    p=F(0);m=F(1)
    for q in fk.primes_upto(1000)[1:]:
        p+=F(1,q)/(m+F(1,q))**2
        m+=F(1,q)
        assert p<1-1/m
    print('top telescope x1e12',ceil(p*10**12),'PASS')
    return charge

def algebra():
    # Check (n-2B)+ against both (n-B)+ and its square.
    k=0
    for n in range(34):
        for b in range(35*11):
            B=F(b,11)
            l=max(0,n-B);e=max(0,n-2*B)
            assert e<=l and e<=l*l
            for t in (F(1,5),F(1,2),1,2,3):
                assert e<=t*l*l+(F(1,4)/t if t<1 else 0)
                k+=1
    # Discrete allocation check against an exact enumeration of the breakpoints.
    cases=0
    for w in product(range(1,5),repeat=3):
        for b in product(range(1,4),repeat=3):
            for h in (0,1,3,6,12):
                remaining=F(h);bill=0
                for i in sorted(range(3),key=lambda i:-F(b[i],w[i])):
                    u=min(w[i],remaining)
                    remaining-=u;bill+=b[i]*(1-F(u,w[i]))
                points=[0]+[F(x,y) for x,y in zip(b,w)]
                sol=max(sum(min(x,t*y) for x,y in zip(b,w))-h*t for t in points)
                assert sol==bill
                cases+=1
    print('integer and quadratic tests',k,'fractional order tests',cases)

def costs():
    cap=prices()
    assert F(4,3)**10<18 and F(7,9)*(F(41,16)*F(10,21)+F(1,16))<=1
    assert moment()*F(4096,1025)<1<<77
    # Center with c^1 in place of c^(6/7).
    assert F('1.296')*(F(1,2)+(1+F(12*7,20)+F(1,4))/4096)<F('.66')
    large=F(5,4)*up(3,4)*27
    assert large<57
    sm=F(4,5)*up(1,6)*(F('.66')*F('4.6')+F('2.592')*F('.015'))
    assert sm+57*256*up(-2*256,15)<4 and F(257,256)*up(-2,15)<1
    print('center coefficient up x1e12',ceil(sm*10**12),ceil(large*10**12))
    # Euler product sum 2^omega(k)/k^(13/8).
    n=1<<14;scale=1<<120;w=scale
    for p in fk.primes_upto(n)[1:]:
        y=floorroot(p**13<<960,8)
        assert y**8<=p**13<<960<(y+1)**8
        w+=ceil(F(2*w*scale,y-scale))
    e=F('2.01')*F(8,5)*up(-70,8)
    assert F(w,scale)/(1-e)<F('2.2') and e<1 and F(2*n,n-1)<F('2.01')
    print('Euler finite, infinite up x1e12',ceil(F(w*10**12,scale)),ceil(F(w*10**12,scale)/(1-e)))
    assert F(5*3)*up(6,7)<28 and F(5*3)*F('2.1')*up(4,3)<80
    assert F(5,4)-F(10,21)-F(6,7)==F(-1,12)
    assert F(10,21)*(1+F(5,8))-F(6,7)==F(-1,12)
    assert F(25,24)-F(25,21)==F(-25,168)
    def g(a,b):return geom(256,a,b)
    def t(a,b,k):return up(-a*256,b)/(1-F(257,256)**k*up(-a,b))
    q=[F(5,2)*up(77-4*13,14)*g(1,12),F(90,16)*g(1,6),2240*g(4,21),
       28*F(31,20)*g(1,12),80*17*t(25,168,1),7*256**2*t(38,175,2),120*256*t(13,105,1)]
    save=F(55,4*255**2)+F(1,20*255)
    print('seven terms and sum x1e15',*(ceil(x*10**15) for x in q+[sum(q)]))
    print('height and G, aggregate, with order allowance x1e15',
          *(ceil(x*10**15) for x in [save,sum(q)+save,sum(q)+save+cap]))
    assert sum(q)<F('.000464') and sum(q)+save<F('.000871')
    assert F('.09092')+F('.003376')<F('.0943')
    assert F('.09051')+save+F('.003376')<F('.0943')
    algebra()
    print('PASS')
if __name__=='__main__':costs()
