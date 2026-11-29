from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

X, Q, SCALE = 2**18, 1728, 10**12
PS = (7, 11, 19)
NS = tuple(n for n in range(X + 1, 2*X + 1) if n % 216 == 11)

def norm_table(m):
    out = [0]*m
    for x in range(m):
        for y in range(m):
            out[(x*x+y*y) % m] += 1
    return out

R = {p:norm_table(p) for p in (5,7,8,11,13,19,27,64)}

def cycle(moduli, base):
    out = 1
    for m in moduli:
        x, k = base % m, 1
        while x != 1:
            x = x*base % m
            k += 1
        out = lcm(out, k)
    return out

# Literal eventual periods on mod 216*65*7.
A = cycle((8,5,7,13), 3)
B = cycle((8,27,7,13), 5)
assert (A,B) == (12,36)
h = Counter()
for c,d in product(range(A,2*A),range(B,2*B)):
    assert pow(3,c,27) == pow(5,d,5) == 0
    z = [(pow(3,c,p)+pow(5,d,p)) % p for p in (8,27,5,13,7)]
    w = R[8][(11-z[0]) % 8]*R[27][(11-z[1]) % 27]
    h[tuple(z[2:])] += w
H = [[F(sum(w*R[5][(a-i)%5]*R[13][(a-j)%13]*R[7][(t-k)%7]
            for (i,j,k),w in h.items()), A*B*216*65*7)
      for t in range(7)] for a in range(65)]
H65 = [sum(row)/7 for row in H]
P7 = [sum(row[t] for row in H)/65 for t in range(7)]
base = F(5,6)
assert sum(H65)/65 == base == sum(P7)/7
corr = [max(0,x-base) for x in H65]
corr7 = [[max(0,x-P7[t]) for t,x in enumerate(row)] for row in H]
gain = sum(x*x for x in corr)/65
gain7 = sum(x*x for row in corr7 for x in row)/(65*7)
assert (gain,gain7,gain7-gain) == (
    F(61,2160), F(2032477,71442000), F(7451,35721000))
print("gain mod 65, mod 455, extra",gain,gain7,gain7-gain)

# Raw complete profile at cutoff 19. The two gcd checks justify
# folding the core exponent residues into the 2-by-18 phases.
assert all(2 % gcd(16,cycle((p,),3)) == 0 for p in PS)
assert all(18 % gcd(144,cycle((p,),5)) == 0 for p in PS)
A19, B19 = cycle(PS,3**16), cycle(PS,5**144)
assert (A19,B19) == (45,5)

def weights(n):
    out = [0]*36
    for c,d in product(range(16),range(144)):
        t = n-pow(3,c+16,Q)-pow(5,d,Q)
        out[18*(c%2)+d%18] += R[64][t%64]*R[27][t%27]
    return tuple(out)

ws = {weights(r) for r in {n%Q for n in NS}}
assert len(ws) == 1
w = ws.pop()
assert F(sum(w),Q*16*144) == base
labels = Counter()
for (c,d),w0 in zip(product(range(2),range(18)),w):
    if w0:
        for u,v in product(range(A19),range(B19)):
            label = tuple((pow(3,c+16*u,p)+pow(5,d+144*v,p))%p
                          for p in PS)
            labels[label] += w0
M = prod(PS)

def profile(n):
    a,b,c = (n%p for p in PS)
    z = sum(w*R[7][(a-i)%7]*R[11][(b-j)%11]*R[19][(c-k)%19]
            for (i,j,k),w in labels.items())
    return F(z,Q*16*144*A19*B19*M)

tbl = {r:profile(r) for r in {n%M for n in NS}}
old = [tbl[n%M] for n in NS]
new = [z+corr[n%65] for n,z in zip(NS,old)]
new7 = [z+corr7[n%65][n%7] for n,z in zip(NS,old)]

# Ordered signed square counts, including r_2(0)=1.
r2 = [0]*(2*X+1)
for a in range(isqrt(2*X)+1):
    for b in range(isqrt(2*X-a*a)+1):
        r2[a*a+b*b] += (1+(a!=0))*(1+(b!=0))

def powers(p):
    v = 1
    while v <= 2*X:
        yield v
        v *= p

shifts = Counter(a+b for a in powers(3) for b in powers(5)
                 if a+b<=2*X)
G = [sum(w*r2[n-t] for t,w in shifts.items() if t<=n) for n in NS]
J = len(NS)
assert (J,min(G),sum(G),G.count(0)) == (1214,120,338440,0)
print("window size, minimum, sum, zeros",J,min(G),sum(G),G.count(0))

def log_bounds(p):
    z = F(p-1,p+1)
    lo = 2*sum(z**(2*k+1)/(2*k+1) for k in range(48))
    return lo,lo+2*z**97/(97*(1-z*z))

def atan_bounds(p):
    lo = sum(F((-1)**k,(2*k+1)*p**(2*k+1)) for k in range(32))
    return lo,lo+F(1,65*p**65)

a,b = atan_bounds(5)
c,d = atan_bounds(239)
pi0,pi1 = 16*a-4*d,16*b-4*c
l0,l1 = log_bounds(2)
a,b = log_bounds(3)
c,d = log_bounds(5)
betalo,betahi = a*c/(pi1*(18*l1)**2),b*d/(pi0*(18*l0)**2)
g2 = sum(g*g for g in G)

def errors(pv):
    cross = sum(g*p for g,p in zip(G,pv))
    pp = sum(p*p for p in pv)
    def q(t):
        return (t*t*g2-2*t*cross+pp)/J
    vertex = min(max(cross/g2,betalo),betahi)
    return q(vertex),max(q(betalo),q(betahi))

def enclosure(iv):
    a,b = iv
    return (SCALE*a).__floor__(),(SCALE*b).__ceil__()

def mass(p,k):
    return sum(t*t for t in sorted(p)[:k])/J

def count_bound(p,hi):
    total = F(0)
    for k,t in enumerate(sorted(p),1):
        total += t*t
        if total>J*hi:
            return k-1
    return J

d0,d1,d7 = map(errors,(old,new,new7))
assert enclosure(d1) == (48619469922,48619469923)
mf = [(SCALE*mass(new,k)).__floor__() for k in (106,107)]
assert mf == [48229406597,48714168363]
assert mass(new,106)<d1[0]<=d1[1]<mass(new,107)
counts = (count_bound(old,d0[1]),count_bound(new,d1[1]))
assert counts == (221,106)
assert enclosure(d7) == (48538823923,48538823924)
assert count_bound(new7,d7[1]) == 106
print("old and revised error intervals",enclosure(d0),enclosure(d1))
print("ordered mass floors 106 and 107",*mf)
print("certified exception bounds",*counts)
print("optional mod 455 error and count bound",
      enclosure(d7),count_bound(new7,d7[1]))
