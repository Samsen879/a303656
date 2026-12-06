from math import gcd, isqrt

def jacobi(a,n):
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5):
                sign = -sign
        if a % 4 == n % 4 == 3:
            sign = -sign
        a,n = n % a,a
    return sign if n == 1 else 0

def turn(v,h):
    q,r = divmod(sum(x*y for x,y in zip(v,h)),3)
    assert r == 0
    return tuple(x-2*q*y for x,y in zip(v,h))

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,
               441*39929)
assert rem == 0 and C.bit_length() == 832
N = C-2370**2
r = pow(2,(N-1)//4,N)
assert r*r % N == N-1
a,b = N,r
while b*b > N:
    a,b = b,a%b
v = (b,isqrt(N-b*b),2370)
assert sum(x*x for x in v) == C and gcd(*v) == 1
z = turn(turn(v,(1,-1,1)),(1,1,1))[2]
x,y,u = turn(turn(v,(1,-1,-1)),(1,-1,1))
M = C-u*u
d,rem = divmod(z-u,1908)
assert rem == 0 and M == x*x+y*y and gcd(x,y) == 1
assert gcd(C*d*d,2*M) == gcd(C,d) == 1
assert gcd(d,1908) == 1 and M%53 == 0 and M%53**2 != 0
assert M%25 == 20
assert pow(23,2,53) == 52 and jacobi(23,53) == -1
assert (jacobi(u,M),jacobi(d,M),jacobi(u*d,M)) == (-1,-1,1)
print("literal",jacobi(23,53),jacobi(u,M),jacobi(d,M),jacobi(u*d,M))

M,u,z,d,a,b = 3869,-27126,-6138,11,27199,32
D,m = M+u*u,M//53
assert M == 53*73 == 5**2+62**2 and gcd(5,62) == 1
assert D-z*z == 8101**2+25150**2 and gcd(8101,25150) == 1
assert z-u == 1908*d and gcd(D*d*d,2*M) == 1
assert a*a-M*b*b == D and (a+u)%m == 0
assert jacobi(d,M) == -1
V,B = 36*d,1908*b*d
assert 36*(d*a+u*d) == m*V
assert (u*V+1908*d)**2+B**2 == D*V**2 and gcd(B,D) == 1
assert gcd(V,d) == 11 and D == 27073**2+1696**2
print("content control",D,gcd(V,d),jacobi(d,M),V,B)
