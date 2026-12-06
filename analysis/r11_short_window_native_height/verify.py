from array import array
from itertools import combinations, product
from math import isqrt, lcm

lo = (7, 11, 5, 23, 67, 43)
hi = (13, 17, 29, 73, 79, 97, 131, 193)
packet = (
    193,1931,3089,5791,6563,6949,10037,12739,14669,18143,
    19301,19687,21617,22003,26249,27407,27793,29723,30109,
    30881,31267,35899,36671,37057,39373,42461,44777,47093,
    49409,53269,57901,60217,62533,64849,69481,77201,
    91097,92641,100361,102677,106537,
)
wing = set(lo + hi + packet)
N = 5_000_000
sp = array("H", [0]) * (N + 1)
for q in range(2, isqrt(N) + 1):
    if not sp[q]:
        for i in range(q*q, N + 1, q):
            if not sp[i]:
                sp[i] = q

H, W = {}, {}
for p in range(5, N+1, 2):
    if sp[p]:
        continue
    f, t = [p], p-1
    while t > 1:
        q = sp[t] or t
        f.append(q)
        while t % q == 0:
            t //= q
    m = p if p % 4 == 3 else p*p
    ab = []
    for z in (9, 5**18):
        k = p-1 if m == p else p*(p-1)
        if p == 5 and z == 5**18:
            k = 1
        for q in f:
            while k % q == 0 and pow(z, k//q, m) == 1:
                k //= q
        ab.append(k)
    a, b = ab
    L = max((q for q in f if a % q == 0 or b % q == 0), default=1)
    if p >= L*L:
        H[p] = m, a, b
    if p in wing:
        assert p < L*L
        W[p] = m, a, b
assert len(H) == 53474 and all(p == r[0] and p%4 == 3 for p,r in H.items())

def label(row, x, y):
    m = row[0]
    return (pow(9, x, m) + pow(5**18, y, m)) % m

assert [W[p][1] for p in lo] == [3,5,10,11,11,21]
assert min(W[p][1] for p in hi) > 35
for k in (34, 35):
    A,B,C,D,E = ([sum(1<<i for i in range(r,k,a)) for r in range(a)]
                 for a in (3,5,10,11,21))
    DD = [u|v for u,v in combinations(D,2)]
    assert max((a|b|c|d|e).bit_count()
               for a,b,c,d,e in product(A,B,C,DD,E)) == 26
starts = (0,1,2,3,6,8,4,5,7,10,13,19,20,23)
nu = {p:label(W[p],r,1) for p,r in zip(lo+hi,starts)}
assert all(any(label(W[p],x,1) == nu[p] for p in nu) for x in range(34))
assert all(label(W[p],34,1) != nu[p] for p in nu)

hq = {p for p,(_,a,b) in H.items() if a%193 == 0 or b%193 == 0}
panel = hq | wing
assert (len(hq),len(panel)) == (692,746)
R = H | W
assert sum((4620+R[p][1]-1)//R[p][1] for p in panel-set(lo)) == 1302
assert 4620 - (2*(2310-13*7*9) + 1302) == 336

p = 1299079
assert H[p] == (p,649539,72171)
assert [q for q,r in H.items() if r[1] % 3**10 == 0] == [p]
old = H | {q:W[q] for q in lo+hi if q != 193}
rest = [r for q,r in old.items() if q != p]
D,E = [lcm(*(r[i] for r in rest)) for i in (1,2)]
X,Y = [lcm(*(r[i] for r in old.values())) for i in (1,2)]
assert (D.bit_length(),E.bit_length(),X//D,Y//E) == (3906,3904,3,3)
assert all(label(r,x,E) != 0 for r in rest for x in (0,1,D))
assert [label(H[p],x,E) for x in (0,1,D)] == [927327,927335,1299078]

a,b = 1817328591142,71239178828
n = a*a + b*b + 9 + 5**54
assert n == 55511151231261134779410365658905333382
for p,(x,y) in zip((19,31,71,127),product(range(2),range(1,3))):
    r = n - 9**x - 5**(18*y)
    assert p in H and r > 0 and r % (p*p) == p
print("PASS: sharp 35; 746 rows retain 336; CRT freeze; true 2x2 failure")
