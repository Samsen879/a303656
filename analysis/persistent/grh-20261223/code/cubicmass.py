"""Here: python3 -I -B -S code/cubicmass.py | cmp - code/receipts/cubicmass.txt"""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict
from math import gcd,lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lowpower import cr,up,N,fk

def table(p,k):
    z=F(1,p)
    t=F(cr(p,4),N)
    assert t**4>=z
    I=F(4,3) if p<=31 else F(2)
    T=z/(1-z)*(1/(1-z)+1+2*t/(1-t))
    G=1/(1-t)+t*t/(1-t*t)
    P=[I*(G*(v+1/(1-t))+T) for v in range(k+1)]
    tab={(0,0):1+I*z/(1-z)*(1+1/(1-z)+t/(1-z*t))}
    # Exponents of second r in the local sum, at most the first r exponent.
    J=[1+sum(t**h+t**(2*h) for h in range(1,v+1)) for v in range(k)]
    for m in range(1,k):
        for h in range(m+1):
            tab[m,h]=I*(sum(t**max(0,j-h)*J[j] for j in range(m+1))+T*t**(m-h))
            assert tab[m,h]<=P[h]
    assert tab[0,0]<=P[0]
    return z,t,I,P,tab

def local(p,k):
    z,t,I,P,tab=table(p,k)
    out=0
    for v in range(k):
        terms=[P[v]**3*t**(k-v)/9]
        for u in range(k):
            terms.append(tab[max(u,v),min(u,v)]**3*t**max(u-v,0)/(9 if u else 1))
        out+=z**v*max(terms)
    ratio=z*F(k+2,k+1)**3
    assert ratio<1
    out+=z**k*P[k]**3/(1-ratio)
    return max(1,out*(1-z)**20)

def euler():
    acc=N*N;small=F(1)
    for p in fk.primes_upto(4096):
        if p==2:continue
        f=local(p,24 if p<=31 else 8 if p<=100 else 4)
        acc=up(acc*f.numerator,f.denominator)
        if p<=149:
            # product over smaller odd primes, at q=p.
            assert small<=F(11,10)*(p.bit_length()-1)
            small*=F(p,p-1)
    print('product up x2^64',acc,'bits',((acc-1)//(N*N)).bit_length(),flush=True)
    assert acc<N*N*2**13
    # Tail bounds, evaluated at t=1/8 by nonnegative coefficients.
    t=F(1,8);z=t**4
    G=1/(1-t)+t*t/(1-t*t)
    T=z/(1-z)*(1/(1-z)+1+2*t/(1-t))
    assert G<=1+2*t and G/(1-t)+T<=1+3*t
    assert 2/(1-z)*(1+1/(1-z)+t/(1-z*t))<=4+3*t
    assert (1+z*(4+3*t))**3<=1+z*(12+10*t)
    assert (2+6*t)**3<=8+103*t
    assert (4+10*t)**3<=9*(8+103*t)
    assert t*(2+6*t)**3<9
    assert (6+14*t)**3<512 and (F(4,3))**3*z<F(1,2)
    assert 1024*t**3<=2 and 10+103+2<=128
    assert F(85,100)**4>F(1,2)
    assert F(128,48)*F(20,3)<26*F(69,100)

def bounds():
    # Bounding constant for one dyadic band of exponents B, cubed.
    r=F(4,3)*(F(1000,69))**2*12**2*2**13*F(201,100)
    assert r**3*F(11,10)**26*2**6*F(2,3)**17<2**90
    assert F(61,69)<F(512,100)
    assert F(9,10)**6>F(1,2) and F(2,3)**3>F(1,4)
    assert 10**2<2**7 and 3*2**4<64
    assert F('0.000001096261885')+F(2,2**34)+F(3,2**40)+F(1,2**42)+F(1,2**32)<F('.0000011')
    for a in (3,4,5,6,8,16,32,64):
        row=[]
        for j in (9,10,12,16,20,24):
            # Exact smallest millionth for the relaxed threshold, floor(log2(a/3)).
            H=min(88+8*j,100+7*j)-F(17,3)*((a//3).bit_length()-1)
            z=(F(4,3)+H/(1<<j))/(2-F(1,a))
            row.append(-(-z*10**6//1))
        print('exponent up x1e6',a,*row)
    print('bounds PASS')

def samples():
    # Literal sum over the w,xi,zeta possibilities of a second period.
    cnt=0
    for p in (3,5,7,11,37,127,4099):
        z,t,I,P,tab=table(p,9)
        for m in range(9):
            for h in range(m+1):
                a=0
                for j in range(23):
                    d=min(m,j)
                    for u in range(j+1):
                        a+=(I if m+j else 1)*z**(j-d)*t**(max(d-h,0)+max(d-u,0))*(1+(u<j)*t**(j-u))
                assert a<=tab[m,h]<=P[h]
                cnt+=1
    H=defaultdict(F);L=defaultdict(F);cfg=defaultdict(set);s=0
    for p in fk.primes_upto(400000):
        if p%4!=3 or p<=5:continue
        h,g=fk.periods(p);D=lcm(h,g);fac=fk.factorize(D)
        q=max(fac);a=fac[q];Q=q**a
        if Q<D//Q:continue
        if h%Q:h,g=g,h
        e=fk.factorize(g).get(q,0)
        x=h//Q;y=g//q**e
        assert h==Q*x and g==q**e*y and e<=a
        w=gcd(x,y);r=x*y//w
        assert Q*r==D and r%q and D//g==q**(a-e)*(x//w)
        val=F(69*(p.bit_length()-1),100*D)
        H[q,a,x]+=val*(y//w);L[q,e,y]+=val*(D//g)
        assert H[q,a,x]<6 and L[q,e,y]<6
        cfg[q,e,y].add((a,x));s+=1
    print('local rows, positions, high, low, multiple high groups for one low',
          cnt,s,len(H),len(L),sum(len(v)>1 for v in cfg.values()))

if __name__=='__main__':
    euler();bounds();samples();print('PASS')
