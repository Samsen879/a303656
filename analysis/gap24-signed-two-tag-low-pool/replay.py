"""Exact tests of two-tag Brun grouping and the tilted joint progression."""
from fractions import Fraction as F
from itertools import product
from math import isqrt, gcd, prod

v, b = 2**12, 13
X, H = v**128, 2**1024
Z = F(X, 3) + F(7, 10)
BASE = 216

def crt(residues):
    x,m = 0,1
    for p,a in residues:
        x += m*((a-x)*pow(m,-1,p)%p)
        m *= p
    return x,m


def native_residue(p,first_norm):
    for a,b in product(range(p),repeat=2):
        if (a*a+b*b-(24 if first_norm else -24))%p == 0:
            c,d = (-b,a) if first_norm else (b,-a)
            return (a*pow(4,-1,p)%p,b*pow(6,-1,p)%p,
                    c*pow(4,-1,p)%p,d*pow(6,-1,p)%p)
    raise AssertionError("no local norm-pair solution")


def lift(residue,n):
    a0,b0,c0,d0 = residue
    c = c0 or n
    a = a0
    while gcd(a,c) != 1:
        a += n
    d = pow(a,-1,c)
    b = (a*d-1)//c
    t = (d*(b0-b)-b*(d0-d))%n
    result = a,b+t*a,c,d+t*c
    assert tuple(u%n for u in result) == residue
    a,b,c,d = result
    assert a*d-b*c == 1
    return 4*a,6*b,4*c,6*d


def norm(matrix):
    a,b,c,d = matrix
    assert (a-d)%2 == (b+c)%2 == 0
    return ((a-d)//2)**2 + ((b+c)//2)**2


def move_to_window(seed,n):
    a,b,c,d = seed
    dx,dy = n*c//2,n*d//2
    lead = dx*dx+dy*dy
    linear = dx*(a-d)+dy*(b+c)
    target = (Z+F(H,3)).__ceil__()
    t = (isqrt(linear*linear+4*lead*(target-norm(seed)))-linear)//(2*lead)
    while True:
        result = a+n*t*c,b+n*t*d,c,d
        m = norm(result)
        assert m <= Z+F(2*H,3)
        if m >= target:
            return result
        t += 1


def is_prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))


def box(p):
    j = 0
    while p*p <= v:
        p *= p
        j += 1
    return j


def root_minus_one(p):
    return next(i for i in range(p) if i*i%p == p-1)


