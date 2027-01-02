"""Here: python3 -I -B -S code/radialhaar.py | cmp - code/receipts/radialhaar.txt"""
from fractions import Fraction as F
from math import prod,ceil
from functools import cache
from collections import defaultdict,Counter
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialmarkov import invI,mass,norm,fk,split
@cache
def param(l,z):
    t=F(1,l-1);i=1/invI(l);x=F(1,l)
    return x,i,t,i*(1+t)*x**z,(2-z*i)*t
@cache
def T(l,z,h):
    if h==z==0:return norm(l)
    x,i,t,U,s=param(l,z)
    return U*x**h*(h+1+s)
@cache
def R(l,z,h):
    x,i,t,U,s=param(l,z)
    return h-z*i*t*(1-x**h)
@cache
def K(l,z,a,b):
    x,i,t,U,s=param(l,z);a,b=sorted((a,b))
    return T(l,z,b)-U*x**b*R(l,z,a)
@cache
def m(l,z,h):
    x,i,t,U,s=param(l,z)
    if z:return i*x**(h+1)*(h+1-(i-1)*t)
    return mass(l,h)
@cache
def k(l,z,a,b):
    x,i,t,U,s=param(l,z)
    if z:return i*x**(max(a,b)+1)-i**2*x**(a+b+2)
    return F(1) if a==b==0 else i*x**max(a,b)
@cache
def mu(l,z,h):
    return T(l,z,h)/T(l,z,h-1)
@cache
def D(l,z,h):
    return T(l,z,h)*(1-mu(l,z,h)) if h else T(l,z,0)
@cache
def psi(l,z,h,a):
    if not h:return 1
    return int(a>=h)-mu(l,z,h)*int(a>=h-1)
@cache
def A(l,z,h):
    return R(l,z,h)-mu(l,z,h)*R(l,z,h-1)
@cache
def E(l,z,h,j):
    return K(l,z,h,j)-mu(l,z,h)*K(l,z,h-1,j)-mu(l,z,j)*K(l,z,h,j-1)+mu(l,z,h)*mu(l,z,j)*K(l,z,h-1,j-1)
@cache
def row(l,z,h):
    x,i,t,U,s=param(l,z);c=F(3 if l<=31 else 7,2)
    r=c*x
    core=E(l,z,h,h)/(U*x**h)
    left=sum(A(l,z,j)*c**(j-h)for j in range(1,h))/(h+s)
    right=A(l,z,h)*(sum(r**j/(h+s+j)for j in range(1,12))+r**12/(1-r)/(h+s+12))
    return (core+left+right)*U*x**h/D(l,z,h)
def large(h):
    c=F(7,2);t=F(1,36)
    return (1+sum(((b+t)*c**(b-h) for b in range(1,h)),F())/h+(h+t)*c/((h+1)*(37-c)))/((h+1)*(1-t/h))
def cheap(l,z,h):
    if not h:return F(1)
    if l<=31:
        return row(l,z,h) if h<=16 else F(4,h+1)/(1-F(1,2*h))
    if not z and h==1:return F(1,2)-F(1,3*l)
    if h<=9:return large(h)
    return F(151,100*(h+1))/(1-F(1,36*h))
def cert():
    assert 2*F(37,41)-F(1,2)-F(7,8)*F(21,20)>F(1,3)
    assert F(1,37)*(F(67,40)+F(1,37))<F(1,20)
    assert (F(4)/(1-F(1,34)))**2<18
    assert 1+F(2,5)+F(7,67)<F(151,100)
    assert (F(151,100)/(1-F(1,360)))**5<11
    print('l z max gamma gamma^2*(h+1) x1e9 ceil h=1..16')
    for l,z in product(fk.primes_upto(31)[1:],range(2)):
        g=[row(l,z,h) for h in range(1,17)]
        u,v=max(g),max(t*t*(h+1)for h,t in enumerate(g,1))
        print(l,z,ceil(u*10**9),ceil(v*10**9))
        assert v<1 and u<(F(63,100) if z else F(1,2))
    print('large h upper upper^5*(h+1)^4 x1e9 ceil')
    for h in range(1,10):
        a=large(h)
        print(h,ceil(a*10**9),ceil(a**5*(h+1)**4*10**9))
        assert a**5*(h+1)**4<1 and (h==1 or a<F(1,2))
