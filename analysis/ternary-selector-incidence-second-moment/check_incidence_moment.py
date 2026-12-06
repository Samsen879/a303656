from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


q, n, m = 25, 625, 6
T = n
assert q*q == n and gcd(m, n) == 1
H = F(T, m)


def dot(x):
    return x[0] + x[1] - x[2]


def occupancy(mapping):
    inverse = Counter(mapping)
    assert sum(inverse.values()) == q
    collision_pairs = sum(k*(k-1) for k in inverse.values())
    v_squared = F(sum(k*k for k in inverse.values()), q)
    assert v_squared == 1 + F(collision_pairs, q)
    return inverse, v_squared, collision_pairs


affine = {}
for rho in (3, 5):
    mapping = [(rho*h) % q for h in range(q)]
    fibers, v2, tail = occupancy(mapping)
    assert set(fibers.values()) == {gcd(rho, q)}
    assert v2 == gcd(rho, q) and tail == q*(gcd(rho, q)-1)
    affine[rho] = fibers

K = 4
mapping = [0 if r < K else r for r in range(q)]
clustered, v2, tail = occupancy(mapping)
assert clustered[0] == K and all(clustered[r] == 0 for r in range(1, K))
assert v2 == F(37, 25) and tail == 12

# Exact grid folding and cyclic convolution with actual inverse occupancies.
def kernel(D, t):
    t %= 1
    distance = min(t, 1-t)
    return min(D, 1/distance) if distance else F(D)


for fibers in (affine[3], affine[5], clustered):
    for t in (F(0), F(1, 7), F(5, 13)):
        weights = [sum(kernel(T, (v+j*q+t)/n) for j in range(n//q))/n
                   for v in range(q)]
        assert sum(weights) == sum(kernel(T, (a+t)/n) for a in range(n))/n
        for r in (-1, 0, 1, q-1):
            folded = sum(fibers[b]*weights[(b+r) % q] for b in range(q))
            direct = sum(fibers[a % q]*kernel(T, (a+r+t)/n) for a in range(n))/n
            assert folded == direct

# The concentrated inverse fiber is attained by actual thin-slab differences.
B_slab = 90
thick = ((1, 1), (1, 2), (2, 1))
deltas = {
    (q*j+r1, q*k+r2, q*(j+k)+r3)
    for j, k in thick for r1, r2, r3 in product(range(K), repeat=3)
}
assert len(deltas) == len(thick)*K**3 == 192
bases = {(a,b,a+b+c) for a,b in product(range(3, 8), repeat=2)
         for c in range(-2, 3)}


def in_shift_set(h):
    return all(0 <= z <= H for z in h) and abs(m*dot(h)) <= B_slab


for h in deltas:
    assert all(0 < hi <= H for hi in h) and abs(m*dot(h)) <= 2*m*(K-1)
    assert all(mapping[hi % q] == 0 for hi in h)
    for hi in h:
        eps = F(m*hi, 100*T*T)
        gamma = -F(hi, n) + eps
        assert round(n*gamma) == -hi and n*gamma != -hi
        theta = F(1, 100*T)
        assert kernel(T, F(hi, n)+gamma+theta) == T
        assert kernel(T, F(hi, n)+gamma-theta) == T
        assert kernel(B_slab, theta) == B_slab
    assert all(in_shift_set(v) and in_shift_set(tuple(a+b for a,b in zip(v,h)))
               for v in bases)
assert len(bases) == 125

# Genuine affine chirps, with the exact two endpoint atoms and midpoint signs.
B = 9
I = range(36)
box = set(product(I, repeat=3))
D = lcm(2*m*n, 200*T*T)


def admit(j, left, right):
    return (0 < j or (left and j == 0)) and (j < B or (right and j == B))


def add(x, y, sign=1):
    return tuple(a+sign*b for a,b in zip(x,y))


for rho in (3, 5):
    phase_scale = rho*(D//(2*m*n)) + D//(200*T*T)

    def phase(x):
        return phase_scale*x*x

    def spectrum(points):
        return Counter(sum(map(phase, x)) % D for x in points)

    literal = {(l,r): {x for x in box if admit(dot(x),l,r)}
               for l,r in product((False,True), repeat=2)}
    hist = {key:spectrum(points) for key,points in literal.items()}
    atoms = [spectrum(x for x in box if dot(x) == j) for j in (0,B)]
    assert [sum(a.values()) for a in atoms] == [666,900]
    for gate in (False,True):
        assert hist[True,gate] == hist[False,gate] + atoms[0]
        assert hist[gate,True] == hist[gate,False] + atoms[1]

    for h0 in ((1,1,2),(1,1,1),(1,-1,1),(2,1,1)):
        for sign in (-1,1):
            h = tuple(sign*z for z in h0)
            half = tuple(m*z//2 for z in h)
            s_half = dot(half)
            rows = [{x+d for x in I} & {x-d for x in I} for d in half]
            mode_phases = []
            for hi in h:
                residual = F(m*hi, 100*T*T)
                motion = F((rho-1)*hi,n) + residual
                integer_shift = round(n*motion)
                assert (hi+integer_shift) % q == (rho*hi) % q
                assert abs(residual) <= F(1,100*T) and residual != 0
                phase_frequency = (F(hi+integer_shift,n)+residual)*D
                assert phase_frequency.denominator == 1
                mode_phases.append(int(phase_frequency))
            for (l,r),points in literal.items():
                direct = {add(x,half,-1) for x in points if add(x,half,-2) in points}
                kept = {x for x in product(*rows)
                        if admit(dot(x)+s_half,l,r) and admit(dot(x)-s_half,l,r)}
                assert direct == kept
                by_phase = Counter(
                    sum(phase(a+b)-phase(a-b) for a,b in zip(x,half)) % D
                    for x in direct
                )
                by_grid = Counter(sum(u*v for u,v in zip(mode_phases,x)) % D for x in kept)
                assert by_phase == by_grid

expT, expm, expB, expq = F(4,5), F(3,8), F(57,80), F(2,5)
expH, expL = expT-expm, expB-expm
assert expq-expH == -F(1,40)
assert expq - (expH+expL)/2 + 2*expm-expT == -F(1,32)
assert expq-expH + expm-expT/2 == -F(1,20)
assert (expq/2+expH)/3 == F(5,24)
assert 3*(F(5,24)-expq/2) == F(1,40)
assert expL-F(5,24) == F(31,240)
print("V^2 affine rho=3,5: 1, 5; concentrated V^2: 37/25")
print("exact folded grids; 192 concentrated differences with 125 simultaneous-shift witnesses each")
print("both original endpoint levels: 666 and 900; all four closures and midpoint signs exact")
print("ternary occupancy threshold: X^(1/40); concentrated fiber threshold: X^(5/24)")
