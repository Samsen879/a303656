from functools import cache
from itertools import product
from math import gcd, isqrt, prod

J, M = 78013467072450, 2**18981

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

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
    # -1: composite; 1: exact full p-1 certificate; 0: unresolved.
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

def certificate(shift, e, fac, cut):
    L = 2**e * prod(p**a for p,a in fac)
    R = 2**(e+2)
    assert L == J+shift
    assert all(prime(p) and pow(5,2*L,p) != p-1 for p,a in fac)
    bound, found, extra, unknown, maxprobe = 2,0,0,0,0

    for exps in product(*(range(a+1) for p,a in fac)):
        d = prod(p**j for (p,a),j in zip(fac,exps))
        ps = [p for (p,a),j in zip(fac,exps) if j]
        n, fs = R*d, {2,*ps}
        terms = [(d//prod(p for p,b in zip(ps,bits) if b),sum(bits)%2)
                 for bits in product((0,1),repeat=len(ps))]
        known, left = 1, (cut+1)*n+1

        for k in range(1,cut+1):
            p = k*n+1
            if any(p%l == 0 and p != l for l in small if n%l):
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
                found += 1
            else:
                left = min(left,p)
                unknown += 1

        bound *= known
        removed = known*(2 if d == 1 else 1)
        for p in probes:
            if removed%p == 0 or pow(5,n//2,p) == p-1:
                continue
            num = den = 1
            for h,odd in terms:
                v = (pow(5,(R//2)*h,p)+1)%p
                assert v
                if odd:
                    den = den*v%p
                else:
                    num = num*v%p
            # Quadratic character of num/(den*removed).
            if pow(num*den*removed%p,(p-1)//2,p) == p-1:
                bound *= left
                extra += 1
                maxprobe = max(maxprobe,p)
                break

    box = 2*(M//5**abs(shift))**2
    assert bound > box
    return found,extra,unknown,maxprobe,bound.bit_length(),box.bit_length()

f1 = ((3,2),(5,3),(11,1),(17,2),(79,1),(419,1),(659,1))
f2 = ((3,3),(7,1),(23,1),(29,1),(43,1),(79,2),(1153,1))
f3 = ((3,3),(5,1),(7,1),(19,2),(107,1),(463,1),(577,1))
assert certificate(-3825,0,f1,100) == (144,574,0,197,21765,20201)
assert certificate(-4536,1,f2,1024) == (129,383,1,109,17089,16899)
assert certificate(5670,3,f3,100) == (87,384,0,149,15020,11633)
assert M//5**8174 == 2 and M//5**8175 == 0
assert 120**2+50**2 == 130**2
assert 5**3826 <= M and 5**5671 <= M and pow(29,2,5) == 1
print("PASS: three shifted certificates, two extreme offsets, two controls")
