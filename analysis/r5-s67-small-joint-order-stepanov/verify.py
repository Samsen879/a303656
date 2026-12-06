from fractions import Fraction as F
from math import ceil, isqrt

G = 10**24

def unit_log(x):
    v = 1 - 1/x
    lo = sum(v**j/j for j in range(1,61))
    return lo, lo + v**61/(61*(1-v))

ln2 = unit_log(F(2))

def logs(x):
    x = F(x)
    n = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**n:
        n -= 1
    a,b = unit_log(x/F(2)**n)
    a += n*ln2[0 if n >= 0 else 1]
    b += n*ln2[1 if n >= 0 else 0]
    return F(-ceil(-a*G),G), F(ceil(b*G),G)

def root_down(x,k):
    n = int(x*G**k)
    if k == 2:
        return F(isqrt(n),G)
    a,b = 0, 1 << ((n.bit_length()+k-1)//k)
    while b-a > 1:
        m = (a+b)//2
        if m**k <= n:
            a = m
        else:
            b = m
    return F(a,G)

Z = 19*2**61
H3,H5 = 57500**2,52200**2
A3,A5,D = F(167,500),F(49,100),F(21,10)
C = F(161,400)*F(4,5)*F(16,17)
a,b = F(297,250),F(86,125)
eps = F(9,100000)
L = logs(Z)[0]
beta = F(5,4)-F(502294012804831,768000000000000)
scale = 148619*10**18*beta

assert F(1,420)/L + F(2,Z) < eps
assert 4*logs(3)[1]*logs(5)[1] < 3*F(59,25)
assert logs(3)[0]*logs(5)[0] > F(7,4)
v = F(1541,1000)
assert (v**3 + F(9,4*57500)*v*v)/F(7,4) < D
assert 5*H5 > 2000**3 and F(H5,5) > 800**3
assert F(293,100)**3 > 25 and 27*80 < 13**3
assert F(13,9)**2*27 < 64 and 104 < 11**2

def cofactor(q):
    assert 0 < q <= F(1,35801) and logs(1/q)[0] > 3
    return C*q*(a*logs(1/q)[1]+b)

def integrand(t):
    p = max(F(Z),(t+(1-eps)*Z)/(1+eps))
    x = max(F(H3),root_down(t/A3,2))
    y = max(F(H5),root_down(t/A5,2))
    n = max(F(H3),root_down((t/D)**2,3))
    return cofactor(8/root_down(x*y*n,2))/((p-1)*logs(p)[0])

t = F(Z,2**18)
main = t*integrand(F())
while t < Z*2**10:
    v = min(t*F(5,4),Z*2**10)
    main += (v-t)*integrand(t)
    t = v
assert (1+2*eps)*(t/(1+eps)-1) > t
assert 8**12*(A3*A5)**3*D**4 < 16**12
tail = ((1+2*eps)*16*C*F(6,5)*(F(5,6)*a*logs(t)[1]+b+a)
        / (L*root_down(F(t)**5,6)))

def power_tail(q_at_Z,s):
    v = a*logs(1/q_at_Z)[1]+b
    assert v > a
    return F(Z,Z-1)*C*q_at_Z/L*((1+eps)*(v+a)/s+2*eps*v)

cross = power_tail(
    22/(root_down(F(H5),2)*root_down(F(H3),4)*root_down(F(Z),2)),
    F(1,2))
prime_term = power_tail(F(13,Z),F(1))
charge = ceil(scale*(main+tail+cross+prime_term))
assert charge == 39745037 and 53531111-charge == 13786074

primitive = 9161964+7613270+6407992+1+4846834+72311185+charge
J2 = F(1011241206,10**9)
limiting = ceil(14334659+1+20543+J2*primitive)
root_up = lambda x: root_down(x,2)+F(1,G)
physical = ceil((root_up(limiting)+root_up(59765))**2)
assert (primitive,limiting,physical)==(140086283,156016225,162183137)
assert physical < 176391202
