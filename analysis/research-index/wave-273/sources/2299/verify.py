from fractions import Fraction as F
from math import ceil, gcd, isqrt, lcm, prod

def unit_log(x):
    y = 1 - 1/x
    lo = sum(y**j/j for j in range(1, 61))
    return lo, lo + y**61/(61*(1-y))

def logs(x):
    x = F(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    assert k >= 0
    a, b = unit_log(x/F(2)**k)
    l, u = unit_log(F(2))
    return a+k*l, b+k*u

Z = 19*2**61
H3, H5 = 57500**2, 52200**2
L = logs(Z)[0]
eps = F(1, 10000)
scale = 148619*10**18
beta = F(5, 4) - F(502294012804831, 768000000000000)
packing = F(Z, Z-1)*(1+eps)/L
D = F(167, 500)/((1-eps)*Z)
A = F(6, 5)*logs(H3*H5)[1] + F(8, 5)
B = F(6, 5)*logs(2)[1]
V, W = logs(1+4*D*H3**2)[1], logs(4)[1]
diagonal = scale*beta*packing*(2*A*V+2*(A*W+B*V)+6*B*W)/(H3*H5)
assert F(1, 420)/L + F(1, Z) < F(9, 100000)
assert F(Z, Z-1)*(1+3*F(9, 100000)) < F(10003, 10000)
off = scale*beta*F(41, 25)*F(10003, 10000)*2**16/(Z*L)
charge = ceil(diagonal + off)
assert (charge, 130689130-charge) == (4846834, 125842296)

def small_prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))

def certify(P, generator, factors, orders):
    assert all(map(small_prime, factors)) and prod(factors) == P-1
    assert pow(generator, P-1, P) == 1
    assert all(gcd(pow(generator, (P-1)//ell, P)-1, P) == 1
               for ell in set(factors))
    for base, order in zip((3, 5), orders):
        assert order > 10**14 and pow(base, order, P) == 1
        assert all(pow(base, order//ell, P) != 1
                   for ell in set(factors) if order%ell == 0)

def old_product_tests_miss(P, u, v):
    return (u*v*lcm(u,v)*2**16 < P*P
            and (u*v)**3*2**56 < P**4)

ells = (7,11,13,17,19,23,29,31,37,41,43,47,53)
K = prod(ells)
p, s, N = 98*K+1, 336*K+1, 49*K
certify(p, 7, ells+(2,7,7), (N,N))
certify(s, 5, ells+(2,2,2,2,3,7), (21*K,336*K))
for ell in ells:
    def form(P, gen, period):
        step = period//ell
        return [next(j for j in range(ell)
                     if pow(gen, step*j, P) == pow(x, step, P))
                for x in (3,5)]
    a,b = form(p, 49, N)
    c,d = form(s, 5, s-1)
    assert (a*d-b*c)%ell
assert Z < p < s < 2**90 and 2**16*N > p
assert old_product_tests_miss(p,7,7) and old_product_tests_miss(s,3,48)
assert gcd(N,336*K) == 7*K and max(49,*ells) < 2**14

rows = ((11,1,353), (37,15,72077), (41,4,64781),
        (43,17,86861), (47,35,143257), (53,28,30529))
M = prod(ell for ell, slope, q in rows)
for ell, slope, q in rows:
    assert small_prime(q) and q%4 == 1 and 17 < q < Z
    assert gcd(q-1,N) == ell
    for P in (p,q):
        step = (P-1)//ell
        assert pow(3,step,P) != 1 and slope%ell
        assert pow(5,step,P) == pow(3,slope*step,P)
u = N//M
assert u == 29780193989 and 2**16*u < p
assert old_product_tests_miss(p,u,u)
k = lcm(p-1, *(q-1 for ell, slope, q in rows))//M
h = k*(sum(slope*(M//ell)*pow(M//ell,-1,ell)
           for ell,slope,q in rows) % M)
assert all(pow(3,h,P) == pow(5,k,P) != 1
           for P in (p, *(q for ell,slope,q in rows)))
