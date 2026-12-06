from math import gcd, isqrt
from itertools import product

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
u = 2370
M, a = C-u*u, u*u+1
assert rem == 0 and C.bit_length() == 832
assert (C % 8, M % 8) == (1, 5)

i = pow(2,(M-1)//4,M)
assert (i*i+1)%M == 0
n,A = M,i
while A*A > M:
    n,A = A,n%A
D = isqrt(M-A*A)
assert A*A+D*D == M

Q_A,Q_D = C-A*A,C-D*D
assert gcd(Q_A,Q_D) == gcd(M,Q_A*Q_D) == gcd(C,A*D) == 1
assert all(isqrt(q)**2 != q for q in (Q_A,Q_D))

def chi(v):
    s = pow(v%M,(M-1)//2,M)
    assert s in (1,M-1)
    return 1 if s == 1 else -1

def hilbert2_odd(d,h):
    assert h%2
    m = 0
    while d%2 == 0:
        d //= 2
        m += 1
    e = ((d-1)//2)*((h-1)//2) + m*((h*h-1)//8)
    return (-1)**(e%2)

def row2(Y):
    assert (((Y*Y+a)**2-4*C)*pow(M,-1,8))%8 == 1
    return tuple(hilbert2_odd(-M*(C-t*t),Y*Y+a-2*t) for t in (A,D))

def rowM(s):
    assert gcd(M,4*(u-s)*u) == 1
    Y = (u-s)*i % M
    X = Y*Y+a
    assert X%M == 2*s*u%M and (X*X-4*C)%M == 0
    assert gcd(4*Y*X,M) == 1
    return tuple(chi(2*(s*u-t)) for t in (A,D))

assert [row2(Y) for Y in (0,2)] == [(-1,1),(1,1)]
assert [rowM(s) for s in (1,-1)] == [(-1,-1),(-1,1)]

assert 45 == 3**2+6**2 and 29*(3**2-45) == -29*6**2
assert not any(gcd(x,y,z,3)==1 and (x*x+y*y-21*z*z)%9==0
               for x,y,z in product(range(9),repeat=3))
print("literal local sign vectors independent; selection controls passed")
