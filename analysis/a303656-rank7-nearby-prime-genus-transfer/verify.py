from hashlib import sha256
from math import gcd, isqrt

def norm(z):
    return sum(t*t for t in z)

def gaussian_gcd(a, b):
    while b != (0, 0):
        x,y = a
        r,s = b
        N = norm(b)
        q = (2*(x*r+y*s)+N)//(2*N)
        w = (2*(y*r-x*s)+N)//(2*N)
        a,b = b,(x-q*r+w*s, y-q*s-w*r)
    return a

def decode(C,u,M,root,b,x,y,h):
    n,rem = divmod(C,b*b)
    assert rem == 0 and gcd(b,M) == 1
    rb = root*pow(b,-1,M) % M
    assert (rb*rb+n)%M == (x-rb*y)%M == 0
    assert x*x+n*y*y == M*h*h and gcd(h,n) == 1
    if n == 1:
        return (0,b)
    R = x*pow(u*h,-1,n) % n
    assert (R*R+1)%n == 0
    z = gaussian_gcd((n,0),(R,1))
    assert norm(z) == n
    return tuple(sorted(abs(b*t) for t in z))

assert decode(41,6,5,2,1,2,1,3) == (4,5)
assert decode(4361,66,5,2,7,6,1,5) == (35,56)
assert all((2*u)%5 == 2 and (u*u+5)%24 == 17 for u in (6,66,186))
assert 4361 == 49*89 and 34601%49 == 7 and pow(5,3,7) == 6

def reduce_form(A,B,n):
    while True:
        B = (B+(A-1)//2)%A-(A-1)//2
        D,rem = divmod(B*B+n,A)
        assert rem == 0
        if A <= D:
            return A,B,D
        A,B = D,-B

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M = C-u*u
assert rem == 0 and C.bit_length() == 832 and C%8 == 1
assert gcd(C,u*M) == 1 and M%4 == 1
i = pow(2,(M-1)//4,M)
r = u*i%M
assert (i*i+1)%M == (r*r+C)%M == 0
A,B,D = reduce_form(M,r,C)
assert A*D-B*B == C and 2*abs(B) <= A <= D
assert sha256(f"{A},{B},{D}".encode()).hexdigest() == (
    "d3dabe38e9549246d9fe6bc38faad1c5bda3f2e059f4b1ecc1480a615052b5c5"
)
h0 = isqrt(A-1)+1
assert h0 == 410731578101967604625698567468031403026386684349476700371183310
print("matched controls passed; literal untrimmed h bound:", h0)
