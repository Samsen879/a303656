"""Python 3.8+, standard library. No input files and no file writes."""
from math import isqrt, prod, gcd
from hashlib import sha256

J = 512
def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))
def val(n, p):
    if not n: return 0  # zero never counts as finite odd valuation
    e = 0
    while n % p == 0: n //= p; e += 1
    return e
ps = [p for p in range(7, 3372, 4) if prime(p)]
bs = [708,1728,177,23,92,232,551,562,78,573,1,584,542,606,637,
      563,584,617,566,584,661,641,639,666,688,705,733,760,683,743,
      731,766,720,756,720,753,766,837,821,892,899,931,904,930,955,
      972,984,1002,1007,656]
rows = [(p,b,4 if p in (7,11) else 2) for p,b in zip(ps,bs)]
missing = [j for j in range(J) if not any(val(j-b,p)%2 for p,b,k in rows)]
assert len(ps) == 241 and ps[49] == 503 and len(missing) == 191
rows += [(p,j+p,2) for p,j in zip(ps[50:],missing)]
owner = [next(p for p,b,k in rows if val(j-b,p)%2) for j in range(J)]
assert all(0 < val(j-b,p) < k for j,p in enumerate(owner)
           for q,b,k in rows if p == q)
mutated = [(p,2766 if p == 7 else b,k) for p,b,k in rows]
assert [j for j in range(J) if not any(val(j-b,p)%2 for p,b,k in mutated)] == [365]
assert val(365-2766,7) == 4
R = prod(ps); K = prod(p**k for p,b,k in rows)
assert K == (77*R)**2 and (R.bit_length(),K.bit_length()) == (2419,4850)

# Fix low-prime full precision; at high primes keep only their first digit.
cut, g = 59, 2482
B, P = 0, 1
for p,b,k in rows:
    q = p**(k if p <= cut else 1)
    B += P*((b-B)*pow(P,-1,q) % q); P *= q
L = (1 << g)//P
counts = {p: owner.count(p) for p in ps if p > cut}
bad_bound = sum(k*(L//p)+min(k,L%p) for p,k in counts.items())
assert P.bit_length() == 2468 and L == 17516 and bad_bound == 17494

# These two inputs may be replaced by any admissible frozen Sun prefix.
s, prefix = 32, 16393864666
Ms, h = 9 << s, s+g
M = 9 << h
assert s >= 4 and 0 < prefix < Ms and prefix%16 == 10 and prefix%3
t0 = (-pow(2,g,P)*B-prefix*pow(Ms,-1,P)) % P
a0 = prefix+Ms*t0
bad = {p:set() for p in counts}
for j,p in enumerate(owner):
    if p > cut:
        assert (a0+j*M)%p == 0
        bad[p].add(-((a0+j*M)//p)*pow(Ms*P//p,-1,p) % p)
assert all(len(bad[p]) == counts[p] for p in bad)
ell = next(t for t in range(L) if all(t%p not in bad[p] for p in bad))
a = prefix+Ms*(t0+P*ell)
assert 0 < a < M and a%Ms == prefix
assert all(val(a+j*M,p)%2 for j,p in enumerate(owner))

# Actual finite adjacent labels, c odd, with 9d <= 20c <= 11d.
d0 = next(d for d in range(6) if 4*pow(5,d,9)%9 == a%9)
mod = 1 << (h-1)
z = (a//2-2*pow(5,d0,mod))*pow(3,-1,mod) % mod
assert z%8 == 1
acc, power, e = 1, 9, 0
for bit in range(h-4):
    if (acc-z)%(1 << (bit+4)): e += 1 << bit; acc = acc*power%mod
    power = power*power%mod
assert acc == z
period = 1 << (h-3)
c, d = 1+2*e+30*period, d0+60*period
assert c >= 3 and c%2 and 9*d <= 20*c <= 11*d and d >= 100*h
assert 5*(c+1) <= 3*d and 10*(d+1) <= 24*c and 2*(d+1) <= 3*d
assert (2*pow(3,c,M)+4*pow(5,d,M))%M == a

# A primitive norm still occurs later; u=3 for the displayed prefix.
u, v = (3 if a%9 in (1,4,7) else 1), 1
T = a-u*u
assert T%8 == 1
for k in range(3,h):
    if (v*v-T)%(1 << (k+1)): v += 1 << (k-1)
v9 = next(t for t in range(9) if (t*t-T)%9 == 0)
v += (1 << h)*((v9-v)*pow(1 << h,-1,9)%9)
if 2*v > M: v -= M
A = u*u+v*v
assert gcd(u,v) == 1 and A%M == a and A >= a+J*M and 4*A <= M*M+36
print('PASS', 'g=',g, 'h=',h, 'L=',L, 'uniform_good_at_least=',L-bad_bound,
      'ell=',ell, 'digits(a,c,d)=',tuple(map(lambda x:len(str(x)),(a,c,d))))
print('a_sha256=',sha256(str(a).encode()).hexdigest())
print('No independently fixed n is asserted.')
