from hashlib import sha256
from math import gcd,isqrt

def red(C,F):
    a,b,c=F
    assert a*c-b*b==C
    while True:
        q=(2*b+a)//(2*a)
        b,c=b-q*a,c-2*q*b+q*q*a
        if a<=c:
            return a,abs(b) if a==c or 2*abs(b)==a else b,c
        a,b,c=c,-b,a

def inverse(C,F):
    a,b,c=F
    return red(C,(a,-b,c))

def branches(C,F,p):
    a,b,c=F
    assert gcd(2*C,p)==1
    out=[]
    for j,side in [(j,0) for j in range(p)]+[(0,1)]:
        A,B=(c,a) if side else (a,c)
        q=A*j*j+2*b*j+B
        if q%p:
            continue
        r=(j-q*pow(2*(A*j+b),-1,p))%(p*p)
        d,rem=divmod(A*r*r+2*b*r+B,p*p)
        assert rem==0
        f=(d,b+c*r,p*p*c) if side else (p*p*a,b+a*r,d)
        out.append(red(C,f))
    assert len(out)==2
    return out

def start(C,c):
    N=C-c*c
    i=pow(2,(N-1)//4,N)
    assert (i*i+1)%N==0
    r=c*i%N
    q,d=divmod(r*r+C,N)
    assert not d
    return red(C,(N,r,q))

def square(C,F):
    a,b,c=F
    if a%2==0:
        a,b,c=c,-b,a
    if a==1:
        return (1,0,C)
    assert a%2==1 and gcd(a,2*b)==1 and gcd(a,C)==1
    v,r=divmod(b*b+C,a)
    assert not r
    R=(b-a*v*pow(2*b,-1,a))%(a*a)
    q,r=divmod(R*R+C,a*a)
    assert not r
    return red(C,(a*a,R,q))

def project(C,S):
    A=isqrt(4*C//3)
    bound=A*(A+3)//2
    e=bound.bit_length()-1
    for _ in range(e):
        S=[square(C,F) for F in S]
    T=set(S)
    return e,T,T&{inverse(C,F) for F in T}

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and C.bit_length()==832 and C%4==1
S={start(C,2370)}
for p in (3,5,13,79,179):
    S|={g for F in S for g in branches(C,F,p)}
assert len(S)==243

e,T,I=project(C,list(S))
assert e==831 and len(T)==243 and not I
assert all(gcd(a*b*c,C)==1 for a,b,c in T)
digest=sha256(repr(sorted(T)).encode()).hexdigest()
assert digest=="d523e5eda3c3682d159041ff8b3b0907ff4a216e627690d6d38d551a92599b66"
print("literal",e,len(T),len(I),digest)

M=185
F=start(M,2)
assert F==(9,2,21) and F!=inverse(M,F)
G=square(M,F)
assert G==(10,5,21) and square(M,G)==(1,0,M)
assert (G[0]//2,2*G[2]-G[0]//2)==(5,37)
assert M==5*37==4**2+13**2
assert project(M,[F])[2]=={(1,0,M)}

M=129
F=start(M,10)
G=square(M,F)
assert G==(10,-1,13) and square(M,G)==inverse(M,G)==(10,1,13)
assert square(M,inverse(M,G))==G
assert not project(M,[F])[2] and M%3==0 and M%9!=0
print("controls: order-four split of 185 and surviving odd part of 129")
