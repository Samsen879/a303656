"""Here: python3 -I -B -S code/layershape.py | cmp - code/receipts/layershape.txt"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil,isqrt,gcd,lcm,prod,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spread import fk
smax=20
choices=[(1,-8),(2,-3),(4,F(-9,8)),(8,F(-1,4)),(16,F(1,16)),(32,F(1,4)),(64,F(3,8))]
def constants():
    l=sum(2*F(1,3)**(2*i+1)/(2*i+1) for i in range(12))
    r=2*F(1,3)**25/25/(1-F(1,9))
    assert F(693147180,10**9)<l<l+r<F(693147181,10**9)
    assert 10*(l+r-F(693147180,10**9))+r<F(1,10**8)
    assert sum(F(11,10)**i/factorial(i) for i in range(10))>3
    assert F(11,10)/F('.693')+F(1,900)<F('1.6')
    assert 800*F('.693')>554 and 1600*F('.694')<1111
    assert F('6.4')*(5+F('.4')*1419)*1000<2**200
    assert 19*(F(1,2)+F(1,554))<F('9.55')
    assert 2*F('.6')*F('1.6')*F('9.55')<19
    assert 4/F('.47')**2+F('.001')<19
    assert 13*(F(1,2)+F(1,554))<F('6.53')
    assert F('1.01')*(F('.694')+F(1,800))<F('.71')
    assert 7**4<2*6**4 and (F('6.53')/554)**2*F('.71')*7*2**10<1
    assert F('1.415')/(2*2047**2)+F(8,2**27)+F(7,2**80)+F(1,2**167)<F(1,2**22)
    assert 2*23**4<3*22**4
    print("analytic constants ok")
def coeffs():
    # local indices e_1,e_2 including zeros on one axis, excluding the origin
    L=[(i,k) for i,k in product(range(smax+1),repeat=2) if i+k]
    x=Counter(2*max(i,k)+min(i,k) for i,k in L)
    yz=[Counter(),Counter()]
    for i,k in L:
        for j,h in L:
            m=min(i,j)+min(k,h)
            e=2*(max(i,j)+max(k,h))-min(i,k)-min(j,h)
            assert e==2*(max(i,k)+max(j,h)-m)+min(i,k)+min(j,h)
            assert e>=2*max(i,k,j,h)
            yz[int(m>0)][e]+=1
    assert min(x)==2 and x[2]==2 and yz[1][2]==3 and not yz[0][2]
    print('local nonzero pairs, no common, common',len(L)**2,*[sum(m.values()) for m in yz])
    return x,*yz
def poly(z,d):
    out=0
    for i in range(max(d),-1,-1):
        out=out*z+d[i]
    return out
def at(z,I,abc):
    x,y,v=(poly(z,u) for u in abc)
    # 1/z^2 upper variables are fractions, all power series have positive coefficients
    m=smax+1
    tr=2*(m+1)**4*z**(2*m)
    J=1/(1-z*z)
    a=z*z*J*J
    c=J*J*I
    b=c*(x+tr)
    # L=1+U/a0+V/a0^2
    return 2*(a+b),a*a+2*a*b+c*c*(y+v/I+tr)
def logu(z,upper):
    assert 1<=z<=1024
    k=0
    while z>=2:
        k+=1;z/=2
    x=(z-1)/(z+1)
    lo=sum(2*x**(2*i+1)/(2*i+1) for i in range(12))
    return lo+k*F(693147180,10**9)+(F(1,10**8) if upper else 0)
def sqrtup(p):
    B=10**9
    return F(1+isqrt(B*B//p),B)
def logterms(abc):
    # Reduce the denominator before larger powers. Upper rounding after each local Euler factor.
    B=10**10
    rows=[]
    for p in fk.primes_upto(10000):
        if p==2:continue
        u,v=at(sqrtup(p),F(4,3) if p<=31 else F(2),abc)
        rows.append((p,F(ceil(B*u),B),F(ceil(B*v),B)))
    U,V=at(F(1,100),F(2),abc)
    a=ceil((U-F(10,10**4))*10**6)
    b=ceil((V-F(6,10**4))*10**6)
    print('tail coefficients',a,b)
    for t,lam in choices:
        rho=F(10,t)+F(6,t*t)
        add=0
        for p,u,v in rows:
            w=logu(1+u/t+v/(t*t),True)
            # log(1-1/p) <= -1/p-1/(2 p^2)
            s=w-rho*(F(1,p)+F(1,2*p*p))
            add+=ceil(s*10**8)
        s=F(add,10**8)+F(a*t+b,50*t*t)
        de=1-rho-2*lam
        assert de>0
        # 2^(-de) <= 1/(1+.69 de); denominator <= (1+.69 de) / (.69 de).
        geo=1+F(100,69)/de
        # upper bound for log2 of the squared norm coefficient
        # 19/554 < 2^-4, 1111 < 2^10.125
        assert 19*16<554 and 1111**8<2**81
        s=F(ceil(1000*max(s,0)),1000)
        m=-4+F(81,8)*rho+s/F(693,1000)+(ceil(geo).bit_length())
        r=ceil(m/2)+28
        assert 2*(r-28)>=m and r==[108,62,44,36,32,30,30][t.bit_length()-1]
        print('row',t,lam,rho,de,ceil(1000*s),ceil(1000*m),r)
def cross():
    # Directly sum over e1,e2,b and recover the factorization by local data.
    H=lambda d:F(prod((F(4,3) if p<=31 else F(2)) for p in fk.factorize(d)))
    J=lambda d:F(prod(F(p,p-1) for p in fk.factorize(d)))
    A=[]
    for b in range(1,40,2):
        for i in range(1,b+1):
            if b%i:continue
            for k in range(1,b+1):
                if b%k:continue
                A.append((b,i,k,lcm(i,k),gcd(i,k),fk.factorize(b),fk.factorize(i),fk.factorize(k)))
    z=x=0
    for b,i,k,d,n,B,E,G in A:
        for c,j,h,r,m,C,U,V in A:
            z+=1
            R=(H(d)*H(r)*J(b)*J(c)*gcd(i,j)*gcd(k,h)/H(gcd(d,r))/(b*c))**2/(n*m)
            D=(H(d)*H(r)*J(b)*J(c)/(b*c))**2/(n*m)
            local=1
            for p in set(B)|set(C):
                a,e,f=B.get(p,0),E.get(p,0),G.get(p,0)
                g,u,v=C.get(p,0),U.get(p,0),V.get(p,0)
                K=min(e,u)+min(f,v)
                L=H(p)**(int(e+f>0)+int(u+v>0))
                if K:L/=H(p)
                T=J(p)**(int(a>0)+int(g>0))
                local*=F((L*T)**2,p**(2*(a+g-K)+min(e,f)+min(u,v)))
            assert D<=local and R<=local
            x+=int(R<D)
    print('geometry',len(A),z,'larger diagonal product',x)
if __name__=='__main__':
    constants()
    logterms(coeffs())
    cross()
