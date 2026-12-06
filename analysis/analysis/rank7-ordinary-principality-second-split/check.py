from hashlib import sha256
from math import gcd

def split(C,c,b):
    w=c*b%C
    assert w*w%C==1
    d,e=gcd(w-1,C),gcd(w+1,C)
    assert d*e==C and gcd(d,e)==1
    return tuple(sorted((d,e)))

def form(C,k,v,j):
    return k*v*v+C*v*j+C*k*j*j

def descend(C,N,c,a,b):
    assert C*a*a-N*b*b==1
    if (c*a)%N==1:
        a=-a
    if (c*b)%C==1:
        b=-b
    assert (c*a)%N==N-1 and (c*b)%C==C-1
    g=gcd(c*a-1,c*b-1)
    u,v=(c*a-1)//g,(c*b-1)//g
    j,r=divmod(u-v,c)
    assert r==0 and v%2 and j%2
    assert abs(form(C,c//2,v,j))==1
    return v,j

def ascend(C,N,c,v,j):
    S=form(C,c//2,v,j)
    assert abs(S)==1 and v%2 and j%2
    u=v+c*j
    g=-S*(C*j+c*v)
    a,r=divmod(1+g*u,c)
    b,t=divmod(1+g*v,c)
    assert r==t==0 and C*a*a-N*b*b==1
    assert (c*a)%N==N-1 and (c*b)%C==C-1
    return a,b

def parity_adjust(C,N,c,v,j):
    k=c//2
    M=(C+N)//2
    h=(C*N-1)//4

    def mul(z,w):
        a,b=z
        u,v=w
        return a*u+h*b*v,a*v+b*u+b*v

    def power(z,e):
        y=(1,0)
        for _ in range(e):
            y=mul(y,z)
        return y

    assert abs(form(C,k,v,j))==1
    g=(k*v+((C-1)//2)*j,j)
    alpha=((M-1)//2,1)
    conj=(alpha[0]+1,-1)
    assert mul(alpha,conj)==(k**4,0)
    a,b=mul(power(g,9),power(conj,2))
    a,r=divmod(a,k**8)
    b,t=divmod(b,k**8)
    assert r==t==0
    v,r=divmod(a-((C-1)//2)*b,k)
    assert r==0 and v%2 and b%2
    assert abs(form(C,k,v,b))==1
    return v,b

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c=2370
N=C-c*c
k=c//2
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
assert (C%8,N%8,c%4)==(1,5,2) and gcd(k,C*N)==1
assert k==1185 and C*C-4*C*k*k==C*N
assert ((1-N)//2)%k==16 and ((C-1)//2+16)%k==0

C0,N0,c0,a,b=1769,5,42,8191323,154075280
assert C0*a*a-N0*b*b==1 and C0==N0+c0*c0==13**2+40**2
x,y=C0*a*a+N0*b*b,2*a*b
assert x*x-C0*N0*y*y==1 and x%C0==C0-1
assert split(C0,c0,b)==(29,61)

C0,N0,c0=161,61,10
v,j=descend(C0,N0,c0,2564328071,4166022460)
assert (v,j)==(-51011,8241) and form(C0,5,v,j)==-1
assert split(C0,c0,ascend(C0,N0,c0,v,j)[1])==(1,161)
assert 161%49==14

assert form(33,1,1,0)==1
v,j=parity_adjust(33,29,2,1,0)
assert split(33,2,ascend(33,29,2,v,j)[1])==(1,33)
print("literal form and all three controls verified")
