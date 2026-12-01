from math import gcd, isqrt

def half(n, c, f, x, y, m, s=1):
    N = n*s*s-c*c
    D = n*N*f*f
    assert n*x*x+N*f*f*y*y == m*m
    assert gcd(x,y) == gcd(m,2*D*s) == 1
    a = pow(x,-1,abs(y))
    b = (1-a*x)//y
    R = -n*x*b+N*f*f*y*a
    assert (R*R+D)%(m*m) == 0 and gcd(2*R,m) == 1
    r = R%m
    return m,2*r,(r*r+D)//m

def reduce_form(a,b,c):
    while True:
        q = (a-b)//(2*a)
        b,c = b+2*a*q,c+b*q+a*q*q
        if a<c or (a==c and b>=0):
            return a,b,c
        a,b,c = c,-b,a

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c = 2370
N = C-c*c
assert not rem and C.bit_length() == 832
assert (C%8,c%4,N%8,gcd(C,N)) == (1,2,5,1)
r = pow(2,(N-1)//4,N)
assert (r*r+1)%N == 0
u,a = N,r
while a*a>N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b == N and gcd(a,b) == 1
assert (a.bit_length(),b.bit_length()) == (416,416)

assert half(41,6,2,1,2,11) == (11,14,79)
assert 4361 == 7**2*89 == 66**2+5 and 89 == 5**2+8**2
assert half(89,66,2,31,4,293,7)[0]%4 == 1

D,R = 73*37,257
assert R%5 == 2 and (R*R+D)%5**4 == 0
assert reduce_form(5**4,2*R,(R*R+D)//5**4) == (37,0,73)
assert half(73,6,2,3,4,55)[0]%4 == 3
print("literal hypotheses and conductor comparison verified")
