"""Here: python3 -I -B -S code/smallquotient.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,isqrt,prod,lcm,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from allowance import rational_mask
from moments import fk,fac,divisors,expbounds

def euler():
    m=2**20; Q=2**96
    sv=bytearray([1])*(m+1)
    for p in range(2,isqrt(m)+1):
        if sv[p]:sv[p*p::p]=bytes(1+(m-p*p)//p)
    n=0
    y=Q
    for t in range(3,m,2):
        if not sv[t]:continue
        n+=1
        z=isqrt(isqrt(t*Q**4))
        assert z**4<=t*Q**4<(z+1)**4
        a,b=(4,3) if t<=31 else (2,1)
        u=2*a*a*t*z**3*Q**5
        v=b*b*(t-1)*(z**3-Q**3)*(z**5-Q**5)
        y+=(y*u+v-1)//v
    assert y<219*Q
    assert F(8*m,m-1)/(1-F(1,2**15))/(1-F(1,2**25))<9
    assert expbounds(F(36,32))[1]<4
    assert 4*219<2**10
    print('euler',n,'up x2^96',y,'PASS')

def constants():
    L=262;j=1<<L;k=L.bit_length()
    delta=F(2**13*(L+1),j)
    assert 4*L+8192*(L+1)<F('.000001')*j
    assert 4*delta+F(1,j)<F('.000001')
    assert L+6<j*F('.00001')
    assert F(40,3*693)*1000<20 and 20<32
    for r,A,g,H,bits,c,h,m,ab in [(2,'2.01',4,'.200001',8,144,8,19,2),
                                     (1,'3.1',4,'.300001',12,132,2,11,1)]:
        assert F(H)/g<F('.096') and F(H)/F(A)+F('.400002')<F('.49999')
        q=bits+h+5+1+1+ab+10+m
        assert F(1,262*2**(c-q))<F(1,2**97)
        def slope(t):return F(8,5)*(r*t-2*t.bit_length()-c)
        assert 0<slope(L)==min(slope(i) for i in range(L,4097))
        print('row',r,'bits',q,'slope at 262 and 512',slope(L),slope(512))
    w=F(1,2**94*(L+1)**2)
    s,e=rational_mask(L);beta=(F(1,4)+w+e)/(1-s)
    assert 2**16*F(L+1,j)<w<F(1,2**110)
    assert beta<F('.251052377')
    assert F(1,4)+w+beta-F(1,2)<F('.001053')
    assert 2*beta+F(1,4)+w-F(1,2)<F('.252107')
    assert F('.751')/F('6.25')+3*F('.126')<F('.49999')
    assert 1-F('.248947')<F('.752') and F('.75')+w<F('.751')
    assert F(1,8)-w/2-F('.002')/2>F('.12')
    assert 2**49*(F(1,262*2**94)+F(6,j))<F(1,2**53)
    assert F('1.4')/2**20+F('.00000007')+F(1,2**209)+F(1,2**53)<F('.00000141')
    print('beta x1e15 up',ceil(beta*10**15),'costs PASS')

def test():
    stats=Counter()
    for p in range(7,125000,4):
        if not fk.is_prime(p):continue
        M=p//2;h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g)
        q=fk.top_prime(p);r=D
        while not r%q:r//=q
        A,B=M//h,M//g
        k=D//n
        assert M==lcm(A,B)*n and not D%r
        for t in (3,7,13,29,97):
            def small(a):return prod(b**e for b,e in fac(a).items() if b<=t)
            d=lcm(small(A),small(B))
            kr=prod(b**e for b,e in fac(k).items() if b>t and b!=q)
            assert not (d*n*kr)%r
            stats['cover']+=1
            if gcd(d,n)>1:stats['overlap']+=1
            if kr>1:stats['outside']+=1
        for u in divisors(A):
            for v in divisors(B):
                m=lcm(u,v)
                assert not M%(m*n)
                stats['n split']+=1
                if gcd(m,n)>1:stats['non-coprime']+=1
        for u in divisors(gcd(A,B)):
            assert not M%(u*D)
            stats['D split']+=1
            if gcd(u,D)>1:stats['zero non-coprime']+=1
    print('integer checks',sorted(stats.items()))
if __name__=='__main__':
    euler()
    constants()
    test()
