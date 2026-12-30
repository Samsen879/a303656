"""Here: python3 -I -B -S code/tilted.py | cmp - code/receipts/tilted.txt"""
from fractions import Fraction as F
from math import factorial, comb, prod, lcm, gcd, ceil
from pathlib import Path
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds, expbounds, fk


def constants():
    lo,hi=logbounds(2)
    assert F('.69')<lo<hi<F('.7') and 29<42*lo and 42*hi<30
    L0=42*lo
    assert (6+F(1,42))<F('6.1') and 4+logbounds(3)[1]/L0<F('6.1')
    assert (1+F('6.1'))/3<3
    assert 3+(3*L0+logbounds(30)[1])/2<2*L0
    assert F('1.36')*(1+L0/2)<L0
    assert F(2*2**256,2**256-1)<F('2.01')
    assert 10*F('2.01')<21 and 21**3*F('2.01')**4<56**3
    assert 2**(4*63)*3<2**256 and 2**(6*42)*2<2**256
    R=F(9,2)
    assert (1+R*R)*(4/R)**4<16
    assert R*(128*lo-1)>1 and expbounds(F(5))[1]<150
    assert 16*2*3*5*150//2==36000 and 36000*4<2**18
    assert 2**18*56<=2**24 and expbounds(F(1))[0]*96>256
    z=F(1,256)
    total=0
    for i,(sigma,beta,gamma,fac) in enumerate([
             (F(1,2),F(5,2),F(1),2),(F(5,6),F(27,10),F(4,3),80)]):
        assert (2*beta-sigma)**2<R**2+sigma**2<25
        N=256*(beta-gamma-1-2*z)
        assert N==[F(126),91+F(13,15)][i]
        cost=F(2**24*96*257*fac,2**int(N))
        print('type',i,'exponent',N,'cost ceil x2^90',ceil(cost*2**90))
        total+=cost
    assert 2*F(5,2)**4<80 and total*2**46<1
    print('truncation total ceil x2^60',ceil(total*2**60),'limit',2**14)
    assert F(1,2**42)+F(2,2**46)<F(256,10**15)<F(423356,10**18)
    assert F('12.2')/lo<18 and (L0+logbounds(30)[1])/lo<2*L0
    assert 2*(6+lo-logbounds(6)[1]-1)>6
    assert 42*F(13,14)==39 and 63*(F(5,3)-F(1,14))>=100
    for U,q in [(1,19),(29**4,58)]:
        c=F(18*21*8**3,2**39)*F(3,2)**3/U**2
        d=F(18*56*8**3,2**100)*F(7,4)**12*F(11,8)**3/U**3
        assert (c+d)*2**q<1
        print('unsubtracted powers, min U',U,'ceils x2^80',ceil(c*2**80),ceil(d*2**80))
    assert 7*21*4*3==1764 and F(900,2**42)+900+60+2<1000
    assert F(256)*(F(1,6)-F(1,60))>38 and F(63,12)>5
    assert F('.101610323554')+F(1,2**20)<F('.101611277229')
    a=F(1764*1000,2**42)
    b=F(168*2*3**4*31,2**43)
    assert (a+b)*2**20<1
    print('pole ceils x2^48',ceil(a*2**48),ceil(b*2**48))


