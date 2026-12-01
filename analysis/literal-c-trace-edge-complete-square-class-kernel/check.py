from math import gcd, isqrt, prod

C, z = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert z == 0 and C.bit_length() == 832
T = 39929*C
s = isqrt(T)
assert s*s < T
r, z = divmod(25000**2*(3**113-7986363)+8*5**70+1, 9)
ps = (3, 37, 41, 1627, 67362697,
      114399845016951322909879911366867541743002035181)
rs = (1, 22, 14, 554, 57403127,
      62116241460059386400502626236697586857177715760)
assert z == 0 and r == prod(ps) and gcd(r, C) == 1

O, dets = [(1, 0)], [1]
for p, z in zip(ps, rs):
    assert 0 < z < p and (z*z-T) % p == 0
    O += [(D*p, R+D*((a-R)*pow(D, -1, p) % p))
          for D, R in O for a in (z, -z)]
    dets += [k*p for k in dets]
assert len(set(O)) == 729 and len(set(dets)) == 64

ids = [(644,20267),(651,20034),(659,18633),(660,1527),(663,13336),
       (667,5907),(676,20173),(683,20128),(684,3847),(685,8449),
       (691,18611),(692,1603),(695,564),(695,13318),(701,9595),
       (702,16780),(704,22784),(708,20009),(715,19836),(723,18843),
       (724,1615),(726,3919),(727,13476),(727,19215)]

def anchor(j, i):
    D, R = O[j]
    u, v, h0, h1, b0, b1 = -R, D, 0, 1, 1, 0
    for _ in range(i+1):
        w = (s+u)//v
        h, b = w*h1+h0, w*b1+b0
        u = w*v-u
        v, rem = divmod(T-u*u, v)
        assert rem == 0 and v > 0
        h0, h1, b0, b1 = h1, h, b1, b
    a = D*h+R*b
    m = (-1)**(i+1)*D*v
    assert a*a-T*b*b == m
    g = gcd(a, b)
    return a//g, b//g, m//(g*g)

anchors = {anchor(*key): key for key in ids}
old = {m for _, _, m in anchors}
assert len(anchors) == len(old) == 14

edges, pairs = set(), set()
count, shared = 0, False
for a, b, m in anchors:
    d = pow(a, -1, b)
    c = (a*d-1)//b
    assert a*d-b*c == 1
    L = a*c-T*b*d
    for k in dets:
        S = isqrt(T*k*k)
        xs = set()
        for f in (S, -S-1):
            lo = f-(f-k*L) % abs(m)
            xs.update((lo, lo+abs(m)))
        for x in xs:
            c0, j = divmod(a*x+T*b*k, m)
            d0, l = divmod(b*x+a*k, m)
            assert j == l == 0 and a*d0-b*c0 == k
            assert a*c0-T*b*d0 == x
            N, j = divmod(x*x-T*k*k, m)
            assert j == 0 and N != 0
            g = gcd(k, gcd(c0 % k, d0 % k))
            V, j = divmod(N, g*g)
            assert j == 0 and gcd(C, V) == 1
            assert gcd(C, (a % C)*(d0 % C)+(b % C)*(c0 % C)) == 1
            if anchors[a, b, m] == (726, 3919) and k == r:
                shared |= m*V < 0 and gcd(m, V) == 23*r
            edges.add((m, V))
            if d0 < 0 or (d0 == 0 and c0 < 0):
                c0, d0 = -c0, -d0
            pairs.add((c0//g, d0//g))
            count += 1

new = {v for _, v in edges}
trace = {m*v for m, v in edges}
N = sorted(old | new)
assert shared
assert (count, len(pairs), len(edges), len(new), len(trace)) == (
    2189, 1774, 1774, 1774, 1774)
assert len(N) == 1788 and all(gcd(C, n) == 1 for n in N)
assert not trace.intersection(N)

# Each private block contains the full prime powers unique to its row.
layers = [list(map(abs, N))]
while len(layers[-1]) > 1:
    a = layers[-1]
    layers.append([a[j]*a[j+1] if j+1 < len(a) else a[j]
                   for j in range(0, len(a), 2)])
rem = layers[-1]
for a in layers[-2::-1]:
    rem = [rem[j//2] % (v*v) for j, v in enumerate(a)]
for v, u in zip(layers[0], rem):
    assert u % v == 0
    g = gcd(v, u//v)
    private = v//gcd(v, pow(g, v.bit_length(), v))
    assert isqrt(private)**2 != private

print("Independent endpoint classes and complete trace relations",
      len(N), len(trace))
