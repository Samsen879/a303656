from math import gcd, isqrt, prod

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832
T = 39929*C
s = isqrt(T)
assert T.bit_length() == 848 and s*s < T
r, rem = divmod(25000**2*(3**113-7986363)+8*5**70+1, 9)
ps = (3, 37, 41, 1627, 67362697,
      114399845016951322909879911366867541743002035181)
roots = (1, 22, 14, 554, 57403127,
         62116241460059386400502626236697586857177715760)
assert rem == 0 and r == prod(ps)

states = [(1, 0)]
for p, z in zip(ps, roots):
    assert 0 < z < p and (z*z-T) % p == 0
    states += [(D*p, R+D*((v-R)*pow(D, -1, p) % p))
               for D, R in states for v in (z, -z)]
assert len(set(states)) == 729

def row(j, i):
    D, R = states[j]
    u, v, h0, h1, b0, b1 = -R, D, 0, 1, 1, 0
    for _ in range(i+1):
        w = (s+u)//v
        h, b = w*h1+h0, w*b1+b0
        u = w*v-u
        v, rem = divmod(T-u*u, v)
        assert rem == 0 and v > 0
        h0, h1, b0, b1 = h1, h, b1, b
    a = D*h+R*b
    assert a*a-T*b*b == (-1)**(i+1)*D*v and gcd(C, v) == 1
    return a, b, D, v

ids = [(676, 20173), (727, 13476), (660, 1527), (695, 564), (704, 22784)]
rows = [row(*key) for key in ids]
assert [v[2] for v in rows] == [r, r, r//3, r, r]
for a, b, D, Q in rows:
    assert gcd(a, b) == 1 and gcd(r, D*Q) == D and b*(r//D) < 2**40334

for j, i, k in ((708, 20009, 0), (695, 13318, 1),
                (692, 1603, 2), (724, 1615, 2)):
    a, b, _, _ = row(j, i)
    assert (a, b) == (3*rows[k][0], 3*rows[k][1])

p1 = 69852126908257481
p2 = 1651776657511840695504078621593304158506769321
p3 = 559453322002648661905201128363755403592286465847032194497336559907236920885743998027488955307114055388285577
p4 = 9155819068882087169902956326497609810222950440624340116855850180679228754632417627132837278090807373337384719277646886501
known = (5, 61, 2215092667, 260921361413)
assert all(q > 1 and all(q%d for d in range(2,isqrt(q)+1)) for q in known)
for k, f in ((1, p1*p2), (2, p3), (4, p4)):
    _, _, D, Q = rows[k]
    v, rem = divmod(Q, f)
    assert rem == 0 and gcd(v, f) == 1 and f > D

A = 80878592919236625515379776392118421081260006964153989946186269560032447747786757141485994178152747
F = prod(known)
assert rows[3][3] == 9*F*A and gcd(F, A) == 1 and isqrt(A)**2 != A
assert (r-1)//F == 323696435191864631328965840255929168921
print('PASS: exact primitive signed rows and prime factors, with separate ECPP verification')
