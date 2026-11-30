from itertools import combinations, product
from math import gcd, isqrt, prod

def square_relations(values):
    atoms = {}

    def add(n, mask):
        if n > 1:
            atoms[n] = atoms.get(n, 0) ^ mask

    for j, n in enumerate(values):
        add(n, 1 << j)
    while True:
        hit = next(((a, b, g) for a, b in combinations(atoms, 2)
                    if (g := gcd(a, b)) > 1), None)
        if hit is None:
            break
        a, b, g = hit
        u, v = atoms.pop(a), atoms.pop(b)
        add(a//g, u)
        add(b//g, v)
        add(g, u ^ v)

    rows = {}

    def reduce(mask):
        while mask and mask.bit_length() in rows:
            mask ^= rows[mask.bit_length()]
        return mask

    for n, mask in atoms.items():
        if isqrt(n)**2 != n and (r := reduce(mask)):
            rows[r.bit_length()] = r
    # Odd weight occurs in the kernel iff the all-ones row
    # is outside the row span.
    odd = bool(reduce((1 << len(values))-1))
    return len(atoms), len(rows), odd

def edges(v):
    for h in product((1,), (1,-1), (1,-1)):
        q, r = divmod(sum(x*y for x,y in zip(v,h)), 3)
        if r == 0:
            yield h, tuple(x-2*q*y for x,y in zip(v,h))

def anchor(D, z, x, y):
    M = D-z*z
    assert z % 2 == 0 and M == x*x+y*y and M > 0
    assert gcd(M, 2*D) == gcd(x,y) == 1
    return M

C, rem = divmod(
    3**540+5**270+7986363-3**113-5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832 and C % 24 == 17
M = C-2370**2
r = pow(2, (M-1)//4, M)
assert r*r % M == M-1
a, b = M, r
while b*b > M:
    a, b = b, a % b
v = (b, isqrt(M-b*b), 2370)
assert sum(x*x for x in v) == C and gcd(*v) == 1

vertices = [v]
for h, w in edges(v):
    _, u = next((j,u) for j,u in edges(w) if j != h)
    vertices.extend((w,u))

Ms = []
for v in vertices:
    for j, z in enumerate(v):
        if z % 2 == 0:
            x, y = (q for i,q in enumerate(v) if i != j)
            Ms.append(anchor(C,z,x,y))
assert len(set(Ms)) == len(Ms) == 10

shared = (5,13,17,53)
remainders = []
for M in Ms:
    for p in shared:
        while M % p == 0:
            M //= p
    remainders.append(M)
assert all(isqrt(n)**2 != n for n in remainders)
assert all(gcd(a,b) == 1 for a,b in combinations(remainders,2))
assert all(gcd(n,prod(shared)) == 1 for n in remainders)
assert square_relations(Ms) == (14,10,False)
print("literal", len(Ms), square_relations(Ms))

D = 13481
Z = (66,80,114)
Ms = [anchor(D,z,x,y) for z,x,y in
      ((66,17,94),(80,5,84),(114,1,22))]
assert Ms == [9125,7081,485] and all(isqrt(M)**2 != M for M in Ms)
assert square_relations(Ms)[1:] == (2,True)
B = isqrt(prod(Ms))
u, v = 1, 0
for z in Z:
    u, v = z*u+D*v, u+z*v
assert (u,v,B) == (4106980,35405,177025)
assert u*u-D*v*v == -B*B
rho = u*pow(B,-1,D) % D
assert rho == 10808 and (rho*rho+1) % D == 0
assert (116-5*rho) % D == 0 and D == 116**2+5**2
a0 = isqrt(D)
a, P, Q = a0, 0, 1
for j in range(1,15):
    P = a*Q-P
    Q = (D-P*P)//Q
    a = (a0+P)//Q
    assert (P == a0 and Q == 1) == (j == 14)
print("positive", D, Ms, rho, 14)

for D, items in ((161,((2,6,11),(4,1,12),(6,2,11))),
                 (833,((2,10,27),(6,11,26),(8,12,25)))):
    Ms = [anchor(D,*item) for item in items]
    assert all(pow(M,3,7) == 6 for M in Ms)
    assert not square_relations(Ms)[2]
    print("inert control", D, Ms, D % 343)
assert 161 % 49 == 14
assert 833 == 7**2+28**2 and 833 % 343 == 147
