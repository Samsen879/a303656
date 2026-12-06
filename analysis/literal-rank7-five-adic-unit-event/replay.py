from math import gcd, isqrt

def prime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))

def weight(a,b,h):
    i,m = 2,5
    for _ in range(h-1):
        i += m*(-((i*i+1)//m)*4 % 5)
        m *= 5
    assert m == 5**h and (i*i+1)%m == 0
    assert gcd(a*a+b*b,5) == 1
    u = (a+i*b)*pow(a-i*b,-1,m)%m
    w = pow(u,4,m)

    L = 0
    for j in range(h-1):
        p = 5**(j+1)
        v = w*pow(6,-L,5*p)%(5*p)
        assert (v-1)%p == 0
        L += 5**j*((v-1)//p)
    assert pow(6,L,m) == w
    return L

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

N = 3**540+5**270-3**113-5**200+7986363
C,r = divmod(N,441*39929)
assert r == 0 and C.bit_length() == 832
assert gcd(C,210*39929) == 1 and C%5 == 4
assert prime(39929) and 100**2+173**2 == 39929
assert N % 3**3 == 9 and N % 7**3 != 0 and N % 49 == 0

L = weight(100,173,90)
assert L == 107046454299472295799254809308067479327472944875691610866926085
assert L%25 == 10
for h in range(86,91):
    assert weight(100,173,h) == L%5**(h-1)

p,q = (3,2),(7,-2)
assert 3**2+2**2 == 13 and 7**2+2**2 == 53
assert prime(13) and prime(53) and 13*53 == 689
assert [weight(*z,3) for z in ((100,173),p,q)] == [10,21,19]
assert (10+21+19)%25 == 0
a,b = mul((100,173),mul(p,q))
X,Y = 21*a,21*b
assert (X,Y) == (23436,107625)
assert X*X+Y*Y == 441*39929*689 and Y%125 == 0
F = 125
r = X%(F*F)
j,k = (X-r)//(F*F),Y//F
assert (r+F*F*j)**2+(F*k)**2 == 441*39929*689

assert prime(41189) and 142**2+145**2 == 41189
assert (41189-689)%(3**4*5**3) == 0
assert weight(142,145,3) == 2
assert all((10+s*2)%25 for s in (1,-1))
assert 2189 == 11*199 and 2189%121 != 0 and prime(11)

print("exact unit event and matched controls verified; literal C UNKNOWN")
