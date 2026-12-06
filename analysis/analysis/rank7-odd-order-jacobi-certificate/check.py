from hashlib import sha256
from math import gcd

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

def gaussian(N,r):
    assert (r*r+1)%N==0
    z,w=(N,0),(r,1)
    while w!=(0,0):
        a,b=z
        u,v=w
        D=u*u+v*v
        m=(2*(a*u+b*v)+D)//(2*D)
        n=(2*(b*u-a*v)+D)//(2*D)
        z,w=w,(a-m*u+n*v,b-m*v-n*u)
    assert z[0]**2+z[1]**2==N
    return tuple(sorted(map(abs,z)))

def chain(N,a,E):
    assert N%4==1 and N>1 and E>0 and E%2 and jac(a,N)==-1
    end=pow(a,E << (N.bit_length()-1),N)
    if gcd(end-1,N)==1:
        return "miss",sha256(str(end).encode()).hexdigest()

    z=pow(a,E,N)
    last=older=None
    for k in range(N.bit_length()):
        d=gcd(z-1,N)
        if 1<d<N:
            return "factor",k,d
        if d==N:
            assert k>=2 and last==N-1 and older*older%N==N-1
            return "norm",k,gaussian(N,older)
        older,last=last,z
        z=z*z%N
    raise AssertionError("nontrivial endpoint gcd requires a hit")

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
assert C%24==17 and jac(3,C)==-1
m=C*C-1
v=(m&-m).bit_length()-1
E=m>>v
assert (v,E.bit_length(),C.bit_length())==(7,1657,832)
assert chain(C,3,E)==(
    "miss","3a85d4400e35e481df3f108b6e37e164bd108e8b28850534ce15c4cce3948d45")

assert jac(297,485)==-1 and pow(297,12,485)==1
assert all(pow(297,d,485)!=1 for d in (1,2,3,4,6))
assert chain(485,297,3)==("norm",2,(14,17))
assert chain(33,5,5)==("factor",0,11) and 33%121==33
assert jac(-1,33)==1 and gcd(-2,33)==1 and (-1)**2%33==1
print("literal obstruction and all controls verified")
