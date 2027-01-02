"""Here: python3 -I -B -S code/sparsedirections.py | cmp - code/receipts/sparsedirections.txt"""
from fractions import Fraction as F
from math import gcd,lcm,ceil
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from anglediagonal import Point
from rarejoins import angle

def constants():
    V=41*F('.693')
    assert F('1.296')*(1+V/2)<V
    c=1/(2*V)+F('.725')+F('4.5')*(3+F('4.1')/V)
    assert c<15
    p=F('.000054398815413940')+F('.102')/(1<<27)+F(150,1<<39)
    assert p<F('.000054399849')<F('.0000544')
    print('coefficient, total upper x1e18',ceil(c*10**18),ceil(p*10**18))
    assert 2048*(F('.5')-F('.445')-F(1,64))>32+4*11
    assert 2048*F('.039375')*F('.693')>4
    # Use 2^(-.06*512)<2^-30 and 2^(-.0375*512)<2^-19.
    L=512
    assert F(L,1<<L)+F(L,1<<30)+1/F('.94')<F('1.07')<F('.0021')*L
    assert (1-F('0.55')*F('.3'))**10*8>1
    assert F('.693')*F('.55')*F('.7')*4>1
    assert F('.405')*L/(1<<L)+F(32,1<<19)<F('.0001')
    for a,s,k in ((F('1.35'),F('.30'),6),(F('1.2'),F('.20'),4),(F('1.1'),F(1,8),4)):
        assert a*s<=F('.405') and a*(1-s)<=F('.9625')
        assert 4/s<=32 and s/k+F('.0001')+(F('.02')if k==4 and s==F(1,8)else 0)<=F('.05135')
    assert F('.445')+F('.05135')+F('.0021')+F('.00155')==F('.5')
    assert F('.00155')*(1<<L)>36+2*L
    assert 4*F(9,L)<F('.071') and F(L**2,1<<L)+F(1,9)<F('.5')
    assert F(9,2)-F('1.57')==F('2.93') and F('2.93')*(1<<L)>L*(36+2*L)
    print('constants PASS')

def ray(p,h,g,d,e):
    x=Point(p,h,g,d,0,0)
    flip,a=angle(x,e,3)
    i,w=(1,a) if flip else (a,1)
    assert gcd(i,w,e)==1 and pow(9,i*(d//e),p)==pow(25,w*(d//e),p)
    return i,w

def split(p,m,s,e,v):
    i,w=v
    assert (p-1)%(2*m)==0 and m%(s*e)==0 and gcd(i,w,e)==1
    b=(p-1)//(s*e)
    return (pow(9,e*b,p)==pow(25,e*b,p)==1 and pow(9,i*b,p)==pow(25,w*b,p))

def short():
    e=3**7;m=e*e;X=1<<41
    first=(X//(2*m)+1)|1
    weights=[Counter()for _ in range(3)]
    primes=[]
    for k in range(first,(X-1)//m+1,2):
        p=2*k*m+1
        assert X<p<=2*X and p%4==3
        if not fk.is_prime(p):continue
        h,g=fk.periods(p)
        d=lcm(h,g);c=(p-1)//(2*d)
        primes.append((p,h,g,d,c))
        if d%e:continue
        i,w=ray(p,h,g,d,e)
        for j in range(3):
            s=3**j
            if c%s==0 and d%(m//s)==0:
                assert split(p,m,s,e,(i,w))
                weights[j][i,w]+=1
    print('fixed m, j, inert primes at m',m,41,len(primes))
    for j,tab in enumerate(weights):
        assert tab
        s=3**j
        v,hits=max(tab.items(),key=lambda x:(x[1],x[0]))
        direct=sum(split(p,m,s,e,v)for p,*_ in primes)
        assert direct>=hits and direct<=15*X/min(m*s*s*e,1<<20)
        print('s, labels, directions, i w, peak, split',s,sum(tab.values()),len(tab),*v,hits,direct)

def exactorder(a,p,m,div):
    d=m
    assert pow(a,d,p)==1
    for b in div:
        while d%b==0 and pow(a,d//b,p)==1:d//=b
    assert all(pow(a,d//b,p)!=1 for b in div if d%b==0)
    return d

def large():
    # Primality certificate with the known large factor 3^1278 in p-1.
    j=2048;X=1<<j;f=3**1278;small=fk.primes_upto(5000)
    first=(X//(2*f)+1)|1
    found=0
    for n in range(first,first+20000,2):
        if n%3==0:continue
        M=n*f;p=2*M+1
        assert X<p<2*X and f*f>p and p%4==3
        if any(p%q==0 for q in small):continue
        if pow(2,p-1,p)!=1 or gcd(pow(2,(p-1)//3,p)-1,p)!=1:continue
        div=[3]+list(fk.factorize(n))
        h,g=[exactorder(a,p,M,div)for a in (9,25)]
        d=lcm(h,g);c=M//d
        e=3**10;m=3**637
        assert m*m<X<=(m*e)**2 and d%m==0
        v=ray(p,h,g,d,e)
        assert split(p,m,1,e,v)
        assert 2**(1+len(div))<=j*j and c**200<=X**89
        assert 4*e//3<=1<<(j//64)
        print('j, n, C, M/h, M/g, i w',j,n,c,M//h,M//g,*v,flush=True)
        found+=1
        if found==3:return
    raise ValueError('large sample incomplete')

if __name__=='__main__':
    constants()
    large()
    short()
    print('PASS')
