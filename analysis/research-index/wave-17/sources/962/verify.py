from math import gcd, isqrt, lcm

Q = 103*131*151
P = 127*Q
G, D = 72*P**2, 16*Q**2
C, U, W = 20186395111860173428050, 696150, 156026934144900
K = C-U*(P+1)//2
labels = ((C,C), (K+U,U), (K,U+W))

def diff(m):
    modulus = G*m
    h = [(pow(3,a,modulus)+pow(5,b,modulus)) % modulus
         for a,b in labels]
    out = []
    for x in h[1:]:
        q,r = divmod((h[0]-x) % modulus, G)
        assert r == 0
        out.append(q)
    return tuple(out)

assert diff(64) == (4,57) and diff(81) == (54,63)
assert diff(127**2) == (12446,1467) and diff(41) == (8,40)
assert all(diff(p)[0]*diff(p)[1] % p for p in (103,131,151))
assert all(max(pair) <= C-8 for pair in labels[1:])

b = 27611
mu = 4+b*b
M = lcm(13716,8,Q,41**2)
assert M == 93953000248056 and b < M < 2**47
assert G*D < 2**108 and C > 410
assert mu % 13716 == 4613 and mu % 8 == 5 and mu % 41**2 == 205
assert tuple(D*mu % m for m in (64,27,103,127,131,151)) == (
    16,2,0,73,0,0)
assert [pow(mu % p,(p-1)//2,p) for p in (103,131,151)] == [102,130,150]
A = tuple(gcd(D*mu,d) for d in diff(D*mu))
assert A == (835700,61)
assert all(isqrt(D*mu//a)**2 != D*mu//a for a in A)

shifts = [3**a+5**b for a,b in ((4,3),(0,0),(2,1))]
assert shifts == [206,2,14]
for n, coords, expected in [
    (274, ((2,8),(4,16),(8,14)), (True,False)),
    (403, ((1,14),(1,20),(10,17)), (False,False)),
]:
    r = [n-h for h in shifts]
    assert shifts[0] < n <= 2*shifts[0]
    assert r == [x*x+y*y for x,y in coords]
    assert tuple(isqrt(r[0]*x)**2 == r[0]*x for x in r[1:]) == expected
assert gcd(68,272) == 68 and 272-68 == 68*1*3
print("PASS", mu, diff(41), A)
