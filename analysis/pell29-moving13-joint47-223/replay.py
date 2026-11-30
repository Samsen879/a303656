from fractions import Fraction
from math import isqrt

R = 65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M = 773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240
W0, K0 = 1820, 429399056
B = W0**2

def pell(n, q):
    def mul(a, b):
        y, w = a
        u, z = b
        return (y*u+29*w*z)%q, (y*z+w*u)%q
    ans, g = (1, 0), (9801, 1820)
    while n:
        if n & 1:
            ans = mul(ans, g)
        g = mul(g, g)
        n //= 2
    return ans

def delta(w, k):
    return 1800*k*w*w-k*k+36*k-64

def value(k, num, den, q):
    w = pell(R+M*k, q)[1]
    return delta(w, K0+num*pow(den, -1, q)*(w*w-B)) % q

def crt(a, d, b, e):
    return a+d*((b-a)*pow(d, -1, e)%e)

def legendre(a, p):
    return pow(a%p, (p-1)//2, p)

def derivative_w(w, a, p):
    k = K0+a*(w*w-B)
    return (3600*k*w+2*a*w*(1800*w*w+36-2*k)) % p

assert pell(R, W0) == pell(M, W0) == (1, 0)
assert delta(W0, K0) == 1541373104**2

assert pell(R, 47**3) == (8789, 54764)
assert pell(M, 47**3) == (1, 16*47**2)
assert 8789%47 == 0 and 8789%47**2 != 0
assert value(0, 90305, 1, 47**3) == 0
assert derivative_w(9, 18, 47) == 1

assert pell(R, 223**3) == (1676715, 53106)
assert pell(M, 223**3) == (1, 7558808)
assert 1676715%223 and 7558808%223**2 == 0 and 7558808%223**3
assert [a for a in range(223) if value(0, a, 1, 223) == 0] == [50, 182]
assert [derivative_w(32, a, 223) for a in (50, 182)] == [151, 149]

L = 47**3*223**2
assert L == 5163013967
assert pell(R, 59) == pell(M, 59) == (1, 0)
for r223, a223, N, k, u47, u223, u59 in (
    (50, 11869, 3728355639, 79612, 6, 30, 37),
    (182, 31848, 915167631, 50844, 2, 138, 23),
):
    assert [a for a in range(r223, 223**2, 223)
            if value(0, a, 1, 223**2) == 0] == [a223]
    assert N == crt(90305*B%47**3, 47**3, a223*B%223**2, 223**2)
    assert 0 < N < 1800*B <= N+L
    A = N*(1800*B-N)
    assert all(isqrt(d*A)**2 != d*A for d in (1, 29))
    assert value(k, N, B, 47**5) == u47*47**4 and legendre(u47, 47) == 1
    assert value(k, N, B, 223**3) == u223*223**2 and legendre(u223, 223) == 1
    assert value(0, N, B, 59) == u59 and legendre(u59, 59) == 58
    print(N, k, u47, u223, u59)

q = 4259**2
assert pell(M, q) == (1, 0)
w = pell(R, q)[1]
assert (2*(40500*w**4+1620*w*w)+73)%q == 4259*4017
assert Fraction(1, 96)*Fraction(223, 448) == Fraction(223, 43008)
