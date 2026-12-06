from hashlib import sha256
from math import gcd, isqrt

def jac(a,n):
    assert n>0 and n%2
    a%=n
    sign=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                sign=-sign
        if a%4==n%4==3:
            sign=-sign
        a,n=n%a,a
    return sign if n==1 else 0

def quartic(a,p):
    t=pow(a,(p-1)//4,p)
    assert t in (1,p-1)
    return 1 if t==1 else -1

def signs(N,c):
    C=N+c*c
    assert N%4==1 and c%2==0 and gcd(c,N)==1 and isqrt(C)**2<C
    assert jac(c,N)*jac(c,C)*jac(2,C)==jac(2,N)
    assert quartic(C,N)==jac(c,N)
    # Squarefree-reduction signs if every prime of C is 1 mod 4.
    return jac(c,N),jac(2,C)*jac(c,C)

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
assert (N%8,C%8,c%4)==(5,1,2) and C.bit_length()==N.bit_length()==832
assert signs(N,c)==(-1,1)
print("literal conditional quartic signs: -1, +1")

assert 41==5+6**2==4**2+5**2 and 14**2-41*5==-3**2
assert signs(5,6)==(quartic(41,5),quartic(5,41))==(1,-1)

# Square content supported on Gaussian-split primes.
assert 4913==13+70**2==17**3==52**2+47**2
assert signs(13,70)==(quartic(17,13),quartic(13,17))==(-1,1)

# An even inert exponent. The original equation fails modulo 3.
assert 261==5+16**2==3**2*29==15**2+6**2
assert 12**2-5*29==-1
assert all((x*x+1)%3 for x in range(3))

# Same neighboring shape, with N outside the obstructed mod-8 class.
assert 53==17+6**2==2**2+7**2
assert signs(17,6)==(quartic(53,17),quartic(17,53))==(-1,-1)
assert 30**2-17*53==-1

def fundamental(D):
    a0=isqrt(D)
    m,q,t=0,1,a0
    x,X,y,Y=1,0,0,1
    while True:
        x,X,y,Y=t*x+X,x,t*y+Y,y
        if x*x-D*y*y==1:
            return x,y
        m=t*q-m
        q,r=divmod(D-m*m,q)
        assert r==0
        t=(a0+m)//q

def decode_fundamental(C,N,x,y):
    assert C%8==1 and N%8==5 and x*x-C*N*y*y==1 and y%4==0
    d,e=gcd(x-1,C),gcd(x+1,C)
    assert d*e==C and gcd(d,e)==1
    if 1<d<C:
        return "blocks",tuple(sorted((d,e)))
    cp,cm=(x+1)//2,(x-1)//2
    U,V=(cp,cm) if cp%C==0 else (cm,cp)
    assert gcd(U,V)==1 and U%C==0 and V%N==0
    a,b=isqrt(U//C),isqrt(V//N)
    assert U==C*a*a and V==N*b*b
    return U-V,(a,b)

assert decode_fundamental(33,29,*fundamental(33*29))==(1,(15,16))
assert decode_fundamental(41,5,*fundamental(41*5))==(-1,(22,63))
assert decode_fundamental(145,109,*fundamental(145*109))==("blocks",(5,29))
assert jac(2,29)==jac(15,29)==-1 and 15%4==3 and 16%4==0
print("controls: both uniform branches and a proper Pell split")
