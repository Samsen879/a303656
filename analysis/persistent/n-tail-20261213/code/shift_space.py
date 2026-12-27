#!/usr/bin/env python3
"""Here: python3 -I -B -S code/shift_space.py"""
from math import gcd,lcm,comb
from fractions import Fraction as F
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log

def C(a,b,I):
    v=1
    for j in range(I+1):
        if v>a**I:break
        for r in range(I+1):
            if v<=a**r:yield (r,j)
        v*=b

def near(x):
    return x-(x+F(1,2))//1

def choose(a,b,I,tol):
    A=1;E=[0];sizes=[];assert 1<a<b<a*a
    for r in range(1,I+1):
        A*=a;k=A//a;B=A*tol.numerator//tol.denominator
        W=[];p=b
        while p<=A:W.append(p);p*=b
        E=[h for u in E for h in range(u+((-B-u+k-1)//k)*k,B+1,k)
           if all(abs((h*x+A//2)%A-A//2)<=B for x in W)]
        sizes.append(len(E))
    return sorted(z%A for z in E),sizes

def shift(x,y):
    return x[0]+y[0],x[1]+y[1]

def representations(a,b,I,h,c,P,Q,H,counter):
    g=lambda x:F(b**x[1],a**x[0])
    tab={x:near(g(x)*h) for x in C(a,b,I)}
    assert all(abs(tab[x])<F(1,4) for x in tab)
    assert gcd(c.denominator,a*b)==1
    def theta(x):
        r,j=x
        return near(F(c.numerator*pow(a,-r,c.denominator)*b**j,c.denominator))
    assert (h*c.denominator+c.numerator)%(a**I)==0
    assert all(tab[x]==theta(x)-c*g(x) for x in tab)
    counter['triangle']+=len(tab)
    counter['edge']+=sum(r<2*j for r,j in tab)
    counter['right']+=sum(r==I for r,j in tab)
    def T(U,s):
        return {x:U[shift(s,x)]-U[s]*g(x) for x in U if shift(s,x) in U}
    e=(1,0);f=(2,1)
    for s in [e,f,(3,2)]:
        v=h*g(s);hs=v-tab[s];Z=T(tab,s)
        assert hs.denominator==1
        assert all(near(hs*g(x)-z)==0 for x,z in Z.items())
        for t in [e,f]:
            assert T(Z,t)==T(tab,shift(s,t))
            counter["compose"]+=1
    for op,poly in [(e,P),(f,Q)]:
        Z=[tab]
        for i in poly[1:]:Z.append(T(Z[-1],op))
        assert all(sum(k*z[x] for k,z in zip(poly,Z))==0 for x in Z[-1])
        counter["rec"]+=len(Z[-1])
        if op==e:
            eta=sum(k*tab[(j,0)] for j,k in enumerate(poly))
            eta/=sum(F(k,a**j) for j,k in enumerate(poly))
            assert c==-eta
            hh=sum(k*(F(h,a**j)-tab[(j,0)]) for j,k in enumerate(poly))
            assert hh.denominator==1 and hh%(a**(I-len(poly)+1))==0
    assert all(sum(k*theta((r,j+i)) for i,k in enumerate(H))==0
               for r,j in tab if (r,j+len(H)-1) in tab)
    counter["vertical"]+=sum((r,j+len(H)-1) in tab for r,j in tab)
    assert lcm(*[theta(x).denominator for x in tab])==c.denominator
    return max(map(abs,tab.values()))

def real(counter):
    for L,tol in [(1,7),(2,13),(3,40),(4,30)]:
        a=9**L;b=25**L;q=gcd(a-1,b-1);I=14
        E,path=choose(a,b,I,F(1,tol))
        chars=[F(k,q) for k in (-1,0,1)]
        if L==4:
            assert gcd(a*a-1,b*b-1)==1088 and a%1088==b%1088==33
            chars.extend(F(k,1088) for k in (-33,-1,1,33))
        freq=lambda c:-c.numerator*pow(c.denominator,-1,a**I)%(a**I)
        print("H11",L,q,path,flush=True)
        assert E==sorted(map(freq,chars))
        for c in chars:
            poly=[-1,1] if c.denominator!=1088 else [-1,0,1]
            assert representations(a,b,I,freq(c),c,poly,poly,poly,counter)<=F(1,tol)
            counter["real"]+=1

def examples(counter):
    I=18;q=10**9+7
    for a0,b0,d,k in product([-1,1],[-1,1],[1,2,3,4],[-7,3]):
        a=q+a0;b=3*q+b0;M=q**d
        poly=lambda c:[comb(d,i)*(-c)**(d-i) for i in range(d+1)]
        h=-k*pow(M,-1,a**I)%(a**I)
        representations(a,b,I,h,F(k,M),poly(a0),poly(b0),poly(b0),counter)
        assert gcd(a**2-1,b**2-1)**d%M==0
        counter["model"]+=1
    # Test the excluded translates T_e and T_f directly for every signed small integer.
    for a,b,d in [(9,25,18),(81,625,24)]:
        for t in range(1,2*a):
            v=max(abs(near(F(t*b**j,a**r))) for r,j in C(a,b,d))
            assert v>F(1,8)
            counter["zero tests"]+=1

def scales(counter):
    for m in [1,2,3,10,100,10**3,10**5]:
        w=1;z=1
        while z<2*m:z*=2;w+=1
        J=10**22*(2*m)**3*w*w;R=100*m*J;L=40*m*R
        assert L==10**25*(2*m)**5*w*w
        assert R>10**24*m**4 and R//4>5*J
        assert log(R)+log(8)<F(L,4*m)
        assert R*log(2)+log(16)<F(L,4*m)
        B=10**6*R**8*L
        assert 6*R**2*L*100*R**4<B-1
        counter['params']+=1
    for t in [1,2,3,4,10,500,10**7]:
        w=4*t*t
        assert 2*w*w*log(2)>log(2*w*w+1)+w*log(2*w*w)
        assert log(2)*100*t**4>2*(32*t**4+1)
    for n in range(1,101):
        b=25**(64*n)
        assert log(2*b*log(9).h//10**26)<210*n
        counter["angles"]+=1

if __name__=="__main__":
    counters=Counter()
    real(counters);examples(counters);scales(counters);print(dict(counters))
