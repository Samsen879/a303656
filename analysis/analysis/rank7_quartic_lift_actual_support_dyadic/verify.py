from math import gcd,isqrt

def jacobi(a,n):
    a%=n
    s=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5):
                s=-s
        if a%4==n%4==3:
            s=-s
        a,n=n%a,a
    return s if n==1 else 0

def valuation(n,p):
    assert n
    n=abs(n)
    e=0
    while n%p==0:
        e+=1
        n//=p
    return e

def bounded_part(n,B):
    sieve=bytearray(b"\1")*(B+1)
    sieve[:2]=b"\0\0"
    for p in range(2,isqrt(B)+1):
        if sieve[p]:
            sieve[p*p::p]=b"\0"*((B-p*p)//p+1)
    factors={}
    for p in range(2,B+1):
        if sieve[p] and n%p==0:
            e=valuation(n,p)
            factors[p]=e
            n//=p**e
    return factors,n

C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
assert rem==0 and C.bit_length()==832
u,a=N,pow(2,(N-1)//4,N)
assert (a*a+1)%N==0
while a*a>N:
    u,a=a,u%a
b=isqrt(N-a*a)
assert a*a+b*b==N and gcd(a,b)==gcd(b*c,C)==1
fac,R=bounded_part(b,10**6)
P=669637
assert fac=={2:1,5:1,4787:1,P:1}
assert R.bit_length()==381 and pow(2,R-1,R)!=1
k=b*c
assert c==2*3*5*79 and k%128==28
assert [valuation(k,p) for p in (2,3,5,79,4787,P)]==[2,1,2,1,1,1]
assert (k//25)%5==4
places=(3,79,4787,P,C)
assert tuple(jacobi(2,p) for p in places)==(-1,1,-1,-1,1)
assert tuple(jacobi(P,p) for p in (3,79,4787,C))==(1,-1,-1,-1)
assert jacobi(k//P,P)==-1 and jacobi(k,C)==-1
print("bounded b factors",fac,"residual bits",R.bit_length())

x,q,K,U,V,n=1945,2,254364,-2191,-1663,3643633
Z=U*V
assert K%128==28 and gcd(x,q)==gcd(q*2*K,n)==1
assert x*x+K*q*q==U*U and x*x-K*q*q==V*V
assert Z==n and (U-x)%4==(V-x)%4==0
h=valuation(q,2)
assert valuation(U-V,2)==2+2*h
assert valuation(x*x-Z,2)==3+4*h
assert valuation(U+V-2*x,2)==2+4*h
d=gcd(x*x-K*q*q,n)
assert (d,n//d)==(1663,2191) and d%8==(n//d)%8==7
print("exact dyadic and saturated control",d,n//d)