@cache
def mat(l,z,a,b):
    return m(l,z,a)*m(l,z,b)*sum(psi(l,z,h,a)*psi(l,z,h,b)*cheap(l,z,h)/D(l,z,h) for h in range(min(a,b)+2))
def audit():
    n=r=0
    for l,z in product(fk.primes_upto(241)[1:],range(2)):
        x,i,t,U,s=param(l,z)
        for h in range(22):
            assert T(l,z,h)-T(l,z,h+1)==m(l,z,h)
            if h:
                assert 0<A(l,z,h)<=(1-x)*(h+t)
                assert isinstance(row(l,z,h),F) and isinstance(cheap(l,z,h),F) and row(l,z,h)<=cheap(l,z,h)
                if h>=2 or z:
                    assert E(l,z,h,h)<=U*x**h*(1-x)
                r+=1
        for a,b in product(range(13),repeat=2):
            q=K(l,z,a,b)-K(l,z,a+1,b)-K(l,z,a,b+1)+K(l,z,a+1,b+1)
            assert q==k(l,z,a,b)
            if 0<a<b:assert E(l,z,a,b)==T(l,z,b)*A(l,z,a)/((b+s)*(b+1+s))
            d=m(l,z,a)*m(l,z,b)*sum(psi(l,z,h,a)*psi(l,z,h,b)/D(l,z,h) for h in range(min(a,b)+2))
            assert d==int(a==b)*m(l,z,a)
            n+=1
        # Independent finite positive-definiteness check using rational pivots.
        if l<=53 or l in (101,239):
            N=10
            H=[[mat(l,z,a,b)-k(l,z,a,b)for b in range(N)]for a in range(N)]
            for a in range(N):
                assert isinstance(H[a][a],F) and H[a][a]>0,(l,z,a,H[a][a])
                for b in range(a+1,N):
                    for c in range(a+1,N):
                        H[b][c]-=H[b][a]*H[a][c]/H[a][a]
    print('tail/Gram identities, Schur rows',n,r)
def grid():
    # Operator with a marked prime. Compare a full divisor sum,
    # a direct Gram product, the wavelet coefficients and the diagonal bound.
    from radiallead import ds,fac,price
    den=10**18
    for l in [3,5,7,11]:
        L=fk.primes_upto(l)[1:];indices=list(product(range(3),repeat=len(L)))
        x={v:l*prod(p**a for p,a in zip(L,v))for v in indices}
        wt={v:prod(m(p,int(p==l),a)for p,a in zip(L,v))for v in indices}
        sum1=sum2=sum3=F();n=0;exact=Counter()
        for a in indices:
            f=(x[a]*7+sum(a)*19)%17-8
            for e in ds(x[a]):
                if e%l==0:exact[e]+=f/(x[a]*invI(x[a]))
            for b in indices:
                g=(x[b]*7+sum(b)*19)%17-8
                sum1+=f*g*prod(k(p,int(p==l),u,v)for p,u,v in zip(L,a,b))
            sum3+=f*f*wt[a]
        assert sum1==sum(price(e)*r*r for e,r in exact.items())
        var=tail=F()
        for hh in product(range(4),repeat=len(L)):
            zz=list(zip(L,[int(p==l) for p in L],hh))
            sig=prod(cheap(p,b,h)for p,b,h in zz)
            value=sum(wt[a]*((x[a]*7+sum(a)*19)%17-8)*prod(psi(p,b,h,u) for (p,b,h),u in zip(zz,a))for a in indices)
            mass2=value**2/prod(D(*t) for t in zz)
            var+=mass2;sum2+=mass2*sig
            tail+=mass2*max(sig,F(1,8));n+=int(sig>F(1,8))
        assert var==sum3 and 0<sum1<=sum2<=tail<=var
        print('l nodes tests retained, true bound k3 all x1e18 ceil',l,len(indices),4**len(L),n,*[ceil(den*v)for v in (sum1,sum2,tail,var)])
def score():
    for s,v in enumerate([135858294475706330,298800248421814150,232865206837245859],1):
        row=next(x for x in Path('code/receipts/radialpush_price.txt').read_text().splitlines()if x.startswith(str(s)+' 0 '))
        assert int(row.split()[4])==v
        print('s error x1e18 ceil for k=8,10,12,14,16,18,20',s,*[ceil(F(v,2**j))for j in range(8,21,2)])
if __name__=='__main__':
    cert();audit();grid();score()
    print('PASS')
