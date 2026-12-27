#!/usr/bin/env python3
"""From here: python3 -I -B -S code/modulus.py [ .work/full4.bin ]"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
from struct import iter_unpack
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import divisors,fac,fk
from weighted import phi0

def bands(p,h,g,k):
    j=p.bit_length()-1;X=1<<j;M=(p-1)//2
    assert M%h==M%g==0 and p%4==3
    A=M//max(h,g);B=M//min(h,g);C=gcd(A,B)
    xs=X**(k//2-2)
    best=F(1);wit=1;new=F(1)
    for m in divisors(lcm(A,B)):
        u=gcd(A,m);v=gcd(B,m)
        assert lcm(u,v)==m and M%m==0
        val=min(F((u*v)**k),F(xs,m**k))
        if val>best:best=val;wit=m
    # Search all pairs independently of the optimum choice.
    for u in divisors(A):
        for v in divisors(B):
            m=lcm(u,v)
            assert min(F((u*v)**k),F(xs,m**k))<=best
            new=max(new,min(F((u*v)**k),F(xs,(u*v)**k)))
    wn=min(F(A**(3*k)),max(F(1),F((A*B)**(2*k),X**(k-1))))
    both=max(wn,C**(3*k))
    if A**(4*k)<=X**(k-4):assert both<=best**3
    assert best**3>=C**(3*k) or C**(4*k)>X**(k-4)
    return both<=best**3,C**k<=best,wn<=best**3,both<=new**3,wit

def scales():
    for k in range(256,8000):
        v=32*k-1
        assert 2*k+25+32+2**(4*k+3)<2**(4*k+8)
        assert 2**(v//20)>4000*k and 2**(v//10)>10**8*(v+3)
        assert F(1,2)+F(1,2)-2*F(1,k)+F(1,k)==1-F(1,k)
        assert 480<2**10 and 120*10**6<2**27
        assert 2**(v//4)>4*18*9
    print('scale comparisons',8000-256)

def checks():
    ct=Counter();triples=set()
    for j in range(7,16):
        X=1<<j;k=12
        for p in fk.inert_primes(X+1,2*X):
            h,g=fk.periods(p);H=max(h,g);M=(p-1)//2
            A=M//H;B=M//min(h,g);C=gcd(A,B)
            ok,z,n,e,m=bands(p,h,g,k)
            ct['true']+=1
            if not ok:continue
            ct['paid']+=1
            if A**(4*k)>X**(k-4):ct['extra']+=1
            u=gcd(A,m);v=gcd(B,m)
            assert pow(9 if h==H else 25,M//u,p)==1
            assert pow(25 if h==H else 9,M//v,p)==1
            for r in divisors(M//m):
                assert M%(m*r)==0 and phi0(m*r)>=phi0(m)*phi0(r)
                ct['aux modulus']+=1
            D=M//C;t=gcd(h,g)
            assert D**k>=X
            for q in fac(D):
                for d in divisors(D//q):
                    if d**k>X or d%q==0:continue
                    l=lcm(q*d,m)
                    assert M%l==0 and q*d<=l and m<=l
                    triples.add((q,d,l,m,u,v))
                    a=h//gcd(h,d);b=g//gcd(g,d)
                    assert a*b*d*gcd(t,d)==h*g and lcm(a,b)==D//d
                    assert (M**3)**k*X**(k-1)<=2**k*(d**3*(a*b)**2*(A*B)**2)**k
                    ct['conditional']+=1
    mct=Counter(row[0:3] for row in triples)
    for (q,d,l),num in mct.items():
        assert num<=len(divisors(l))**3
        assert F(d*num,phi0(l))<=F(d*len(divisors(l))**4,l)
    print('checks',sorted(ct.items()),len(mct),'merged groups')

def additional(path):
    k=256;ct=Counter();first={};cuts=[]
    for j in range(32):
        a=1
        while (a+1)**(4*k)<=1<<(j*(k-4)):a+=1
        cuts.append(a)
    with open(path,'rb') as f:
        while data:=f.read(1<<22):
            for p,q,h,g in iter_unpack('<4I',data):
                j=p.bit_length()-1;M=(p-1)//2;A=M//max(h,g)
                ct['total']+=1
                if A<=cuts[j]:continue
                X=1<<j;B=M//min(h,g);C=gcd(A,B)
                ct['above']+=1
                if q**48>=X**3*min(A**3,A*B*C)**16:continue
                ct['remains']+=1
                a,z,w,b,m=bands(p,h,g,k)
                lab=('product' if b else 'lcm') if a else 'zero only' if z else 'nonzero only' if w else 'neither'
                ct[lab]+=1
                if lab not in first or p<first[lab][0]:
                    first[lab]=(p,q,h,g,A,B,C,m)
    assert ct['total']==94650316
    print('diagnostic',sorted(ct.items()))
    for lab,v in sorted(first.items()):print(lab,*v)

if __name__=='__main__':
    assert __debug__
    scales();checks()
    if len(sys.argv)>1:additional(sys.argv[1])
