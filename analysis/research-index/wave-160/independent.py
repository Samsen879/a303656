from collections import Counter
from fractions import Fraction as F
from itertools import product
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def factor():
    p=2956614893
    assert all(p%d for d in range(2,isqrt(p)+1))
    divisors=(2,7,11,1049,9151)
    assert 2*prod(divisors)==p-1
    assert pow(3,p-1,p)==1 and all(pow(3,(p-1)//d,p)!=1 for d in divisors)
    assert p not in (353,1093,3557)
    t=pow(3,34884,p*p)
    norm1=((13*(t+1))**2+(4*(t-1))**2)*pow(104**2+26**2,-1,p*p)%(p*p)
    norm2=((13*(t-1))**2+(4*(t+1))**2)*pow(32**2+8**2,-1,p*p)%(p*p)
    assert norm1==7332868641249973441 and norm1%p==0
    assert norm2%p==2526348917
    assert 10522**2+53347**2==p
    i=10522*pow(53347,-1,p)%p
    assert (i*i+1)%p==0
    def L(z):
        return (13*(t+1)+z*4*(t-1))*pow(104-26*z,-1,p)%p
    assert L(i)==0 and L(-i)!=0
    assert (p%8,pow(3,p-1,p))==(5,1)

    T=3**34884
    N1=(185*(T*T+1)+306*T)//(26**2*17)
    N2=(185*(T*T+1)-306*T)//(8**2*17)
    old=353*1093*3557
    Q1,Q2=N1//p,N2//old
    assert (Q1.bit_length(),Q2.bit_length(),Q1%8,Q2%8)==(110543,110547,5,5)
    assert 169*N1-16*N2==9*T
    P=p*old
    b,c=3**46189,3**11305
    h=185**2
    R=3**45216*N1*N2
    V=isqrt(2*b**4+25)
    J=isqrt(V*V-h*R)
    lo,hi=(V-J+h-1)//h,(V+J)//h
    assert P*max(Q1,Q2)<lo<=hi<Q1*Q2
    eps=F(9*T,16*N2)
    assert (eps/2)**2*(49+F(208*N1*N2,lo))<F(330,c)**2
    assert (3615*lo)**2>N1*N2*c**4
    assert (N1%8,N2%4)==(1,1)
    assert tuple((13*u-4)%8 for u in (1,5))==(1,5)
    print("1756: oriented root i =",i,"conjugate L1 residue",L(-i),"valuation",1,"cofactor sizes",Q1.bit_length(),Q2.bit_length())


def ecpp():
    C,rest=divmod(25**135-25**100+3**540-3**113+7986363,441*39929)
    assert not rest
    N=C-2370**2
    assert N.bit_length()==832 and N%8==5
    rows=loads((ROOT/"sources/1760/N_ecpp.json").read_text())
    n=N
    adds=0
    for m,t,s,a,(x,y) in rows:
        assert m==n and gcd(m,6)==1 and s>0
        q,r=divmod(n+1-t,s)
        assert not r and (isqrt(isqrt(n))+2)**2<q<n
        x,y,a=x%n,y%n,a%n
        b=(y*y-x*x*x-a*x)%n
        assert gcd(4*a**3+27*b*b,n)==1

        def add(U,V):
            nonlocal adds
            if U is None:
                return V
            if V is None:
                return U
            x,y=U
            z,w=V
            if x==z and (y+w)%n==0:
                return None
            if x==z:
                assert y==w
                d,c=2*y,3*x*x+a
            else:
                d,c=z-x,w-y
            assert gcd(d,n)==1
            slope=c*pow(d,-1,n)%n
            u=(slope*slope-x-z)%n
            v=(slope*(x-u)-y)%n
            assert (v*v-u*u*u-a*u-b)%n==0
            adds+=1
            return u,v

        def multiply(k,P):
            out=None
            while k:
                if k&1:
                    out=add(out,P)
                k//=2
                if k:
                    P=add(P,P)
            return out
        P=multiply(s,(x,y))
        assert P is not None and multiply(q,P) is None
        n=q
    assert len(rows)==38 and n==4595908526371
    q=2504323
    assert q*q>n and (n-1)%q==0 and all(q%d for d in range(2,isqrt(q)+1))
    witness=next(a for a in range(3,32) if pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1)
    print("1760: right-to-left rows",len(rows),"finite curve checks",adds,"terminal witness",witness,"N mod 8",N%8)


def projection():
    a7=Counter()
    for d in range(18):
        r=(17-pow(5,d,27))%27
        if r==0:
            w=1
        elif r%3==0 and r%9!=0:
            w=0
        else:
            w=4
        for c in (0,2,4):
            a7[(pow(3,c,7)+pow(5,d,7))%7]+=w
    assert [a7[a] for a in range(7)]==[9,21,12,33,12,24,24]
    squares={pow(a,2,11) for a in range(1,11)}
    c11=Counter((x+y)%11 for x,y in product(squares,repeat=2))
    C=[c11[x] for x in range(11)]
    assert C==[0,2,3,2,2,2,3,3,3,2,3]
    a=[(F(8,7)*135-a7[x])/162 for x in range(7)]
    b=[F(1,11)-F(x,25) for x in C]
    assert sum(b)==0 and sum(x*x for x in b)/11==F(18,15125)
    val=sum(x*x for x in a)/7*sum(x*x for x in b)/11
    assert val==F(33191,40020750)
    # Verify complete/dangling mod-11 periods on actual empirical Q fibres.
    for r,Q,T in product((71,179),(7,49,105,343,1001-7),(10007,15017)):
        if Q%11==0:
            continue
        groups={}
        for k in range(T):
            n=216*k+r
            groups.setdefault(n%Q,[]).append(b[n%11])
        J=Q//gcd(Q,216)
        assert len(groups)==J
        for block in groups.values():
            assert all(sum(block[i:i+11])==0 for i in range(0,len(block)-10,11))
            assert abs(sum(block)/len(block))<=10*max(map(abs,b))/len(block)
    print("1757: independent CRT marginal coefficient",val,"and exact empirical fibre periods")


if __name__=="__main__":
    factor()
    ecpp()
    projection()

