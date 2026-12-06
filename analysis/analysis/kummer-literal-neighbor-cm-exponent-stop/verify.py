from hashlib import sha256
from math import gcd, isqrt, lcm

class Block(Exception):
    pass

def test(n, a, b, k):
    A = b*b-a**4
    P = (a*a % n, a*b % n)

    def checked(v):
        g = gcd(v, n)
        if 1 < g < n:
            d = gcd(n, pow(g, n.bit_length(), n))
            assert n % d == 0 and gcd(d, n//d) == 1
            raise Block(g, d)
        return g

    def add(P, Q):
        if P is None:
            return Q
        if Q is None:
            return P
        x,y = P
        u,v = Q
        if x == u:
            if (y+v) % n == 0:
                return None
            if y != v:
                checked(y+v)
                checked(y-v)
                raise AssertionError("inconsistent equal abscissas")
            num,den = 3*x*x+A,2*y
        else:
            num,den = v-y,u-x
        assert checked(den) == 1
        m = num*pow(den,-1,n) % n
        z = (m*m-x-u) % n
        return z,(m*(x-z)-y) % n

    assert checked(2*A) == 1
    assert (P[1]**2-P[0]**3-A*P[0]) % n == 0
    Q = None
    for bit in bin(k)[2:]:
        Q = add(Q,Q)
        if bit == "1":
            Q = add(Q,P)
    return Q

def orders(a,b):
    return ((a+1)**2+b*b,(a-1)**2+b*b,
            a*a+(b+1)**2,a*a+(b-1)**2)

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert not r
N = C-2370**2
u,a = N,pow(2,(N-1)//4,N)
assert (a*a+1)%N == 0
while a*a > N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b == N and gcd(a,b) == 1
M = orders(a,b)
assert [i for i,m in enumerate(M) if test(N,a,b,m) is None] == [0]
L = lcm(*M)
assert L.bit_length() == 3321
ends = [test(C,a,b,m) for m in (*M,L)]
assert None not in ends
assert [sha256(str(x).encode()).hexdigest()[:16] for x,y in ends] == [
    "c8ed99f96fac5a42","6dd56e059196d4a7","0ca735e545fea8cb",
    "d114363704042953","1e61e22b0b410753"]

assert test(29,5,2,26) is None
for n,k,expected in [(65,40,(5,5)),(1793,26,(11,11))]:
    try:
        test(n,5,2,k)
    except Block as exc:
        assert exc.args == expected
    else:
        raise AssertionError("missing control block")
assert 65 == 29+6**2 == 8**2+1
assert 1793 == 29+42**2 and 1793%11 == 0 and 1793%121 != 0
print("literal tests completed; both saturated controls passed")
