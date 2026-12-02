from itertools import product
from math import gcd, isqrt, prod

T = 3**8
D = [d for d in range(1, 8722) if 8721 % d == 0]
F, W, K = {}, {}, {}
for d in D:
    F[d], rem = divmod(T**d + 1, prod(F[j] for j in F if d % j == 0))
    assert rem == 0
    W[d] = F[d] // (2 if d == 1 else 1)
    K[d] = 8 * sum(gcd(i, d) == 1 for i in range(1, d + 1))

def v(d, modulus):
    return W[d] * pow(3, -K[d], modulus) % modulus

m = W[9]
assert m == 79766443076590080326881 == T**6 - T**3 + 1
active = (3, 27, 51, 153, 171)
expected = {
    1: (T + 1) * pow(2*T, -1, m),
    3: (T*T - T + 1) * pow(T, -2, m),
    27: 3, 51: T*T, 153: 17 * pow(T, -3, m), 171: 19,
}
assert all(v(d, m) == expected.get(d, 1) % m
           for d in D if d not in (9, 17))
for signs in product((-1, 0, 1), repeat=len(active)):
    rho = 9*v(1, m)*prod(pow(v(d, m), j, m)
                         for d, j in zip(active, signs)) % m
    assert gcd(rho*rho - 1, m) == 1

p = 16417
assert all(p % i for i in range(2, isqrt(p) + 1))
assert W[513] % p == 0 and pow(T, 1026, p) == 1
assert all(pow(T, 1026//j, p) != 1 for j in (2, 3, 19))
assert all(pow(10, (p-1)//j, p) != 1 for j in (2, 3, 19))

logs = {pow(100, i, p): i for i in range(8208)}
axes = [d for d in D if d not in (1, 17, 513)]
weights = [logs[v(d, p)**2 % p] for d in axes]
offset = logs[(9*v(1, p))**2 % p]
assert offset == 49
assert weights == [4790, 5607, 7678, 171, 7793, 602, 568,
                   2349, 3443, 1552, 6476, 1256, 6993]

b, c = 3**46189, 3**11305
A, B = (b*b - c*c)//2, (b*b + c*c)//2
assert A % p == 9356 and B % W[513] == 0
assert gcd(A, W[513]) == 1
S = (1, 27, 51, 171)
for R, want, G in [
    ((57, 459), (1322, 0, 0, 16417), 806),
    ((459,), (1034, 602, 2794, 1), 5259),
]:
    e = 2 - sum(K[d] for d in S) + sum(K[d] for d in R)
    X = 3**e * prod(W[d] for d in S)
    Y = prod(W[d] for d in R)
    r, s = abs(X*X - Y*Y)//2, X*Y
    assert e % 4 == 2 and gcd(X, Y) == gcd(r, s) == 1
    assert B % s == 0 and s < 3*r < 9*s
    assert 1000*(r*r + s*s) < 2834*b*b
    assert ((r*r+s*s)*(A*A*s*s+B*B*r*r)
            <= (2*b**4+25)*r*r*s*s)
    ix = (offset + sum(w*((d in S)-(d in R))
                       for d, w in zip(axes, weights))) % 8208
    assert (e, ix, r % p, gcd(r, W[513])) == want
    assert gcd(r, W[3]) == gcd(r, W[9]) == 1
    q = 73**2
    N = ((A*pow(r, -1, q))**2 + (B*pow(s, -1, q))**2) % q
    assert ((r*r+s*s)*G + N*pow(G, -1, q)) % q == 2
    print(want, G)
