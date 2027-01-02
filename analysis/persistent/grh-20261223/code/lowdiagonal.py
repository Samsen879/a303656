"""Here: python3 -I -B -S code/lowdiagonal.py | cmp - code/receipts/lowdiagonal.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil,isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds,expbounds,fk

U=1<<56
lo,hi=logbounds(2,18)
P=1<<16
def up(x):
    return F(ceil(x*U),U)

def params(m):
    i,j=divmod(m,8)
    return F((8+j)<<i,8),F(63,64)*F(32,(m+32)*(m+33))

def envelope(odd,m):
    A,theta=params(m)
    n=1
    while (n+1)**2*2**(n+1)<=A*A:
        n+=1
    assert n*n*2**n<=A*A
    a,b=A.as_integer_ratio()
    total=0
    for p,rhoc in odd:
        den=p*p.bit_length()*b
        t=min(rhoc,(a*U+den-1)//den)
        # log((1+z)/(1-z)) <= 2z/(1-z^2).
        assert 0<t<U
        total+=1+(2*t*U*U)//(U*U-t*t)
    # For l>P, z<=a0/(l log l).
    top=A*hi
    t=16*lo
    z=top/(P*t)
    assert z<F(1,2)
    tail=2*top*(1/t+F('1.185')/t**2)/(1-z*z)
    fixed=up(F(total,U)+tail+logbounds(1/theta,18)[1])
    rate=up((1+F(1,n))/(A*lo))
    return int(fixed*U),int(rate*U),m

def small():
    primes=fk.primes_upto(P)[1:]
    odd=[(p,1+isqrt(U*U//p)) for p in primes]
    assert all((t-1)**2*p<U*U<t*t*p for p,t in odd)
    assert len(odd)==6541
    # Sharpen the error in (971) starting exactly at 65536.
    level=powers=F(0)
    for p in [2,*primes]:
        y=F((U*logbounds(p,12)[0]).__floor__(),U)
        level+=F((U*y/p).__floor__(),U)
        t=p*p
        while t<=P:
            powers+=y*(F(1,t)-F(1,P))
            t*=p
    assert level-16*hi>=-F('1.330')
    assert powers>=F('.746')
    assert (1+16*hi)/P<F('.0002')
    assert F('1.33')-1+F('.0002')+F('1.6')-F('.746')<F('1.185')
    print('A_N error lower, powers lower x1e5',((level-16*hi)*10**5).__floor__(),(powers*10**5).__floor__())
    plans=[envelope(odd,m) for m in range(8,145)]
    print('odd, plans, grid',len(odd),len(plans),256)
    # V=log r, per [2^k,2^(k+1)], grid length 2^k/256.
    # Bound log L(V) from the right and sqrt(V/log V) from the left.
    lgs=[up(logbounds(F(256+j,256),12)[1]) for j in range(256)]
    for k in range(3,30):
        mx=0
        used=set()
        for j,x in enumerate(lgs):
            l=2**k*(256+j)
            r=l+2**k
            bd,m=min((256*B+r*C,m) for B,C,m in plans)
            used.add(m)
            value=F(bd*bd,256*U*U*l)*(k*hi+x)
            b=1+isqrt((value*10**8).__floor__())
            assert value<F(b*b,10**8)
            mx=max(mx,b)
        print(k,min(used),max(used),mx)

def large():
    # L>=L0, T=L-log L >= T0, e^T=Y, Z=sqrt(Y).
    for L,T in [(20,17),(30,26),(40,36),(60,55),(80,75),(120,115),(150,144),(180,174)]:
        assert L-logbounds(L)[1]>=T
        assert F(L,T)<F('1.24')
        assert 2*expbounds(F(-T,4))[1]<1
        # sqrt(ell)log(2ell) <= Y^(.45)*(.9T+.694) <= sqrt(8/9)*alpha
        assert expbounds(F(-T,10))[1]*(F('.9')+F('.694')/T)**2<F(4,9)
        assert expbounds(F(T,2),250)[0]>101
        # z_ell <= (9/8)^(1/2) alpha/(YT) <= T^-2
        assert F(9,16)*F(L,T)*T**4<expbounds(F(T),470)[0]
        # Use n=ceil(sqrt(V*T/2)/log 2), n+1<=exp(L)/8, b<=1+1/T.
        assert expbounds(F(L),470)[0]>max(2*T,16*16*L/(2*lo**2),32)
        cost=3*expbounds(F(-T,4))[1]+F('2.02')*F('3.2')*(1+F(4,T))/T
        cost+=2*L*expbounds(F(-T,2),230)[1]
        c=1+F('.694')*10/(9*T)
        d=(1+F('3.11')/T)*(1+F(1,T*T))
        assert (1+F(1,T))**2<F(9,8)
        # c/b+d*b on 1<=b<=1+1/T, c<=d.
        assert c<=d
        val=(c*T/(T+1)+(1+F(1,T))*d)**2
        val*=F(2*L,T)
        total=1+isqrt((val*10**10).__floor__())
        cost+=F(total,10**5)
        print('L>=',L,'log loss / Z x1e5',ceil(cost*10**5))
        if L==180:assert cost<3

if __name__=='__main__':
    small()
    large()
    print('PASS')
