"""Here: python3 -I -B -S code/cmptail.py | cmp - code/receipts/cmptail.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cmpwave import data,fw,logbounds,expbounds,root_up,fk
W=88
S=1<<W
def up(a,b):return (a+b-1)//b
def mul(a,b):return up(a*b,S)
def rt(a,b,k):
    t=root_up(up(a*S**k,b),k)
    assert (t-1)**k*b<a*S**k<=t**k*b
    return t
def angle():
    def atan(x):
        v=sum(F((-1)**j,(2*j+1)*x**(2*j+1)) for j in range(16))
        return v,v+F(1,33*x**33)
    a,b=atan(5);c,d=atan(239)
    assert F('3.14159')<16*a-4*d<16*b-4*c<F(355,113)
    h=expbounds(-6*F('3.14159')/3)[1]
    assert h/(1-h)+2*h**3/(1-h**3)<F('.0019')
    assert min(fw(10))>0
    print('Fourier',int(fw(10)[0]*10**9),ceil((h/(1-h)+2*h**3/(1-h**3))*10**9))
def st(p):
    return S+up(p*S,p*p-p-1),up((p-1)*S,p+1)
def f12(x):
    assert x<S
    return up(x*S,S-x),up(x*S*S,(S-x)**2)
def local(p,z):
    # Summing both exponents: first one empty, then both nonempty.
    s,t=st(p)
    x=up(z*z,p*S)
    y=up(z,p)
    a,b=f12(y)
    c,d=f12(x)
    e=up(x*(S+x)*S**2,(S-x)**3)
    H=mul(s,a+mul(t,b))
    U=c+mul(t,d)
    V=U+mul(t,d+mul(t,e))
    X=mul(V,S+2*a)+2*mul(mul(t,U),b)
    R=2*H+mul(mul(s,s),X)
    return H,S+(up(4*R,3) if p<=31 else 2*R)
def check():
    count=0
    for p in [3,5,23,31,37,263,65521]:
        for z in [S,rt(1,p,6),rt(1,p**7,50)]:
            H,B=local(p,z)
            q=F(z,S);s=1+F(p,p*p-p-1);t=F(p-1,p+1)
            f=g=0;R=F(1)
            for k in range(1,73):
                x=s*(1+k*t)*q**k
                f+=x/p**k;g+=x*(2*R+x)/p**k;R+=x
            delta=B-S-S*g*(F(4,3) if p<=31 else 2)
            assert 0<=delta<1024 and 0<=H-S*f<64
            count+=1
    print('local',count)
def geom(s):
    # s=1+n/6
    a=rt(1,1<<(20*s),6)
    b=rt(1,1<<s,6)
    return F(a,10*(S-b))
def large():
    assert 10**6<2**20
    h=F('1.001');u=F(1,10);v=u/(1<<20)
    assert 1+h*((1-u)**-2-1)<F('1.24')
    assert h/(1-v)*(1+1/(1-v))<F('2.01')
    assert 4*F('1.24')*F('2.01')<F('10.1')
    return expbounds(F('10.1')*geom(1),30)[1],expbounds(F('4.02')*geom(1),30)[1]
coef=F('1.846')/(16*logbounds(2)[0])
def euler(limit=65521):
    A=B=E=S;Y=Z=0;cnt=0
    for p in fk.primes_upto(2**20)[1:]:
        cnt+=1
        if p<=65521:
            h,b=local(p,S);A=mul(A,b)
            assert h*p<=8*S
        z=rt(1,p,6)
        h,b=local(p,z)
        if p>limit:
            Y+=mul(mul(h,h),B)
            Z+=up(mul(h,E),p)
        B=mul(B,b)
        E=mul(E,S+(up(h*4,3) if p<=31 else 2*h))
        if p in (31,97,251,997,9973,65521):
            print('Euler',p,cnt,up(A,S),up(B,S),up(E,S))
    assert A<1<<43<<W
    b,e=large()
    Y=F(Y,S)+F(B,S)*b*F('2.01')**2*geom(8)
    Z=F(Z,S)+F(E,S)*e*F('2.01')*geom(7)
    print('infinite',cnt,up(B,S),up(E,S),ceil(Y*coef**2*10**15),ceil(Z*coef*10**15))
def diagonal():
    total=0
    for i,alpha in enumerate((-38,-30,-18,-8,2,10)):
        lo,hi=data[i][:2]
        D=F(1,6)-F(alpha,100)
        assert 0<=D<=1
        U=40*D
        scale=F(rt(1,1<<U.numerator,U.denominator),S)
        A=S;Z=0
        beta=1+F(alpha,100)
        for p in fk.primes_upto(hi)[1:]:
            s,t=st(p)
            y=rt(1,p**beta.numerator,beta.denominator)
            def val(r):
                a,b=f12(r)
                return mul(s,a+mul(t,b))
            if p>lo:
                x=mul(A,val(up(y,p)))
                Z+=up(x*4,3) if p<=31 else x
            v=val(y)
            A=mul(A,S+(up(4*v,3) if p<=31 else 2*v))
        z=F(Z,S)*coef*scale
        total+=ceil(z*10**15)
        print('diagonal',i,hi,alpha,ceil(z*10**15))
    print('subtotal',total)
if __name__=='__main__':
    angle();check();euler(9973 if sys.argv[1:]==['coarse'] else 65521);diagonal()
    print('PASS')