primes = [p for p in range(5,v+1,4) if is_prime(p)]
boxes = [[p for p in primes if box(p) == j] for j in range(max(map(box,primes))+1)]
x = {p:F(2,p) for p in primes}
top_dyad = {p for p in primes if p > v//2}
tag0 = [p for p in primes if v//4 < p <= v//2]
tag2 = boxes[2]
assert tag2 == [5] and b not in (*tag0,*tag2)
imag = {p:root_minus_one(p) for p in primes}


def incidence(M,p):
    a,c0,c,d = M
    i = imag[p]
    return sum((c+s*f*c0+i*(s*d-f*a))%p == 0 for s,f in product((-1,1),repeat=2))


def physical(p,S):
    y = F(p+1,2*p-1)
    kp = F((p-2)*S,p-1)-F(4*(p-2),p*p-1)
    return x[p]+y*kp


def truncation(ps,k,marks,removed):
    coefficients = [1]+[0]*(k+1)
    divisor = 1
    for p in ps:
        if p in removed:
            continue
        u = marks.get(p,x[p])
        a,c = u.numerator,u.denominator
        for i in range(k+1,0,-1):
            coefficients[i] = c*coefficients[i]+a*coefficients[i-1]
        coefficients[0] *= c
        divisor *= c
    return (F(sum((-1)**i*coefficients[i] for i in range(k+1)),divisor),
            F(coefficients[-1],divisor))


def derivative(marks,removed):
    # Exact differentiated W_v, including both signs in each overflow term.
    uv = []
    for j,ps in enumerate(boxes):
        degree = 12+2*j-len(removed.intersection(ps))
        if degree < 0:
            raise AssertionError("test derivative above the even cutoff")
        u,overflow = truncation(ps,degree,marks,removed)
        uv.append(((-1)**len(removed.intersection(ps))*u,overflow))
    return prod(u for u,_ in uv)-sum(
        overflow*prod(u for j,(u,_) in enumerate(uv) if i!=j)
        for i,(_,overflow) in enumerate(uv))


def exact_remainder(values,k):
    # Partition all terms of degree >k by the last of their first k+1 indices.
    suffix = [F(1)]*(len(values)+1)
    for i in range(len(values)-1,-1,-1):
        suffix[i] = (1-values[i])*suffix[i+1]
    elementary = [F(1)]+[F(0)]*(k+1)
    rest = F(0)
    for i,w in enumerate(values):
        rest += w*elementary[k]*suffix[i+1]
        for j in range(k+1,0,-1):
            elementary[j] += w*elementary[j-1]
    U = sum((-1)**j*elementary[j] for j in range(k+1))
    assert suffix[0] == U+(-1)**(k+1)*rest
    assert abs(rest) <= elementary[k+1]


for p in primes:
    t = F(1,p)
    forced = (1-t)**-1
    unforced = (1-2*t)*(1-t)**-4
    tilted = (1-2*t)*((1+(1-t)**-2)/2)**2
    assert forced <= unforced
    assert tilted == unforced*(1-t+t*t/2)**2

for phase,g0 in ((73,(-3,-2,-1,-1)),(181,(-3,-4,1,1))):
    res0,res1 = native_residue(13,True),native_residue(17,False)
    data = [crt(((BASE,a),(13,c),(17,d))) for a,c,d in zip(g0,res0,res1)]
    N = data[0][1]
    M = move_to_window(lift(tuple(a for a,_ in data),N),N)
    a,c0,c,d = M
    m = norm(M)
    assert a*d-c0*c == 24 and m%216 == phase
    assert m%13**2 == (m+24)%17**2 == 0
    assert Z+F(H,3) <= m <= Z+F(2*H,3)
    assert (X+H)*(X+H+24)<9*X*X and F(H,9*X)>F(H,100*X)
    states = {p:incidence(M,p) for p in primes}
    assert states[13] == states[17] == 2
    marks = {p:physical(p,S) for p,S in states.items() if p not in top_dyad}
    for p,S in states.items():
        assert (S>0) == (m*(m+24)%p == 0)
        w = physical(p,S)
        assert 0<=w<=2 and abs(1-w) <= F(1,2**int(S>0))
    exact_remainder([physical(p,states[p]) for p in boxes[1]],14)
    assert physical(17,2)>1

    sans_tags = {p:w for p,w in marks.items() if p not in tag0 and p not in tag2}
    no_tag0 = {p:w for p,w in marks.items() if p not in tag0}
    no_tag2 = {p:w for p,w in marks.items() if p not in tag2}
    base = {b}
    corner = (derivative(marks,base)-derivative(no_tag0,base)
              -derivative(no_tag2,base)+derivative(sans_tags,base))
    # The two differences telescope by taking one actual derivative per tag.
    prefix0 = {}
    tagged_sum = F(0)
    for p in tag0:
        prefix2 = {}
        for q in tag2:
            tagged_sum += ((marks[p]-x[p])*(marks[q]-x[q])
                           *derivative(sans_tags|prefix0|prefix2,{b,p,q}))
            prefix2[q] = marks[q]
        prefix0[p] = marks[p]
    assert corner == tagged_sum != 0
    print(f"phase={phase}: native S2, exact two-tag projection, signed box remainder, endpoints verified")

print("Log-free progression Euler factors verified after half-weight tilting.")


# Omitted-prime polynomial at genuine nonzero fixed-b words, with all
# other support held fixed and the box-2 tag already present.
held = {5,13}
lower_uv = []
for j,ps in enumerate(boxes[1:],1):
    removed = held.intersection(ps)
    u,spill = truncation(ps,12+2*j-len(removed),{},removed)
    lower_uv.append(((-1)**len(removed)*u,spill))
A = prod(u for u,_ in lower_uv)-sum(
    spill*prod(u for j,(u,_) in enumerate(lower_uv) if i!=j)
    for i,(_,spill) in enumerate(lower_uv))
B = -prod(u for u,_ in lower_uv)
all_e = [F(1)]+[F(0)]*12
for p in boxes[0]:
    for j in range(12,0,-1):
        all_e[j] += x[p]*all_e[j-1]
zeros = 0
for index,p in enumerate(boxes[0]):
    omitted = [F(1)]
    for h in range(1,13):
        omitted.append(all_e[h]-x[p]*omitted[h-1])
    value = -A*sum((-1)**j*omitted[j] for j in range(12))+B*omitted[12]
    zeros += value == 0
    if index % 19 == 0:
        assert value == derivative({},held|{p})
assert zeros <= 12
print(f"Literal omitted-prime polynomial checked on {len(boxes[0])} box-0 choices.")

