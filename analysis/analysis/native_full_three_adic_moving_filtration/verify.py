from fractions import Fraction
from math import gcd, isqrt, lcm

def block(r, j, p):
    assert p % 4 == 3
    assert all(p % d for d in range(2, isqrt(p)+1))

    def order(a):
        return next(k for k in range(1, p) if pow(a,k,p) == 1)

    C = 3**j
    I, o = order(9), order(5)
    D = lcm(C, o//gcd(o,18))
    inv8 = pow(8,-1,C)
    table = [[0]*p for _ in range(C)]
    xs = [pow(9,i,p) for i in range(I)]

    for v in range(D):
        d = 3+18*v
        residue = (pow(5,d,27*C)-r) % (27*C)
        assert residue % 27 == 0
        w = (residue//27)*inv8 % C
        y = pow(5,d,p)
        for x in xs:
            table[w][(x+y) % p] += 1

    N = I*D
    assert all(sum(row)*C == N for row in table)
    H = C//3
    num = sum((3*table[a][b] -
               sum(table[a%H+k*H][b] for k in range(3)))**2
              for a in range(C) for b in range(p))
    return Fraction(num,C*p*N*N)

assert pow(5,18,81) == 55
for r in (71,179):
    assert [block(r,j,p) for j,p in [(1,163),(2,163),(2,811)]] == [
        Fraction(82,3208329), 0, Fraction(406,17958277125)]

    j, C = 3, 27
    for d in (3,21,39,57):
        s = 3**6 + 5**d
        assert (s-r) % 27 == 0
        w = ((s-r)//27)*pow(8,-1,C) % C
        start = (s-r)//216 + 1
        for k in range(start,start+C):
            remainder = r+216*k-s
            assert remainder > 0
            for a in range(1,j+1):
                assert ((remainder % 3**(a+3) == 0)
                        == ((k-w) % 3**a == 0))

print("native protected filtration controls passed")
