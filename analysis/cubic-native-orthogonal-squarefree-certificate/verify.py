from functools import cache
from itertools import product
from math import gcd, isqrt, prod

J = 78013467072450
fac = ((3,3),(5,2),(7,1),(13,1),(17,1),(31,1),(139,1),(8669,1))

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

assert J == 2*prod(p**e for p,e in fac)
assert all(prime(p) and pow(5,2*J,p) != p-1 for p,e in fac)

@cache
def factors(k):
    out = set()
    for p in range(2,isqrt(k)+1):
        if p*p > k:
            break
        if k%p == 0:
            out.add(p)
            while k%p == 0:
                k //= p
    return out | ({k} if k > 1 else set())

def certify(p, fs):
    # -1: composite, 1: prime with a full p-1 certificate, 0: unknown.
    need = set(fs)
    for a in range(2,min(40,p)):
        if pow(a,p-1,p) != 1:
            return -1
        need = {f for f in need if gcd(pow(a,(p-1)//f,p)-1,p) != 1}
        if not need:
            return 1
    return 0

small = [p for p in range(2,100) if prime(p)]
probes = [p for p in range(3,600,2) if prime(p)]
cut = 16384
bound, count, extra, maxprobe, unknown = 2, 0, 0, 0, 0

for exps in product(*(range(e+1) for p,e in fac)):
    d = prod(p**a for (p,e),a in zip(fac,exps))
    ps = [p for (p,e),a in zip(fac,exps) if a]
    n, fs = 8*d, {2,*ps}
    terms = [(d//prod(p for p,s in zip(ps,eps) if s),sum(eps)%2)
             for eps in product((0,1),repeat=len(ps))]

    known, left = 1, (cut+1)*n+1
    small_d = [l for l in small if n%l]
    for k in range(1,cut+1):
        p = k*n+1
        if any(p%l == 0 and p != l for l in small_d):
            continue
        if pow(5,n//2,p) != p-1:
            continue
        if any(pow(5,n//f,p) == 1 for f in fs):
            continue
        status = certify(p,fs|factors(k))
        if status < 0:
            continue
        if status and pow(5,n//2,p*p) != p*p-1:
            known *= p
            count += 1
        else:
            left = min(left,p)
            unknown += 1

    bound *= known
    removed = known*(2 if d == 1 else 1)
    for p in probes:
        if removed%p == 0 or pow(5,4*d,p) == p-1:
            continue
        num = den = 1
        for e,odd in terms:
            v = (pow(5,4*e,p)+1)%p
            assert v
            if odd:
                den = den*v%p
            else:
                num = num*v%p
        # Same quadratic character as num/(den*removed).
        if pow(num*den*removed%p,(p-1)//2,p) == p-1:
            bound *= left
            extra += 1
            maxprobe = max(maxprobe,p)
            break

assert (count,extra,unknown,maxprobe,bound.bit_length()) == (364,766,2,163,40765)
assert bound > 2*(2**18981)**2
assert (25*25-1)**2+(25+25)**2 == 626**2
print(count,extra,unknown,maxprobe,bound.bit_length())
