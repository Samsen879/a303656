from math import gcd, isqrt
from hashlib import sha256

def norm(z):
    return z[0]**2 + z[1]**2

def product(z, w):
    a,b = z
    c,d = w
    return a*c-b*d, a*d+b*c

def gaussian_gcd(z, w):
    while w != (0,0):
        a,b = z
        c,d = w
        m = norm(w)
        q = ((2*(a*c+b*d)+m)//(2*m),
             (2*(b*c-a*d)+m)//(2*m))
        x,y = product(q,w)
        z,w = w,(a-x,b-y)
        assert norm(w) < norm(z)
    return z

def gate(n, z):
    a,b = z
    assert n % 2
    G = gcd(n,norm(z))
    assert G % 4 == gcd(n,gcd(a,b)**2) % 4
    delta = gaussian_gcd((n,0),z)
    return G,n//G,norm(delta)

assert gate(4361,(35,56)) == (4361,1,4361)
assert gate(161,(7,7)) == (7,23,49)
assert gate(805,(161,322)) == (805,1,161**2*5)
assert all(7%d for d in range(2,isqrt(7)+1))
assert 161 % 49 == 14 and 805 % 49 == 21

C, rem = divmod(
    3**540+5**270+7986363-3**113-5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832 and C % 4 == 1
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
M = C-2370**2
a,b = M,pow(2,(M-1)//4,M)
assert (b*b+1)%M == 0
while b*b > M:
    a,b = b,a%b
z = b,isqrt(M-b*b)
assert norm(z) == M and gcd(M,C) == 1
assert gate(C,z) == (1,C,1)
assert gate(C,(C,0)) == (C,1,C*C)
print("positive 4361; odd-inert block 7/23; scalar-gcd false positive 805")
print("literal: M orbit gcd 1; zero orbit norm C^2; C UNKNOWN")
