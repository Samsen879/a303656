from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, prod

clocks = (7,11,13,17,19,23,29,31,37,41,43,47,53)
p = 98*prod(clocks)+1
rows = ((11,1,353), (37,15,72077), (41,4,64781),
        (43,17,86861), (47,35,143257), (53,28,30529))
qs = tuple(q for _,_,q in rows)
r = prod(qs)
M = prod(ell for ell,_,_ in rows)
T = lcm(*(q-1 for q in (p,*qs)))
N = (p-1)//2

def factors(n):
    out = []
    for q in range(2,1000):
        a = 1
        while n%q == 0:
            a *= q
            n //= q
        if a > 1:
            assert all(q%d for d in range(2,q))
            out.append((q,a))
        if n == 1:
            return out
    raise AssertionError(n)

def local_form(P):
    fs = factors(P-1)
    # Complete-factorization primality and generator certificate.
    gen = next(g for g in range(2,P) if pow(g,P-1,P)==1
               and all(gcd(pow(g,(P-1)//ell,P)-1,P)==1 for ell,_ in fs))
    def coord(base):
        ans = 0
        for ell,a in fs:
            w = (P-1)//a
            digit = next(j for j in range(a) if
                         pow(gen,w*j,P)==pow(base,w,P))
            ans += digit*w*pow(w,-1,a)
        ans %= P-1
        assert pow(gen,ans,P) == base%P
        return ans
    return tuple(coord(b)*(T//(P-1)) for b in (3,5))

v = {q: local_form(q) for q in (p,*qs)}

def group_order(S):
    z = [(T,0), (0,T), *(v[q] for q in S)]
    idx = gcd(*(a*d-b*c for (a,b),(c,d) in combinations(z,2)))
    return T*T//idx

def subsets(S):
    return [a for i in range(len(S)+1) for a in combinations(S,i)]

def signed_ratio(S):
    return sum((-1)**len(J)*F(
        group_order(S), prod(J)*group_order(tuple(q for q in S if q not in J))
    ) for J in subsets(S))

assert all(T//gcd(v[p][i],T) == N for i in (0,1))
for ell,_,q in rows:
    assert gcd(N,q-1) == ell
    assert all((T//gcd(v[q][i],T)) % ell == 0 for i in (0,1))
for S in subsets(qs):
    assert group_order((p,*S))//group_order(S) == (
        N//prod(ell for ell,_,q in rows if q in S)
    )
u = group_order((p,*qs))//group_order(qs)
assert u == N//M == 29780193989 and gcd(u,M) == 1
assert 2**16*u < p
assert u**3*2**16 < p*p and u**6*2**56 < p**4
assert 19*2**61 < p < 2**90
assert all(17 < q < 19*2**61 and q%4 == 1 for q in qs)

k = T//M*8*5**5
h = k*(sum(s*(M//ell)*pow(M//ell,-1,ell)
           for ell,s,_ in rows) % M)
assert all(pow(3,h,q)==pow(5,k,q)!=1 for q in (p,*qs))
assert N//gcd(N,k) == M
assert prod(ell-1 for ell,_,_ in rows) == 1446681600

R, diag = signed_ratio(qs), signed_ratio((p,*qs))
assert R == F(166688055179313671305689360,r)
s_p = (p-1)//u
j, rem = divmod(u,s_p)
assert (j,rem,s_p)==(8,1181879893,3574789262)
gap=F((s_p-rem)*j*j+rem*(j+1)**2,u**3)-F(1,p)
assert p*gap > F(31889,10**7)
