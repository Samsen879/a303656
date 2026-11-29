from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

Y, L, R, T = 35801, 180000, 10**16, 10**7
spf = list(range(L+1))
for d in range(2, isqrt(L)+1):
    if spf[d] == d:
        for n in range(d*d, L+1, d):
            if spf[n] == n:
                spf[n] = d
P = [p for p in range(5, L+1) if spf[p] == p]
I = [p for p in P if p % 4 == 3]

def order(a, p):
    k = n = p-1
    while k > 1:
        q = spf[k]
        while n % q == 0 and pow(a, n//q, p) == 1:
            n //= q
        while k % q == 0:
            k //= q
    return n

def good(b):
    return [(c,d) for c,d in product(range(2),range(18))
            if (b-3**c-5**d)%8 == 2-b%2
            and ((b-5**d)%3 or (b-5**d)%27 in (9,18))]

cnt = Counter()
for b in range(216):
    G = good(b)
    cnt[len(G)] += 1
    assert len({c for c,d in G}) == len({d%2 for c,d in G}) == 1
    if len(G) == 2:
        assert (G[1][1]-G[0][1])%18 in (6,12)
assert cnt == {2:72, 9:144}

xi = prod(F(p*p-1,p*p) for p in P if p<=Y and p%4==1)
di = prod(F(p,p-1) for p in I if p<=Y)
assert xi < F(946808,10**6) and di > F(621,250)
gain, D = {2:0,9:0}, 0
for p in I:
    if p <= Y:
        continue
    a, b = order(9,p), order(5,p)
    d = b//gcd(b,18)
    old = max(a,d)
    new2 = max(a,d*(1+(b//gcd(b,6)>d)))
    new9 = max(a,b//gcd(b,2))
    for j,new in ((2,new2),(9,new9)):
        gain[j] += R*p*(new-old)//((p-1)**2*old*new)
    D += R//(p-1)**2
assert (gain[2],gain[9],D) == (1805576720,8772730997,10106205288)

g = F(339970117,10**9)*F(891,500)*F(513,512)/3
C0 = F(11597226,10**12) + g*F(T,T-1)**2*(F(205,24*isqrt(T))+F(11,10*T))
M = F(10769,9040)
assert M*C0 < F(664964,10**9)
out = {}
for j in gain:
    Cj = F(946808,10**6)*C0 - F(621,250)*F(gain[j],R)
    h = M*Cj-F(D,R)
    assert h > 0
    out[j] = h/(1+h)
assert out[2] < F(627654,10**9) and out[9] < F(625595,10**9)
assert (out[2]+2*out[9])/3 < F(626282,10**9)
print("ceilings per 10^9:", 627654,625595,626282)

def cov(b, first, second):
    assert first in good(b) and second in good(b)
    def mass(pair,n):
        c,d = pair
        s = [3**(c+6+2*i)+5**(d+18) for i in range(3)]
        assert max(s) < n
        return F(7,18)*sum((n-x)%7 != 0 for x in s)
    ns = [b+216*(7*10**30+j) for j in range(7)]
    return sum((mass(first,n)-1)*(mass(second,n)-1) for n in ns)/7

assert cov(2,(1,5),(1,17)) == F(1,27)
assert cov(0,(0,1),(0,3)) == -F(1,162)
n = 762939454034
assert n%216 == 2 and n == 21**2+21**2+3**3+5**17
assert (n-3**3-5**5)%49 == 7
print("native controls:", F(1,27),-F(1,162),n)
