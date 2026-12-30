"""Here: python3 -I -B -S code/mixedlayers.py | cmp - code/receipts/mixedlayers.txt"""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from sparsedirections import exactorder

def constants():
    assert 5*3*8<41*3 and F(5,8)+F(15,41)<1
    assert F(5,1<<39)>F(1,1<<37)
    for L,a,z,logZ,count,sm,ta,d,K,goal in (
      (64,F('.75'),F('.211'),F('.62'),F('1.925'),F('.036'),F('.003'),F('.15'),F('1.135'),4),
      (256,F('.92'),F('.148'),F('.37'),F('1.57'),F('.012'),F('.0002'),F('.2'),F('.871'),3)):
        assert z**a.denominator*2**(3*a.numerator)>=1
        R=(1-z)*(1-z*z)**4*(1-z**3)
        assert R**logZ.denominator*2**logZ.numerator>=1
        assert F('1.00001')<a*F('.693')*count
        assert F('.45')**4<F('.00001')**4*2**L
        cut=2**int((1-a)*L)
        assert F(6*L*(L.bit_length()-1),cut)<sm
        assert F(12*(L+1),L**3)<ta
        assert F(L,cut)+F(L,2**L)+(1-d)/a<K
        assert F(37+2*(L+1)+3*L,2**L)*L<F('.001')
        total=logZ*count+sm+ta+F(3,2)+K+F('.001')
        assert total<goal
        assert (F(1,2)-F(goal,L)-(1+2*d)/3)*L > d/a+F(2*L,1<<L)
        print('L, lg-loss times L upper x1e6',L,int(10**6*total)+1)
    L=512
    for alpha,k in [(F('1.06'),1),(F('1.20'),2),(F('1.36'),3)]:
        assert alpha*(1-F(k,10))<=F('.96')
        assert alpha*k<=F('4.08')
    assert F(134,2**20)*F(3,4)+F(12*(L+1),L**4)<F('.0001')
    assert 2**12*3**25>4**25
    assert F('.498')*F('.9')-F('.0001')-F('.0021')-F('.445')>=F('.001')
    assert (F('.5')-F('.498'))*2**L>F('4.08')*L
    assert F(37+2*(L+1)+F('4.08')*L,2**L)<F('.001')
    assert F(6*9,L)<F('.3') and L**4<2**L
    assert F(20,27)+F(12*(L+1),L**3)<F('.75')
    assert F('1.07')+F('.75')+F('.001')<2
    print('budget, s and endpoints PASS')

rays=((1,0),(0,1),(1,1),(1,-1))
def idx(p,M,l,t,ray):
    a,b=ray
    x=pow(9,a,p)*pow(25,-b,p)%p
    a=0
    while a<t and pow(x,M//l**(a+1),p)==1:a+=1
    return a

def tries(p,l,t,C):
    M=(p-1)//2
    n=[idx(p,M,l,t,v) for v in rays]
    c=0
    while C%l==0:c+=1;C//=l
    assert c==min(n[:2]) and min(n)>=c
    d=max(n)-c
    return c,d,n.index(max(n)),t-c-d

def packets(p,fac,C):
    out=[]
    for l,t in fac.items():
        u,v,k,w=tries(p,l,t,C)
        block=[]
        for c,d,e in product(range(u+1),range(v+1),range(w+1)):
            # Include non-prefix combinations as an additional check.
            block.append((l,c,d,e,k))
        out.append(block)
    return product(*out)

def validate(p,tup):
    M=(p-1)//2
    m=prod(l**(u+v+w) for l,u,v,w,k in tup)
    assert M%m==0
    size=1;gen=[]
    for l,c,d,h,k in tup:
        if c:gen.extend([(m//l**c,0),(0,m//l**c)])
        if d:
            a,b=rays[k];f=m//l**(c+d)
            gen.append((a*f,-b*f))
        size*=l**(2*c+d)
    for a,b in gen:
        assert pow(9,a*((p-1)//m),p)*pow(25,b*((p-1)//m),p)%p==1
    # Compute index in Z^2 by minors, without CRT or a choice of generator.
    v=gen+[(m,0),(0,m)]
    d=gcd(*(a*y-b*x for i,(a,b) in enumerate(v) for x,y in v[:i]))
    assert d*size==m*m
    E=m*size
    assert E==prod(l**(3*c+2*r+h) for l,c,r,h,k in tup)
    return E, len(gen)

def local():
    x=y=z=w=0
    best=(0,0,())
    # Small windows only test the algebraic construction, not a tail bound.
    for p in fk.inert_primes(11,1<<15):
        M=(p-1)//2;h,g=fk.periods(p)
        C=M//lcm(h,g);fac=fk.factorize(M)
        x+=1
        for tup in packets(p,fac,C):
            E,n=validate(p,tup)
            y+=1
            if len(set(k for l,c,d,e,k in tup if d))>=2:
                z+=1
                if any(c for l,c,d,e,k in tup) and any(e for l,c,d,e,k in tup):
                    w+=1
                    best=max(best,(E,p,tup))
    print('primes, packets, different rays, all three levels',x,y,z,w)
    print('mixed example',best)
    assert z>0 and w>0

def finite():
    j=2048;m=3**646;X=1<<j
    assert X//2<m*m<X and (j+1)**(12*j)<2**(19*11**4)
    A=B=1
    for l in fk.primes_upto(j):
        if l==2:continue
        a=0;b=65536
        while b>a+1:
            v=(a+b)//2
            if v**11*l**3>=65536**11:b=v
            else:a=v
        assert b**11*l**3>=65536**11
        A*=65536**12
        B*=(65536-b)*(65536**2-b**2)**4*(65536**3-b**3)
    assert A<(B<<176)
    Q=m*5
    R=(1<<39)*j*(j+1)*(1<<19)*(1<<176)*3**((646*3+10)//11)
    assert Q>(R<<489) and Q>(R*j*j*5<<465)
    for n in (2802785,2804027,2805845):
        # Prime certificates independently replayed in sparsedirections.py
        M=n*3**1278;p=2*M+1;div=[3]+list(fk.factorize(n))
        assert X<p<2*X and M%m==0 and 2**(1+len(div))<=j*j
        h,g=[exactorder(a,p,M,div) for a in (9,25)]
        assert M//lcm(h,g)<=5
    print('j, m exponent, Euler lg upper, K C times credit lower exponent',j,646,176,489)

if __name__=='__main__':
    constants()
    local()
    finite()
    print('PASS')
