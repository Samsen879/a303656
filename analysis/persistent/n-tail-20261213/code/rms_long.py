#!/usr/bin/env python3
"""Here: python3 -I -B -S code/rms_long.py"""
from sys import path
from pathlib import Path
path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import lift as c,log,exp,exp_j
from math import factorial,comb,gcd,lcm
from energy import fk,divisors
from collections import Counter

def E(p,x):
    a,b=powpair[p]
    return a*(log(x)+c('.55'))+(b-a)*c('3.7')
powpair={2:(c(9)/4,c(4)),3:(c(27)/8,c(8)),5:(c(243)/32,c(32)),
         15:tuple(x*x.root() for x in (c('1.5'),c(2))),
         125:tuple(x*x.root().root() for x in (c('1.5'),c(2)))}
def bounds(b):
    n=exp(b);V=(n*b).root();N=n*c('1.1')
    U=c('.3')*V;X=c('1.44')*V
    a=c('.4')*b;K=c('1.15')*V/b
    ea,j=exp_j(a)
    assert c('1.65')*n+U<X*K
    assert X>1500 and K>100 and K<X and a/X<'.003'
    assert log(log(4*10**9))+c('.55')<'3.7'
    assert exp(c('.003')*log(4*10**9))<'1.07'
    assert c('.4')*(ea-1)/(ea-1-a)<'.42'
    T=E(15,N)+c('1.84')*j+c('7.36')*(ea-1)/X+2
    L=log(5)+(c('.01')*V+T-a*(n/2-U/3)/X)*2/3+E(3,N)/3
    H=log(5)+4*(c('.01')*V+E(125,N))/5+E(5,2*N)/5-4*U/15
    P=(E(2,N)+9*E(2,X))/V
    B=c('1.15')*(1/log(K)+c('3.2')/X)/b
    R=c('1.15')*(log(b)/4-log('1.15')/2)/12
    assert L< -17 and H< -19
    if b<12:assert P<'.235' and B<'.0216' and R>'.0518'
    else: assert P<'.185' and B<'.0198'
    print(V,K,L,H,P,B,R)

def finite():
    Q=Counter()
    for p in fk.inert_primes(5,431):
        h,g=fk.periods(p); H=max(h,g);s=min(h,g);D=lcm(h,g);T=h*g
        if T*T>p**3:continue
        for parity in fk.CLASSES:
            for z,E0 in enumerate(fk.fibre_counts(p,parity)):
                if not z:continue
                pts=fk.fibre(p,parity,z)
                for d in divisors(D):
                    a=gcd(d,H);b=gcd(d,s)
                    if a*a>H or a**3*s>H*H:continue
                    C=Counter((x%gcd(h,d),y%gcd(g,d)) for x,y in pts)
                    total=sum(v*v for v in C.values())*a*b
                    assert (total*H**2)**6*s**6*max(H,s*s)<= (95*T*T)**6*(a*b)**3*H**4
                    Q['tests']+=1
                    Q['nonempty']+=E0>0
                    Q['asym']+=D>H
                    Q['rho>1']+=s*s>H
    print(Q)

if __name__=='__main__':
    assert __debug__
    bounds(log(10**5))
    bounds(c(12))
    assert 3**19*36**20>100**20
    assert 3**9*38**10>100**10
    assert (c('.38')/3+c('.38')/c('.9'))/c('.64')<'1.2'
    assert c('1.1').root()>'1.048'
    for j in range(1,101):
        assert factorial(j)*3**(2*j-2)<=100**j*2**(2*j-2)
    assert log(100)+1+200*log('1.5')<100
    for i,q in enumerate((9,27,37,24,6)):
        assert factorial(i+1)*q<=9**(i+1)
    for r in range(1,50):
        assert comb(r+2,2)**2==sum(w*comb(r-1,i) for i,w in enumerate((9,27,37,24,6)))
    assert c('.235')+c('.0216')-c('.0518')-c('.2225')<'-.017'
    assert c('.185')+c('.0198')-c('.2225')<'-.017'
    B=1/exp(17)/(1-1/exp('.816'))+1/exp(19)/(1-1/exp('.912'))+1/exp(17)/((1-1/exp('.408'))*(1-1/exp('.408')))
    assert B<'.000001'
    print(B)
    finite()
