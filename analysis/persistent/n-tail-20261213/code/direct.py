#!/usr/bin/env python3
"""Here: python3 -I -B -S code/direct.py"""
from pathlib import Path
from fractions import Fraction as F
from math import prod,gcd,lcm,log
from itertools import product
from decimal import Decimal as D,getcontext
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
Y=2*10**9;Q0=21082
R=F(39,50);U=F(391,500)
def delta(q):
    return F(1,4) if q<=31 else F(1,2)
def rho(q,k):
    if k==1:return F(3,8) if q>=Q0 else F(0)
    j=k.bit_length()-1
    return (F(2,125) if q>=Q0 else delta(q)/500)/(2**j*j*(j+1))

def zbound(q,k):
    L=q**k;r=rho(q,k);a,b=r.as_integer_ratio()
    C=4*L*(q-1)*693
    D0=2*q*1000*b
    m=L*a
    vals=[(0,0)]
    for i in range(1,L.bit_length()//2+1):
        if b*4**i>m:break
        vals.append((C*i*(m-b*4**i)//D0,i))
    return max(vals)

def cut(q,k):
    return max(Y,9*q*q//2,zbound(q,k)[0])

def checkAp(q,k):
    z,i=zbound(q,k)
    L=q**k
    if k==1:z=max(z,9*q*q//2)
    assert z<10**23 and fk.is_prime(q)
    vals=range(1,(z-1)//(2*L)+1,2)
    assert len(vals)<200000
    primes=[1+2*L*n for n in vals if fk.is_prime(1+2*L*n)]
    assert all(p%4==3 for p in primes)
    assert len(primes)<=L*rho(q,k)
    use=0
    for p in primes:
        h=fk.order(9,p);g=fk.order(25,p)
        if max(fk.factorize(lcm(h,g)))==q and lcm(h,g)//L%q and lcm(h,g)%L==0:
            assert L<=max(h,g)
            use+=1
    print('AP',q,k,z,i,len(vals),len(primes),use,'bound',int(L*rho(q,k)))

def selberg():
    # Nontrivial interval origin, including q=3,5. No assumption on top.
    cases=0
    for q,k,z in product((3,5,7,13,23,31),(1,2,3,6),(2,4,8,16,32)):
        L=q**k
        if z>2*L:continue
        G=sum(F(1,prod(p-1 for p in fk.factorize(d))) for d in range(1,z+1)
              if gcd(d,2*q)==1 and all(e==1 for e in fk.factorize(d).values()))
        assert G>=F(693*(z.bit_length()-1)*(q-1),2000*q)
        for H in [211,5717]:
            primes=sum(fk.is_prime(1+2*L*m) for m in range(1,H+1,2))
            assert primes<=F(H,2)/G+z*z
            cases+=1
    print('Selberg AP',cases,'PASS')

def constants():
    assert ((Q0-1)**2*9)//2<Y<=Q0**2*9//2
    assert max(abs(sum(gcd(j+k,15)==1 for j in range(v))-F(8*v,15)) for k in range(15) for v in range(15))==F(4,3)
    assert 64*(F(4,3)+F(8,15))<128
    assert prod(F(p-1,p) for p in (3,5,7,11,13,17,19,23))*F(9,8)+F(129,Q0)<F(3,8)
    assert F(798137,10**6)+F(44,1000)/(1-U)<1
    assert 1-U==F(109,500) and U-R==F(1,500)
    assert F(4451445479720493,10**18)+F(39548554520279507,10**18)==F(11,250)
    for q in (3,31,37,21081,21082,21089):
        b=F(2,125) if q>=Q0 else delta(q)/500
        assert rho(q,1)+b==(U if q>=Q0 else U-R)*delta(q)
        for j in range(1,20):
            assert rho(q,1<<j)*(1<<j)==b*(F(1,j)-F(1,j+1))
    trials=0
    for de,x in product([F(1,2),F(1,4)],[F(i,25) for i in range(26)]):
        for t in (F(0),R):
            for y in map(lambda i:F(i,75),range(151)):
                a,b=max(0,x+(U-t)*de+y-de),max(0,x-t*de)+y**2/(4*(1-U)*de)
                assert a<=b
                trials+=1
    getcontext().prec=50
    ln2=D(2).ln();v=D(1024)
    assert D('.693')<ln2<D('.694')
    assert (D(2000).ln()+3*(v/ln2).ln()+v.ln()+2*ln2)<D('.04')*v
    assert 2*D('.48')*D('.693')/D('.694')*(1-1/v)>D('.952')
    for q,k in [(3,1000),(5,1000),(31,500),(21089,116),(30011,100),(1000000007,50)]:
        L=q**k;l=D(L).ln()
        r=rho(q,k)
        z,i=zbound(q,k)
        c=D(z)/(D(q-1)/D(q)*(D(r.numerator)/D(r.denominator))*D(L)**2*l)
        assert l>=1024 and c>D('.95')
    print('budget inequalities',trials,'PASS')
if __name__=='__main__':
    constants();selberg()
    for q in [21089,21101,30011,65537]:
        checkAp(q,1)
    for q,k in [(3,16),(5,11),(7,9),(11,7),(37,4)]:
        checkAp(q,k)
    for q,k in [(3,21),(3,50),(5,10),(97,7),(21089,1),(21089,2),(1000000007,1)]:
        print('true cutoff',q,k,cut(q,k))
