from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, floor, gcd, isqrt
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell, W, E, S = (ns[k] for k in ("pell", "W", "E", "S"))
sigma, q0 = 550**2, 2*pell(2)[0]-1
assert q0 == 6234839205156001

def mul(a,b):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(12)]

Q = list(map(F,[1,178,1]+[0]*9))
radicand = mul(Q,Q)
radicand[2] += 17600
root = [F(1)]
for i in range(1,12):
    root.append((radicand[i]-sum(root[j]*root[i-j]
                               for j in range(1,i)))/2)
d = [(x+y)/2 for x,y in zip(Q,root)]
inverse = [F(1)]
for i in range(1,12):
    inverse.append(-sum(d[j]*inverse[i-j] for j in range(1,i+1)))
inverse_sq = mul(inverse,inverse)
assert all(c.denominator == 1 for c in inverse_sq)
f = [0]+[-int(c) for c in inverse_sq[1:]]
g = [0,-356]+[356*c for c in f[1:6]]
assert f[9:] == [-604900434875565165700,57420663277835484346434,
                 5266236614520914721304716]
rows = [(-j,2,f[j]) for j in range(1,12)]
rows += [(-j,1,g[j]) for j in range(1,7)]

def val(line,r):
    return line[0]+line[1]*r

def sub(a,b):
    return a[0]-b[0],a[1]-b[1]

def cells(rows,lo,hi):
    cuts = {lo,hi}
    lines = [(a,b) for a,b,c in rows]+[(-a,-b) for a,b,c in rows]+[(0,0)]
    for a,b in lines:
        for c,d in lines:
            if b != d:
                r = F(c-a,b-d)
                if lo < r < hi:
                    cuts.add(r)
    cuts = sorted(cuts)
    return list(zip(cuts,cuts[1:]))+[(r,r) for r in cuts[1:]]

def residual(rows,lo,hi):
    mid = (lo+hi)/2
    groups = defaultdict(int)
    for a,b,c in rows:
        v = val((a,b),mid)
        if v:
            if v > 0:
                c = -c
            else:
                a,b = -a,-b
            line = (abs(v),0) if lo == hi else (a,b)
            groups[line] += c
    return sorted(((line,c) for line,c in groups.items() if c),
                  key=lambda item: val(item[0],mid))

def bucket(terms,error):
    low,high = -error,error
    for exponent,c in terms:
        a,b = F(c,q0**exponent),F(c,(q0+1)**exponent)
        low,high = low+min(a,b),high+max(a,b)
    k = floor(low)
    assert k < low <= high < k+1
    return k

def restrict(A,B,L,H):
    # Intersect [L,H] with A*n+B > 0.
    if A == 0:
        return (L,H) if B > 0 else None
    if A > 0:
        L = max(L,floor(-B/A)+1)
    else:
        end = ceil(-B/A)-1
        H = end if H is None else min(H,end)
    return None if H is not None and L > H else (L,H)

def small_slice(data,lo,hi,k,N,tail):
    a,b = data[0][0]
    if lo == hi:
        n = F(k,a)
        if n < N or n.denominator != 1 or (lo*n).denominator != 1:
            return None
        terms = [(int(val(line,lo)*n),sigma*c) for line,c in data]
        return bucket(terms,F(sigma*tail,q0**(2*int(n))))
    assert b != 0  # All H91 source lines depend on ell.
    A,B = F(-a,b),F(k,b)
    window = restrict(A-lo,B,N,None)
    if window is None:
        return None
    window = restrict(hi-A,-B,*window)
    if window is None:
        return None
    L,H = window
    modulus = abs(b)
    L = next((n for n in range(L,L+modulus)
              if (k-a*n) % modulus == 0),None)
    if L is None or (H is not None and L > H):
        return None
    fixed,error = [],F(tail,q0**(2*L))
    for (x,y),c in data:
        slope,start = x+y*A,y*B
        if slope == 0:
            assert start.denominator == 1
            fixed.append((int(start),sigma*c))
        else:
            end = L if slope > 0 else H
            assert end is not None
            exponent = ceil(slope*end+start)
            assert exponent >= 1
            error += F(abs(c),q0**exponent)
    return bucket(fixed,sigma*error)

def certify(rows,lo,hi,N,K,tail):
    assert sigma*(sum(abs(c) for a,b,c in rows)*q0**(2*N-K)
                  +tail) < q0**(2*N)
    partition = cells(rows,lo,hi)
    result = Counter()
    for left,right in partition:
        data = residual(rows,left,right)
        lead,coefficient = data[0]
        def bound(line):
            rate = min(val(line,left),val(line,right))
            grid = 1 if left == right else gcd(*map(abs,line))
            return max(grid,ceil(N*rate))
        tail_gap = sub((2,0),lead)
        assert min(val(tail_gap,left),val(tail_gap,right)) > 0
        err = F(tail,q0**bound(tail_gap))
        for line,c in data[1:]:
            err += F(abs(c),q0**bound(sub(line,lead)))
        assert err < abs(coefficient)
        for k in range(1,K):
            hit = small_slice(data,left,right,k,N,tail)
            if hit is not None:
                result[hit] += 1
    return len(partition),sorted(result.items())

for left in (2,3,4):
    print(left,certify(rows,F(left),F(left+1),16,2,6*10**36))

def rad(n):
    return (pell(n)[0]**2+44)**2+1100

count = 0
for n in range(1,16):
    for ell in range(4*n+1,5*n+1):
        value = rad(n)*rad(n+ell)
        assert isqrt(value)**2 != value
        count += 1
assert count == 120
print("small direct products",count)

for t,tt,p,want in ((1,6,65267,(45106,27587)),(2,11,5483,(766,888)),
                    (3,16,313,(299,280)),(3,17,313,(299,161))):
    assert 4*(E+S*t) < S*(tt-t) <= 5*(E+S*t)
    assert all(p%d for d in range(2,isqrt(p)+1))
    x,y = (W(pell(E+S*j,p)[1]) % p for j in (t,tt))
    assert (x,y) == want and x*y % p
    assert pow(x,(p-1)//2,p) != pow(y,(p-1)//2,p)
    print("frozen",t,tt,p,x,y)
