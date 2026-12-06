from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import lcm

q, n, m = 25, 625, 6
T = n
signs = (1, 1, -1)
G = range(q)
B_slab = 90


def dot(x):
    return sum(a*b for a,b in zip(signs,x))


def mul(x):
    x1,x2,x3 = x
    return (2*x1+x2, x1+2*x2, x3)


def kernel(D, t):
    t %= 1
    d = min(t, 1-t)
    return min(D, 1/d) if d else F(D)


def line_key(b):
    return ((b[1]-b[0]) % q, (b[2]+b[0]) % q)


def line_moments(C):
    first, second = Counter(), Counter()
    for b,height in C.items():
        first[line_key(b)] += height
        second[line_key(b)] += height**2
    return F(max(first.values()),q), F(max(second.values()),q)


R, height = 3, 40
concentrated = {((-t) % q, (-t) % q, t):height for t in range(R)}
spread = {(0,t,0):height for t in range(R)}
assert F(sum(y*y for y in concentrated.values()), q**3) == F(192,625)
assert F(sum(y*y for y in spread.values()), q**3) == F(192,625)
assert line_moments(concentrated) == (F(24,5), F(192))
assert line_moments(spread) == (F(8,5), F(64))

# Every concentrated peak can be assigned disjoint genuine physical slab residues.
residue_pairs = tuple(product(range(q//2), repeat=2))
assert len(residue_pairs) >= R*height
bases = {(a,b,a+b+e) for a,b in product(range(3,8),repeat=2) for e in range(-2,3)}


def shift(h):
    return all(0 <= m*x <= T for x in h) and abs(m*dot(h)) <= B_slab


used = {}
for t in range(R):
    theta = F(t,n) + F(1,100*n)
    assert kernel(B_slab, theta) == B_slab
    for r1,r2 in residue_pairs[t*height:(t+1)*height]:
        h = (q+r1,q+r2,2*q+r1+r2)
        assert dot(h) == 0 and h not in used
        used[h] = t
        for j,hi in enumerate(h):
            at = -t*signs[j]
            eps = F(m*hi,100*T*T)
            gamma = F(at-hi,n)+eps
            assert round(n*gamma) == at-hi and n*gamma != at-hi
            assert kernel(T,signs[j]*theta + F(hi,n)+gamma) == T
        assert all(shift(v) and shift(tuple(a+b for a,b in zip(v,h))) for v in bases)
assert len(used) == 120 and len(bases) == 125

# Literal finite convolution identity and both Hölder inequalities, without float.
offset = (F(1,7*n), F(-3,11*n), F(0))
for C in (concentrated, spread):
    D1,D2_squared = line_moments(C)
    for t in (F(0),F(1,3),F(7,13)):
        w = [[sum(kernel(T,(v+j*q+sgn*t)/n+g) for j in range(n//q))/n
              for v in G] for sgn,g in zip(signs,offset)]
        w_norm = sum(w[0])*sum(w[1])*sum(w[2])
        A = []
        W = []
        for r in G:
            theta = (r+t)/n
            by_fold = sum(y*w[0][(b[0]+r)%q]*w[1][(b[1]+r)%q]*w[2][(b[2]-r)%q]
                          for b,y in C.items())
            direct = 0
            for b,y in C.items():
                leg = [sum(kernel(T,sgn*theta+F(a,n)+g) for a in range(bi,n,q))/n
                       for bi,sgn,g in zip(b,signs,offset)]
                direct += y*leg[0]*leg[1]*leg[2]
            assert by_fold == direct
            A.append(by_fold)
            W.append(F(q,n)*sum(kernel(B_slab,theta+F(j*q,n)) for j in range(n//q)))
        assert sum(A)/q <= w_norm*D1
        assert sum(x*x for x in A)/q <= w_norm**2*D2_squared
        weighted = sum(a*w_i for a,w_i in zip(A,W))/q
        assert weighted <= max(W)*w_norm*D1
        assert weighted**2 <= (sum(w_i*w_i for w_i in W)/q)*w_norm**2*D2_squared

# Every active principal inverse is unique. The actual fully active slab still
# gives a complete coordinate projection on its first two legs.
for d in (1,2,3):
    for active in combinations(range(3),d):
        seen = set()
        for r in product(G,repeat=d):
            h = [0]*3
            for i,ri in zip(active,r):
                h[i] = ri
            b = mul(h)
            seen.add(tuple(b[i]%q for i in active))
        assert len(seen) == q**d
left, right, joint = set(), set(), set()
for r1,r2 in product(G,repeat=2):
    h = (q+r1,q+r2,2*q+r1+r2)
    assert shift(h) and dot(h) == 0
    b = tuple(a%q for a in mul(h))
    joint.add(b)
    left.add((r1,b[0]))
    right.add((r2,b[1]))
assert len(joint) == len(left) == len(right) == q*q
assert all(sum(b == y for _,b in left) == q for y in G)
assert all(sum(b == y for _,b in right) == q for y in G)

# Exact signed array, real endpoint conventions and no cyclic wrap.
length, B = 36, 9
I = range(length)
box = set(product(I,repeat=3))
D = lcm(2*m*n,200*T*T)


def phase(x):
    return sum(a*b for a,b in zip(x,mul(x)))*(D//(2*m*n)) + (
        sum(a*a for a in x)*(D//(200*T*T))
    )


def admit(j,l,r):
    return (0 < j or (l and 0 == j)) and (j < B or (r and j == B))


def add(x,y,sgn):
    return tuple(a+sgn*b for a,b in zip(x,y))


def spectrum(points):
    return Counter(phase(x)%D for x in points)


hard = {(l,r):{x for x in box if admit(dot(x),l,r)}
        for l,r in product((False,True),repeat=2)}
endpoint0, endpointB = [spectrum(x for x in box if dot(x) == j) for j in (0,B)]
assert [sum(endpoint0.values()),sum(endpointB.values())] == [666,900]
for closure in (False,True):
    assert spectrum(hard[True,closure]) == spectrum(hard[False,closure]) + endpoint0
    assert spectrum(hard[closure,True]) == spectrum(hard[closure,False]) + endpointB

for v in ((1,0,0),(1,1,0),(1,0,1),(1,1,2),(1,1,1),(2,1,1)):
    for sgn in (-1,1):
        h = tuple(sgn*a for a in v)
        half = tuple(m*a//2 for a in h)
        b = mul(h)
        rows = [sorted({x+a for x in I} & {x-a for x in I}) for a in half]
        for i,hi in enumerate(h):
            if hi:
                eps = F(m*hi,100*T*T)
                gamma = F(b[i]-hi,n)+eps
                assert round(n*gamma) == b[i]-hi and n*gamma != b[i]-hi
        for (l,r),omega in hard.items():
            direct = {add(x,half,-1) for x in omega if add(x,half,-2) in omega}
            selectors = {j for j in range(-B,2*B+1)
                         if admit(j+dot(half),l,r) and admit(j-dot(half),l,r)}
            predicted = {x for x in product(*rows) if dot(x) in selectors}
            projected = {x for x in product(*rows)
                         if any((dot(x)-j) % (5*length+1) == 0 for j in selectors)}
            assert direct == predicted == projected
            by_phase = Counter((phase(add(x,half,1))-phase(add(x,half,-1)))%D
                               for x in direct)
            by_modes = Counter((sum(a*c for a,c in zip(b,x))*(D//n)
                                + sum(m*a*c for a,c in zip(h,x))*(D//(100*T*T)))%D
                               for x in predicted)
            assert by_phase == by_modes

t, b, m_exp, q_exp = F(4,5), F(57,80), F(3,8), F(2,5)
h_exp, l_exp, R_exp = t-m_exp, b-m_exp, t-b
assert q_exp/2-h_exp == -F(9,40)
assert q_exp - l_exp - R_exp/2 == F(3,160)
assert 3*(m_exp+t)/2 - (F(7,4)*t+b/2) == F(1,160)
print("joint principal inverses: unique; first two projected inverse counts: 25")
print("flat second moments: 192/625; line second moments: 192 versus 64")
print("120 exact slab allocations with 125 shift witnesses each; both folded Hölder tests exact")
print("literal endpoint atoms: 666 and 900; all four closures and signed midpoint phases exact")
