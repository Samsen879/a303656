from math import gcd, isqrt, prod
from hashlib import sha256

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def bar(z):
    return z[0],-z[1]

def norm(z):
    return z[0]**2+z[1]**2

def divide(z,w):
    a,b = mul(z,bar(w))
    d = norm(w)
    return (a//d,b//d) if a%d == b%d == 0 else None

def exchange(z,w):
    q = divide(z,w)
    assert q is not None
    return mul(q,bar(w))

t = 5**10
C,r = divmod(t**27-t**20+3**540-3**113+7986363,441*39929)
assert r==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)

c = 2370
N = C-c*c
r = pow(2,(N-1)//4,N)
assert r*r%N==N-1
u,a = N,r
while a*a>N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b+c*c==C and 0<c<b<a
assert c*c<2*b+1 and isqrt(N)**2!=N

S = (5,13,17,39929)
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in S)
assert gcd(N,prod(S))==1
w = a,c
M = norm(w)
assert gcd(M,prod(S))==221 and M%13**2 and M%17**2
assert divide(w,(3,2)) and divide(w,(4,-1))
assert divide(w,(3,-2)) is None and divide(w,(4,1)) is None

options = []
for g in ((1,0),(3,2),(4,-1),(14,5)):
    x,z = exchange(w,g)
    assert x*x+b*b+z*z==C
    options.append((max(abs(x),b,abs(z)),x,z))

assert options[0][0]>options[1][0]>options[2][0]>options[3][0]
H,x,z = options[-1]
assert 221*x==171*a+140*c and -221*z==140*a-171*c
assert 0<-z<b<x==H and 40*H<31*a and 12*H<13*b
assert gcd(C,a*b*c*x*z)==1 and gcd(x,z)==1

assert exchange((18,1),(3,-2))==(6,17)
assert 18**2+1+2**2==6**2+17**2+2**2==329
assert 329%7==0 and 329%49!=0
print("Literal optimal restricted exchange verified; maximum:", H)