def sphere():
    # Projected z coordinate and azimuthal mean vs rotation of the sphere.
    count=0
    for r in range(33):
        for i in range(r+1):
            j=r-i
            az=F(comb(2*i,i),4**i)
            z=sum(F((-1)**k*comb(i,k),2*j+2*k+1) for k in range(i+1))
            rot=F(comb(r,i),factorial(2*r+1))
            assert az*z==rot*factorial(2*i)*factorial(2*j)
            count+=1
    # Expanding the tilted smoothing measure cancels the real exponential
    # at every degree, before integration against the sphere or the boxes.
    tests=0
    for sigma in (F(1,2),F(5,6)):
        for y in (F(0),F(9,2),F(5),F(13)):
            for n in range(17):
                q=0
                for a in range(n+1):
                    for b in range(0,n-a+1,2):
                        c=n-a-b
                        q+=F(factorial(n),factorial(a)*factorial(b)*factorial(c))*(
                            sigma**a*(-sigma)**c*y**b*(-1)**(b//2))
                assert q==(0 if n%2 else y**n*(-1)**(n//2))
                tests+=1
    print('sphere mixed moments',count,'tilt identities',tests)


@cache
def divisors(n):
    out=[1]
    for p,b in fk.factorize(n).items():
        out=[v*p**a for v in out for a in range(b+1)]
    return tuple(sorted(out))


@cache
def I(m):
    return prod((F(4,3) if p<=31 else F(2) for p in fk.factorize(m)),start=F(1))


def primes():
    labels=rows0=rows1=ties=both=0
    for p in fk.primes_upto(2**17):
        if p<=5 or p%4!=3:
            continue
        h,g=fk.order(9,p),fk.order(25,p)
        D=lcm(h,g)
        q=fk.top_prime(p)
        assert q==max(fk.factorize(D))
        K=(F(4,3) if q<=31 else F(1))*I(D//q**fk.factorize(D)[q])
        M=(p-1)//2
        assert K<=I(D) and M%D==0
        labels+=1
        for i in (0,1):
            u,v=(M//h,M//g) if i else (M//D,M//D)
            b,m=gcd(u,v),lcm(u,v)
            t=m//b
            Y=M//m
            assert b==M//D and b*m==u*v and D==Y*t
            rad=prod(fk.factorize(Y))
            chosen=[d for d in divisors(rad) if d*d<=Y]
            ties+=int(len(chosen)*2==len(divisors(rad)))
            assert K<=I(t)*I(Y)<=2*I(t)*len(chosen)
            assert all(M%(m*d)==0 and 2*m*d*d<p for d in chosen)
            assert pow(9,(p-1)//u,p)==pow(25,(p-1)//v,p)==1
            if i:
                rows1+=len(chosen)
                if (m*b)**2>M:
                    assert p<=3*m*m*b*b
                    both+=int(p<2*b**6)
            else:
                rows0+=len(chosen)
    print('inert labels, chosen d by type, exact halves, both size cuts',labels,rows0,rows1,ties,both)
    assert min(labels,rows0,rows1,ties,both)>0


def euler():
    # Small moduli only. Evaluate prime-power congruences in two ways.
    check=0
    for a in range(3,401,2):
        for s in range(1,26,2):
            cnt=sum(pow(x,s,a)==1 for x in range(a))
            assert 1<=cnt<=s**len(fk.factorize(a))
            check+=1
    print('odd residue root counts',check)
    ps=fk.primes_upto(4001)
    seen=both=one=small=large=even=0
    for a in range(3,80,2):
        for s in range(1,10):
            for p in ps:
                if s>1 and p>223:
                    break
                if p<=5 or a%p==0 or pow(p,s,a)!=1:
                    continue
                k=p**s
                h,g=fk.order(9,p),fk.order(25,p)
                for u in divisors(a):
                    for v in divisors(a):
                        m=lcm(u,v)
                        if prod(fk.factorize(a//m))!=a//m:
                            continue
                        prime=(pow(9,(k-1)//u,p)==1 and pow(25,(k-1)//v,p)==1)
                        with_i=prime and k%4==1
                        diff=int(prime)-int(with_i)
                        assert diff==int(p%4==3 and s%2 and (k-1)%(u*h)==0 and (k-1)%(v*g)==0)
                        if s==1:
                            M=(p-1)//2
                            assert diff==int(p%4==3 and M%a==0 and M%(h*u)==0 and M%(g*v)==0)
                        seen+=1
                        both+=int(with_i)
                        even+=int(not s%2)
                        if diff:
                            assert s%2
                            one+=int(s==1)
                            small+=int(s>=3 and p<a)
                            large+=int(s>=3 and p>=a)
    assert min(seen,both,one,small,large,even)>0
    print('Euler identities, both split, inert first, higher below/above modulus, even',seen,both,one,small,large,even)


if __name__=='__main__':
    constants()
    sphere()
    primes()
    euler()
    print('PASS')
