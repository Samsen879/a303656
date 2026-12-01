from collections import Counter
from math import lcm, prod

P = (7, 11, 19, 31)
nu = (1, 2, 1, 1)
Q0 = prod(p**v for p, v in zip(P, nu))
S0 = 1 + 5**8
assert (Q0, S0) == (498883, 390626)
for p, v in zip(P, nu):
    for base, step in ((3, 360), (5, 11880)):
        assert pow(base, step, p**v) == 1
        assert pow(base, step, p**(v + 1)) != 1
assert pow(5, 3968, Q0) == 5**8 % Q0

q, e = 539, 43
Q = Q0*q

def order(a):
    return next(k for k in range(1, e) if pow(a, k, e) == 1)

K = lcm(order(pow(3, 360, e)), order(pow(5, 11880, e)))
assert K == 7

def hist(d0):
    f = [(pow(3, 360*i, Q)-1)//Q0 % q for i in range(1, 101)]
    g = [(pow(5, d0+11880*j, Q)-5**8)//Q0 % q for j in range(100)]
    a = [pow(3, 360*i, e) for i in range(1, 101)]
    b = [pow(5, d0+11880*j, e) for j in range(100)]
    direct = Counter(((u+v)%q, (h+k)%e)
                     for u, h in zip(f, a) for v, k in zip(g, b))
    grouped = Counter()
    for i in range(K):
        for j in range(K):
            assert len(set(a[i::K])) == len(set(b[j::K])) == 1
            for u, m in Counter(f[i::K]).items():
                for v, n in Counter(g[j::K]).items():
                    grouped[((u+v)%q, (a[i]+b[j])%e)] += m*n
    assert direct == grouped
    phase = Counter()
    for (sigma, _), n in direct.items():
        phase[sigma] += n
    return direct, phase

F, N = hist(8)
G, M = hist(3968)
assert sum(n*M[s] for s, n in N.items()) == 158898
assert sum(n*G[k] for k, n in F.items()) == 199

p, modulus = 11, 11**6
offset = pow(3, 720, modulus)
values = {((pow(3, 360*(2+p*u), modulus)-offset)//p**3) % p**3
          for u in range(p**3)}
assert len(values) == 1331

W = prod(P)**2
for r, d in ((71, 8), (179, 3968)):
    s = 3**360 + 5**d
    inv = pow(W, -1, 216)
    want = (r-s)*inv % 216
    a, b = next((a, b) for a in range(216) for b in range(216)
                if (a*a+b*b) % 216 == want)
    x = 1 + W*((a-1)*inv % 216)
    y = W*(b*inv % 216)
    even = s + W*(x*x+y*y)
    odd = even + 216*(10*pow(216, -1, W) % W)*W
    assert even % 216 == odd % 216 == r
    assert (even-s)//W % W == 1
    assert (odd-s)//W % W == 11
    assert (odd-s) % 11**3 == 0 and (odd-s) % 11**4 != 0
print("158898 phase collisions, 199 joint collisions, both parity controls passed")
