from hashlib import sha256
from math import gcd, isqrt

A,T = 3**540-3**113+7986363, 5**10
D = 441*39929
C,rem = divmod(T**27-T**20+A,D)
assert rem == 0 and C.bit_length() == 832 and gcd(C,2*D) == 1
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)

def G(x,m):
    return (pow(x,27,m)-pow(x,20,m)+A)%m

def Gp(x,m):
    return (27*pow(x,26,m)-20*pow(x,19,m))%m

def Q(x,m):
    return (sum(pow(T,26-j,m)*pow(x,j,m) for j in range(27))
            -sum(pow(T,19-j,m)*pow(x,j,m) for j in range(20)))%m

def evaluate_base8(a,x,m):
    b = 0
    for j in range(26,-1,-1):
        b = (b*x+(a//8**j)%8)%m
    return b

M = C*C
assert G(T,C) == 0 and gcd(Gp(T,C),C) == 1
r = (T-G(T,M)*pow(Gp(T,M),-1,M))%M
assert r%C == T and G(r,M) == 0
h = Q(r,M)
assert gcd(h,C) == 1 and h%C == Gp(T,C)
assert (T-r)*h%M == D*C%M

X = evaluate_base8(513794427461381121160503,r,M)
Y = evaluate_base8(2254133759375617868422420,r,M)
w = (X*X+Y*Y)%M
assert gcd(w,C) == 1
eta = D*w*pow(h,-1,M)%M
assert gcd(eta,C) == 1 and (T-r)*w%M == C*eta%M
print("eta mod C^2 SHA-256:",sha256(str(eta).encode()).hexdigest())

# Enumerate only the small controls, never the literal C.
for n,k in [(65,65),(161,161),(4361,89)]:
    m = isqrt(n//k)
    rows = [b for b in range(n) if b*b%n == 0]
    g = gcd(n,*rows)
    assert n == m*m*k and len(rows) == m
    assert g == n//m and g*g//n == k
    print(n,len(rows),g*g//n)

assert (8**2+1)%65 == 0
assert not any((x*x+1)%7 == 0 for x in range(7))
r = 5*pow(8,-1,89)%89
assert (r*r+1)%89 == 0 and 35**2+56**2 == 4361
