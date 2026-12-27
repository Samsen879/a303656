#!/usr/bin/env python3
"""Here: python3 -I -B -S code/tangent_system.py .work/raydata .work/tangent_mass .work/fermat_rows .work/fcrt code/receipts/tangent_mass.txt"""
from fractions import Fraction as F
from math import lcm,comb,isqrt
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from subprocess import check_output,run,DEVNULL
from struct import iter_unpack
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from tangent import det,shift

def readz(f):
    m=int.from_bytes(f.read(4),'big',signed=True)
    assert m
    return int.from_bytes(f.read(abs(m)),'big')*(1 if m>0 else -1)

def runpipe(args):
    rows,mass,frows,fcrt=args
    for lo,hi in ((8,60),(1000,4000),(20000,30000),(4000000,4010000),(10000000,10004000)):
        with TemporaryDirectory(dir='.work') as t:
            data=Path(t,'data');fr=Path(t,'fr');fc=Path(t,'fc')
            run([rows,str(lo),str(hi),str(data)],check=True,stderr=DEVNULL)
            expected=[[] for _ in range(8)]
            vals=[]
            for p in fk.inert_primes(lo+1,hi):
                d=lcm(fk.order(9,p),fk.order(25,p))
                q=max(fac(d))
                i=1+sum(q>c for c in (3,31,97,997,9973,1000000))
                expected[0].append((p,d));expected[i].append((p,d))
                x,y=((pow(a,d,p*p)-1)//p*a%p for a in (9,25))
                if not x:continue
                vals.append((q,p,y*pow(x,-1,p)%p))
            tab=[]
            for i,L in enumerate(expected):
                if not L:continue
                p,d=zip(*L);es=[t.bit_length()-1 for t in p]
                tab.append([i,len(L),min(p),max(p),min(d),max(d),
                    sum((e*e<<64)//v for e,v in zip(es,d)),sum((1<<64)//v for v in d),sum(es),sum(d)])
            assert tab==[list(map(int,b.split())) for b in check_output([mass,str(data)],text=True).splitlines()]
            run([frows,str(data),str(fr)],check=True,stdout=DEVNULL,stderr=DEVNULL)
            assert list(iter_unpack('<II',fr.read_bytes()))==[(p,x) for q,p,x in sorted(vals)]
            hs=[check_output([fcrt,t0,str(fr),str(fc)],text=True,stderr=DEVNULL) for t0 in ('make','verify')]
            assert hs[0]==hs[1]
            with open(fc,'rb') as f:
                M0=readz(f);r0=readz(f)
                assert not f.read()
            M=1;r=0
            for q,p,x in sorted(vals):
                r+=M*((x-r)*pow(M,-1,p)%p)
                M*=p
            assert (M,r)==(M0,r0) and all(r%p==x for q,p,x in vals)
            print('window',lo,hi,len(expected[0]),len(vals),M.bit_length(),'PASS')

def checks(path):
    rows=[list(map(int,r.split())) for r in Path(path).read_text().splitlines()]
    assert [x[0] for x in rows]==list(range(8))
    assert all(rows[0][j]==sum(x[j] for x in rows[1:]) for j in [1,6,7,8,9])
    _,num,p0,p1,d0,d1,w,mass,L,S=rows[0]
    print("whole",num,p0,p1,d0,d1,L,S)
    for x in (w,mass):
        print("dyadic interval x10^9",x*10**9//(1<<64),1+(x+num)*10**9//(1<<64))
    h=10**7;b=6*10**12;m=1000
    var=F(b*b,2*32*47)
    upper=(b//32+1)*(b//47+1)
    rows=S*comb(m+1,2)
    assert upper<2**80 and b//32<2**38
    assert rows/var<F(951,1000)
    # The rank of the solutions is at least (var*h - rows*(h+38100))/(h+2).
    assert (var*h-rows*(h+38100))*25>var*(h+2)
    assert 9**5<2**16 and 25**10<2**47
    assert h+80+38*1200+5*1200<11*10**6
    H=b//10+11*10**6
    assert (m-574)*L>H and (m-575)*L<H and 852*L>2*H
    assert 1200**2<2**21 and 852*L>2*(H+21)
    print("rank ratio >",float((var*h-rows*(h+38100))/((h+2)*var)))
    for n,d,j in [(760,385,386),(1000,148,149),(1100,55,56),(1173,0,1)]:
        a=m-d;k=n-d
        eta=2*a-k if a>=k else F(a*a,k)
        assert eta>=852 and 0<=d<=574 and d<n and j==d+1
        assert 2*(H+21)<L*eta
        print(n,d,eta,'root degree at most',n//j)
    assert num==48780228
    assert F(245)<F(w,1<<64)<F(w+num,1<<64)<246

def local_masks():
    # All homogeneous polynomials up to degree 7 in the local coefficient basis.
    z=0
    for p,t in [(7,2),(19,3),(31,11),(43,0)]:
        for n in range(8):
            for m in range(1,6):
                for j in range(n+1):
                    # T^(n-j)(U-tT)^j p^((m-j)+)
                    a=[comb(j,i)*(-t)**(j-i)*p**max(0,m-j) for i in range(j+1)]+[0]*(n-j)
                    x=shift(a,1,t+p,p-1,t*(p-1)-p)
                    assert all(v%p**m==0 for v in x)
                    z+=1
    print('local homogeneous transformations',z,'PASS')
if __name__=='__main__':
    runpipe(sys.argv[1:5])
    checks(sys.argv[5])
    local_masks()
