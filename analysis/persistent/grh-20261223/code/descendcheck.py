"""Here: python3 -I -B -S code/descendcheck.py | cmp - code/receipts/descendcheck.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,lcm,prod,isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,divisors,fk
from random import Random

def weight(n):
    return prod((F(4,3) if p<=31 else 2 for p in fac(n)),start=F(1))
def classify(a,b,h,w,v):
    assert 1<=a<=b and a<=v and h<b and 2<w<=h<v
    for t in (a,b):
        for d in sorted(divisors(t),reverse=True):
            if d<=w:break
            if h<d and d*d<=h**3:return 0,d
            if d in fac(t) and d<=v:return 1,d
            if h<d and sum(fac(d).values())==2 and max(fac(d))<=w:return 2,d
    assert a<=h and max(fac(b))>v
    return 3,max(fac(b))
def samples():
    rng=Random(3621)
    tab=[0]*6
    extra=[0]*4
    for i in range(24000):
        h=rng.randrange(101,300)
        assert h**3>31**4
        w=rng.randrange(32,h)
        v=rng.randrange(h+1,h*40)
        a=rng.randrange(1,(h if i%2 else v)+1,2)
        b=rng.randrange((max(a,h+1)|1),h*300,2)
        if i%6==0:
            p=rng.choice([p for p in ps if p<=w and p*p>h])
            b=p*p
            if a>b:a=1
        t,d=classify(a,b,h,w,v)
        M=lcm(a,b)*(rng.randrange(1,51,2) if i%5 else 1)
        D=M//gcd(a,b)
        if D==1:
            assert t!=3
            tab[4]+=1
            continue
        q=max(fac(D))
        if t==3:
            assert d>v and D%d==0 and q>=d
            tab[3+(2 if gcd(a,b)>1 else 0)]+=1
        else:
            tab[t]+=1
            assert M%d==0
            if d*d<=h**3:continue
            assert t==1 or t==2
            if t==1:assert d>31
            else:assert max(fac(d))>31
            r=D//q**fac(D)[q]
            k=weight(r)*(F(4,3) if q<=31 else 1)
            assert k<=t*weight(M//d)
            extra[t-1]+=1
            extra[2]+=int(q<=31)
            extra[3]+=int(t==2 and isqrt(d)**2==d)
    assert sum(tab)==24000 and min(tab[:4]+tab[5:]+extra[:2]+extra[3:])>0
    print('witnesses',*tab,'large',*extra)
    # Explicit small top in the two error cases.
    for q in (3,5,31):
        for d in (101,101*101,7*101):
            M=d*q*q
            assert F(4,3)*weight(1)<=sum(fac(d).values())*weight(M//d)
    print('small top factors PASS')
def segments():
    # Direct Schur row, with all partners in this range and true orders.
    from collections import defaultdict
    ts=(17,13,13,11,9,7,7,7,7,6,5,5,4,3,2,1,1)
    start=5
    at=defaultdict(list)
    for p in fk.primes_upto(1<<18):
        if p%4!=3 or p<1<<start:continue
        M=(p-1)//2
        j=M.bit_length()
        h=M;g=M
        for u in fac(M):
            while h%u==0 and pow(9,h//u,p)==1:h//=u
            while g%u==0 and pow(25,g//u,p)==1:g//=u
        D=lcm(h,g)
        q=max(fac(D))
        if q<=31:continue
        r=D//q**fac(D)[q]
        at[q].append((r,ts[j-start],M))
    Z=F('1.223')*(ts[0]+F('.694')*sum(ts[:18-start]))
    count=0;cross=0
    for q,line in at.items():
        for r,t,m in line:
            s=0
            for y,u,n in line:
                s+=weight(lcm(r,y))*gcd(r,y)*F(u,n)
                count+=1
                cross+=m.bit_length()!=n.bit_length()
            assert s<=Z*weight(r)*len(divisors(r))/(q-1)
    assert cross>0 and count>cross
    print('actual orders, partners, cross',sum(map(len,at.values())),count,cross)
if __name__=='__main__':
    ps=fk.primes_upto(300)[1:]
    samples()
    segments()
