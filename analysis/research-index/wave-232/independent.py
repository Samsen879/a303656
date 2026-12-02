"""Independent finite controls for the proof review."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, isqrt, lcm, prod

# Check the local valuation-one CRT counts and Selberg diagonalization.
r = 3
shifts = [11, 31, 47]
primes = [7, 11, 19]
rates = {}
for p in primes:
    assert len({s % p for s in shifts}) == r
    physical = [i for i in range(p*p) if any(
        (19+216*i-s) % p == 0 and (19+216*i-s) % (p*p)
        for s in shifts)]
    assert len(physical) == r*(p-1)
    rates[p] = F(len(physical),p*p)
ds = [1,7,11,19,77,133]
def density(d):
    return prod(g for p,g in rates.items() if d%p==0)
def mu(d):
    return (-1)**sum(d%p==0 for p in primes)
ratios = {d:prod(g/(1-g) for p,g in rates.items() if d%p==0)
          for d in ds}
G = sum(ratios.values())
ys = {d:mu(d)*ratios[d]/G for d in ds}
ws = {d:sum(mu(e//d)*ys[e] for e in ds if e%d==0)/density(d)
      for d in ds}
assert ws[1]==1
assert sum(ws[d]*ws[e]*density(lcm(d,e))
           for d,e in product(ds,repeat=2)) == 1/G
print("2065 finite Selberg coefficient",1/G)

# Recover the native 43^2 obstruction as residues of the progression index.
n = 2540037215411
a, M, p = 644012603,695533608,43
target = [3**c+5**8 for c in [10,12,16]]
assert (n-a)%M==0
assert gcd(M,p)==1 and all(gcd(a-s,M)==1 for s in target)
assert all(pow(b,27090,q)==1 for b in (3,5)
           for q in [7,11,19,31,71,p*p])
blocked, occupancy = [], Counter()
for i in range(p*p):
    v = [a+M*i-s for s in target]
    if v[0]%p==0 and v[0]%(p*p):
        blocked.append(i)
    occupancy[sum(x%p!=0 for x in v)] += 1
assert len(blocked)==42 and occupancy=={2:129,3:1720}
assert ((n-a)//M)%(p*p) in blocked
def witnesses(m):
    return next((x,isqrt(m-x*x)) for x in range(isqrt(m//2)+1)
                if isqrt(m-x*x)**2==m-x*x)
for K in (1,2,4,8):
    for j in range(K+1):
        assert sum((-1)**u*comb(K+1,u)*u**j for u in range(K+2))==0
print("2067 progression-index floor",len(blocked),dict(sorted(occupancy.items())),
      [witnesses(n-s) for s in target[1:]])

# Rebuild the 2/3 conductor mass by rational generating functions.
# v=0, v=2, and the full v>=3 tail are separate.
binary = [F(4),F(24,4),F(24,8)/(1-F(1,2))]
assert binary==[4,6,6]
ternary_factor = F(1,6)/(1-F(1,9))
assert (sum(binary[:2])+binary[2]/2, sum(binary)*ternary_factor)==(13,3)
assert F(1,3)/(1-F(1,3))==F(1,2)
assert F(8,3)*(13*(F(2)*F(10,9)+F(5,3))+26)==F(5512,27)<205

# Bracket sqrt(z) independently on a dyadic grid and use rational
# comparisons with the exact squared value for the mixed-term ceiling.
w, z, t = 2**169,21*2**163,F(45,2**31)
C, L = F(2*w,3),F(128)
root_scale = 2**70
lower_root = F(isqrt(z*root_scale**2),root_scale)
assert lower_root**2 < z < (lower_root+F(1,root_scale))**2
B = (F(227,200)+F(547,69*167))/lower_root
B += (F(427,690*167)+F(5*3**40,4))/z
R = (16*B+F(3936,25*z))/F(314,100)**2
R += (205*(1+F(25*169,18))+512)/C
phi = F(135,8)*L/C
end = F(1,2**220)
a = F(7041247172467641,10**18)*F(23,2)
norm = 1+F(1,10**18)
plain = a*t/3+norm*((R+phi+3*end)/t**2+6*end/t)
q = (F(225,10**6)+a*t/3)*phi
mixed = 2*norm/t
def certifies(ticks):
    room = F(ticks,10**18)-plain
    return room>0 and room**2>mixed**2*q
assert certifies(844488445) and not certifies(844488444)
anchor = -(-155939673538953189365634//695533608)
assert anchor==224201493278458
assert anchor+844488445+2==224202337766905
assert 224202369437801-(anchor+844488445+2)==31670896
print("2066 two-axis sum, finite-prefix coefficient, onset ticks",16,
      F(5512,27),844488445,anchor+844488445+2)
