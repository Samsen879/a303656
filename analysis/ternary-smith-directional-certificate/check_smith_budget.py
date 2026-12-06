from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod


sigma = (1, 1, -1)
PLUS = ((2, -1, 1), (-1, 2, 1), (1, 1, 2))
MINUS = ((11, 2, -5), (2, -7, 4), (-5, 4, -1))
PARTIAL = ((1, 0, 0), (0, 1, 0), (0, 0, 5))


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def mv(M, x):
    return tuple(dot(row, x) for row in M)


def det(M):
    if len(M) == 0:
        return 1
    return sum((-1)**j*c*det(tuple(row[:j]+row[j+1:] for row in M[1:]))
               for j,c in enumerate(M[0]))


def smith(M):
    rows, cols = len(M), len(M[0])
    out, previous = [], 1
    for size in range(1, min(rows, cols)+1):
        divisor = 0
        for rr in combinations(range(rows), size):
            for cc in combinations(range(cols), size):
                minor = tuple(tuple(M[i][j] for j in cc) for i in rr)
                divisor = gcd(divisor, det(minor))
        if divisor == 0:
            break
        assert divisor % previous == 0
        out.append(divisor//previous)
        previous = divisor
    return tuple(out)


def kernel_count(M, q):
    smith_values = smith(M)
    return q**(len(M[0])-len(smith_values))*prod(gcd(q,u) for u in smith_values)


def image_index(M, q):
    return q**len(M)*kernel_count(M,q)//q**len(M[0])


def smith_profile(M,s,v,q):
    k = kernel_count(M,q)
    k0 = kernel_count(M+(s,),q)
    append = tuple(row+(u,) for row,u in zip(M,v))
    block = tuple(row+(-u,) for row,u in zip(M,v))+(s+(0,),)
    ell = k//image_index(append,q)
    nu = kernel_count(block,q)
    g = q*k0//k
    delta = ell*nu//k
    assert q % ell == g % delta == q % g == 0
    tau = g//delta
    assert (q//ell) % tau == 0
    return (k,k0,g,ell,delta,tau)


def moments_from_profile(profile,W,p):
    _,k0,g,ell,delta,tau = profile
    a,b = divmod(W,g)
    return F(k0**p,ell*tau)*(tau*a**p+((a+1)**p-a**p)*((b+delta-1)//delta))


def line_key(b,v,q):
    assert v[0] in (-1,1)
    shift = b[0]*v[0]
    return tuple((x-shift*y)%q for x,y in zip(b[1:],v[1:]))


def enumerate_profile(M,s,v,q):
    outputs = [(h,tuple(x%q for x in mv(M,h))) for h in product(range(q),repeat=len(M))]
    zero = (0,)*len(M)
    kernel = [h for h,b in outputs if b == zero]
    along = [h for h,b in outputs if all(x == 0 for x in line_key(b,v,q))]
    line_image = {b for _,b in outputs if all(x == 0 for x in line_key(b,v,q))}
    k, k0 = len(kernel), sum(dot(s,h)%q == 0 for h in kernel)
    g = gcd(q,*(dot(s,h) for h in kernel))
    delta = gcd(q,*(dot(s,h) for h in along))
    assert len(along) == len(line_image)*k
    return (k,k0,g,q//len(line_image),delta,g//delta), outputs


def line_max_moment(count,v,q,p):
    by_line = Counter()
    for b,y in count.items():
        by_line[line_key(b,v,q)] += y**p
    return F(max(by_line.values(),default=0),q)


def hard(lo,hi,left,right):
    return range(lo+(not left),hi+right)


for q in (5,25):
    for M in (PLUS,MINUS,PARTIAL):
        for d in (1,2,3):
            for J in combinations(range(3),d):
                sub = tuple(tuple(M[i][j] for j in J) for i in J)
                s = tuple(sigma[i] for i in J)
                matrix_profile = smith_profile(sub,s,s,q)
                independent,outputs = enumerate_profile(sub,s,s,q)
                assert matrix_profile == independent
                specs = [(0,0),(-1,1),(q-3,q),(-4,6)]
                for lo,hi in specs:
                    for lc,rc in product((False,True),repeat=2):
                        levels = hard(lo,hi,lc,rc)
                        if len(levels) > q:
                            continue
                        gate = {a%q for a in levels}
                        count = Counter(b for h,b in outputs if dot(s,h)%q in gate)
                        for p in (1,2,3):
                            assert line_max_moment(count,s,q,p) == moments_from_profile(
                                matrix_profile,len(levels),p
                            )

q = 25
assert smith_profile(PLUS,sigma,sigma,q) == (25,1,1,25,1,1)
assert smith_profile(MINUS,sigma,sigma,q) == (25,25,25,1,25,1)
assert smith_profile(PARTIAL,sigma,sigma,q) == (5,1,5,5,1,5)
assert all(gcd(q,a) == 1 for M in (PLUS,MINUS) for a in smith(M))
print("rank-two profiles modulo 25:", smith_profile(PLUS,sigma,sigma,q),
      smith_profile(MINUS,sigma,sigma,q))
print("partial cycling profile:", smith_profile(PARTIAL,sigma,sigma,q))

# Direct physical slab lifts at every level, with actual simultaneous-shift witnesses.
m, n, T = 2, q*q, q*q
levels = hard(-2,2,True,True)
bases = [(a,b,a+b+j) for a,b in product(range(3,8),repeat=2) for j in range(-2,3)]


def in_shift_set(h):
    return all(0 <= m*x <= T for x in h) and abs(dot(sigma,h)) <= 10


slab = [(h1,h2,h1+h2-j) for h1,h2 in product(range(q,3*q),repeat=2) for j in levels]
assert len(slab) == 12500 and len(bases) == 125
for h in slab:
    assert all(x > 0 for x in h) and dot(sigma,h) in levels
    assert all(in_shift_set(base) and in_shift_set(tuple(x+y for x,y in zip(base,h)))
               for base in bases)

for M,expected in ((PLUS,(F(1,5),F(1))), (MINUS,(F(25),F(625)))):
    _, outputs = enumerate_profile(M,sigma,sigma,q)
    residues = Counter(b for h,b in outputs if dot(sigma,h)%q in {j%q for j in levels})
    lifts = Counter(tuple(x%q for x in mv(M,h)) for h in slab)
    assert lifts == Counter({b:4*count for b,count in residues.items()})
    assert tuple(line_max_moment(residues,sigma,q,p) for p in (1,2)) == expected
print("literal slab lifts: 12500; 125 shift witnesses each; (D1,D2^2): (1/5,1) vs (25,625)")

# Check both original hard selector endpoints with the exact coupled phases.
I = range(36)
B = 9
D = lcm(2*m*n,200*T*T)
box = set(product(I,repeat=3))
selectors = {(l,r):hard(0,B,l,r) for l,r in product((False,True),repeat=2)}
omega = {key:{x for x in box if dot(sigma,x) in J} for key,J in selectors.items()}


def add(x,half,sign):
    return tuple(a+sign*b for a,b in zip(x,half))


for M in (PLUS,MINUS):
    def phase(x):
        return dot(x,mv(M,x))*(D//(2*m*n))+dot(x,x)*(D//(200*T*T))

    def hist(points):
        return Counter(phase(x)%D for x in points)

    endpoints = [hist(x for x in box if dot(sigma,x) == j) for j in (0,B)]
    assert [sum(v.values()) for v in endpoints] == [666,900]
    signatures = {key:hist(points) for key,points in omega.items()}
    for a in (False,True):
        assert signatures[True,a] == signatures[False,a]+endpoints[0]
        assert signatures[a,True] == signatures[a,False]+endpoints[1]
    for h0 in ((1,0,0),(1,2,0),(1,1,2),(2,2,1),(4,3,1)):
        for sign in (-1,1):
            h = tuple(sign*x for x in h0)
            half = tuple(m*x//2 for x in h)
            rows = [{x-y for x in I}&{x+y for x in I} for y in half]
            offset = dot(sigma,half)
            for key,J in selectors.items():
                direct = {add(x,half,-1) for x in omega[key]
                          if add(x,half,-2) in omega[key]}
                kept = {x for x in product(*rows)
                        if dot(sigma,x)-offset in J and dot(sigma,x)+offset in J}
                assert direct == kept
                by_pair = Counter((phase(add(x,half,1))-phase(add(x,half,-1)))%D for x in direct)
                by_mode = Counter((dot(mv(M,h),x)*(D//n)
                                   +m*dot(h,x)*(D//(100*T*T)))%D for x in kept)
                assert by_pair == by_mode

q_exp,L_exp,Q0_exp = F(2,5),F(27,80),F(5,16)
assert L_exp-q_exp == -F(1,16)
assert q_exp-Q0_exp/2-F(9,40) == F(3,160)
print("both exact endpoint atoms: 666 and 900; literal midpoint correlations pass")
