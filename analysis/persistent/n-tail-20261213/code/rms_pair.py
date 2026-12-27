#!/usr/bin/env python3
"""Here: python3 -I -B -S code/rms_pair.py"""
from sys import path
from pathlib import Path
path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import lift as c, log, exp, exp_j, I, G, up
from math import factorial,comb,lcm,gcd
from energy import fk,divisors
from collections import Counter
from itertools import product

def powers(x):
    return {1:x,125:x*x.root().root(),15:x*x.root(),2:x*x,3:x*x*x,5:x*x*x*x*x,9:4*x*x}
A,B,D=powers(c(2)),powers(c('1.5')),powers(c(4)/3)
Cs={1:'1',125:'1.4',15:'1.85',2:'3.2',3:'8.4',5:'43.9',9:'11.2'}
def primecheck():
    assert 162754<exp(12)<162755
    L=log(4*10**9)
    assert L<'22.11' and log(L)+c('.03')+c('.5')<'3.7'
    P=fk.primes_upto(162755)[1:]
    for s,cap in Cs.items():
        Z=G
        for p in P:
            R=D if p<=31 else A
            if s==9:
                d=(p-1)**3
                num=p**2*(p+1)-d
                Z+=up(Z*R[2].h*num,G*d)
            else:
                Z+=up(Z*R[s].h,G*(p-1))
        C=log(I(Z,Z))+A[s]*(log(L/12)+c('.26002'))-B[s]*log(L)
        assert C<cap
        print(s,C)
def E(s,y):return B[s]*log(y)+c(Cs[s])
def run():
    n=c(7000);b=log(n);v=(n*b).root()
    assert v>248 and c('1.1').root()>'1.048'
    a=c('.4')*b
    e,j=exp_j(a)
    assert c('.4')*(e-1)/(e-1-a)<'.5'
    rows=[(0,'1.04',0),('1.04','1.23','.125'),('1.23','1.41','.25'),
          ('1.41','1.6','.36'),('1.6','1.87','.47'),('1.87','2.33','.61'),
          ('2.33','3.3','.77'),('3.3',0,1)]
    for x,y,z in rows:
        U=c(z)*v;M=c('.01')*v
        X=c(x)*v;Y=c(y)*v if y else n*c('2.2')
        assert a/Y<'.02' and U<n/2
        if x:
            assert log(n/6)+M<X
        def tilt(s):
            if not y:return E(s,Y)
            return E(s,Y)+B[s]*(j+4*(e-1)/Y)+(A[s]-B[s])*c('3.7')*(exp(c('22.11')*a/Y)-1)+2-n*a/Y
        if not x:
            lo=log(5)+2*(M+tilt(15))/3+E(3,Y)/3
            assert lo< -23
            print('L',lo)
        else:
            hi=log(5)+4*(M+tilt(125))/5+E(5,Y)/5-4*U/15
            cc=1+M+E(2,Y)+E(9,Y)-X/2+2*U/3
            assert hi< -23 and cc< -26
            print('H, C',hi,cc)
    d=16/exp(23)/(1-1/exp(c('1.104')))
    u=28/exp(13)/exp(13)/((1-1/exp(c('.624')))*(1-1/exp(c('.624'))))
    assert d+u<'.00000001'
    print(d,u,d+u)

def low():
    stats=Counter()
    for p in fk.inert_primes(5,431):
        h,g=fk.periods(p);K=h*g
        if K*K>p**3:continue
        for c0 in fk.CLASSES:
            for v,E0 in enumerate(fk.fibre_counts(p,c0)):
                if not v:continue
                pts=fk.fibre(p,c0,v)
                for x,z in product(divisors(h),divisors(g)):
                    Z=sum(t*t for t in Counter((i%x,j%z) for i,j in pts).values())
                    lhs=p*Z-2*(p+4*(K//(x*z)))*E0
                    assert lhs<=0 or lhs**2<=400*p*p*(K//(x*z))*E0
                    stats['tests']+=1
                    d=lcm(x,z)
                    stats['separate']+=gcd(d,h)!=x or gcd(d,g)!=z
    print(stats)
if __name__=='__main__':
    assert __debug__
    assert 3**19*36**20>100**20
    assert 3**9*38**10>100**10
    assert (c('.38')/3+c('.38')/c('.9'))/c('.64')<'1.2'
    primecheck()
    run()
    low()
