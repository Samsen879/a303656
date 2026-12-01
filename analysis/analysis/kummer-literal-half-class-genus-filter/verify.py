from math import gcd, isqrt

def jacobi(a, n):
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if a % 4 == n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0

def verify(n, c, x, y, m):
    N = n-c*c
    m = abs(m)
    assert n*x*x + N*y*y == m*m
    assert gcd(x,y) == gcd(m,2*n*N) == 1
    a = pow(x,-1,abs(y))
    b = (1-a*x)//y
    assert a*x+b*y == 1
    R = -n*x*b+N*y*a
    assert (R*R+n*N) % (m*m) == 0 and gcd(2*R,m) == 1
    r = R % m
    assert jacobi(m,n) == jacobi(c,n)
    return m, 2*r, (r*r+n*N)//m

n,c,X,Y = 131129,362,352,85
assert n == c*c+85 == X*X+Y*Y
assert (gcd(c*X-n,85),gcd(-c*X-n,85)) == (5,17)
M = 2*17*n
t = M*pow(M,-1,5)
r = 1+M*((-pow(M,-1,5))%5)
d = r*r+t*t
U = (r*r-t*t)*X-2*r*t*Y
V = (r*r-t*t)*Y+2*r*t*X
assert U*U+V*V == n*d*d and gcd(d,2*n*85) == 1
x,y,m = c*d-U,V,c*U-n*d
assert gcd(x,y,m) == 1
assert gcd(9*x,9*y,9*m) == 9 and gcd(9,2*n*85) == 1
print("CRT half", verify(n,c,x,y,m))

assert 1025 == 14**2+829 == (-8)**2+31**2
assert all(829%j for j in range(2,isqrt(829)+1))
assert (41*829)%4 == 1
assert verify(1025,14,22,31,-1137) == (1137,1406,1182)
assert 34601 == 186**2+5 and 34601%49 == 7

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832
c = 2370
N = C-c*c
assert gcd(C,N) == 1 and (C%8,N%8) == (1,5)
assert isqrt(C)**2 != C and isqrt(N)**2 != N
r = pow(2,(N-1)//4,N)
assert (r*r+1)%N == 0
z,a = N,r
while a*a > N:
    z,a = a,z%a
b = isqrt(N-a*a)
assert a*a+b*b == N and gcd(a,b) == 1
assert (jacobi(c,C),jacobi(c,N)) == (1,-1)
assert (14**2+C*N)%37 == 0 and jacobi(37,C) == -1
w = (C*N+1)//2
assert gcd(w,2*C*N) == 1
assert (jacobi(w,C),jacobi(w,N),w%4) == (1,-1,3)
assert [(isqrt(B-1)+1).bit_length()
        for B in (4*C+N,C+16*N)] == [418,418]
print("literal checks passed")
