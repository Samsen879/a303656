import sys
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import isqrt, lcm
from pathlib import Path

def gap_rebate(ln, Z, H, F, isqrt, floor):
    def iroot(n, k):
        if k == 2:
            return isqrt(n)
        lo, hi = 0, 1 << ((n.bit_length()+k-1)//k)
        while lo+1 < hi:
            mid = (lo+hi)//2
            if mid**k <= n:
                lo = mid
            else:
                hi = mid
        return hi if hi**k <= n else lo

    grid = 10**13

    def root(x, k):
        y = x*grid**k
        lo = F(iroot(y.numerator//y.denominator, k), grid)
        return lo, lo+F(1, grid)

    @lru_cache(None)
    def g(x, upper):
        lo, hi = root(x*x, 3)
        return (ln(x)[int(upper)]+3)/(lo if upper else hi)

    A, B, eps = F(17,50), F(391,100), F(27,10000)
    E = (1-eps)*Z
    assert F(H) > (B/A)**2
    scale = 10**42
    pieces = []
    for j in range(1, 7):
        accum = 0
        next_power_lo = root(F(((j+1)*H)**2), 3)[0]
        for k in range(128):
            left = F((128*j+k)*H, 128)
            right = left+F(H, 128)
            tlo, thi = (B*right*x for x in root(right, 2))
            m_upper = max(F(H), root(thi/A, 2)[1])
            cut = left/j
            if m_upper < cut:
                g_gap = max(F(0), g(m_upper, False)-g(cut, True))
                h_gap = max(
                    F(0), 1/root(right*right, 3)[1]-1/next_power_lo)
                width = max(F(0), tlo-B*left*root(left, 2)[1])
                accum += floor(scale*g_gap*h_gap*width/(E+thi))
        pieces.append(accum)
    C = F(891,3700)*F(2407,1000)*F(Z,Z-1)*(1+eps)/ln(F(Z))[1]
    return tuple(floor(C*F(v*10**24,scale)) for v in pieces)

rows = (
    (67108933,11184822,67108932,(2,3,11,56489),(2,3,11,56489),1),
    (67109431,22369810,33554715,(2,5,2236981),(3,5,2236981),2),
)
for p,a,b,fa,fb,j in rows:
    assert p > 2**26 and a > 27225 and b > 10000
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert lcm(a,b) == j*max(a,b)
    for base,k,fs in ((3,a,fa),(5,b,fb)):
        n = k
        for v in fs:
            assert n%v == 0 and all(v%d for d in range(2,isqrt(v)+1))
            while n%v == 0:
                n //= v
        assert n == 1 and pow(base,k,p) == 1
        assert all(pow(base,k//v,p) != 1 for v in fs)

a,b,h = (42000,49000),(28000,49000),(49000,84000)
assert tuple(lcm(x,y) for x,y in zip(a,b)) == h[::-1]
old = F(1,a[0]*h[0])+F(1,2*a[1]*h[1])
best = max(F(1,a[0]*h[1])+F(1,2*a[1]*h[0]),
           F(1,2*a[0]*h[1])+F(1,a[1]*h[0]))
assert (old,best,old-best) == (
    F(1,1646400000), F(193,345744000000), F(17,345744000000))

p = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_L20_joint_rank.py"
raw = p.read_bytes()
assert sha256(raw).hexdigest() == (
    "a4b3509352a5a9dfbff7a6183885ee49b58339bdcee5f0a89cb76d52cba5be18")
s = raw.decode()

def swap(s,a,b):
    assert s.count(a) == 1, a
    return s.replace(a,b,1)

s = swap(s, "assert off == 673005679032534044",
"""assert off == 673005679032534044
from math import floor
credit=gap_rebate(g["ln"],2**26,27225,F,isqrt,floor)
assert credit==(3259297520620827,809519097836023,298571636155793,
    136046827323858,70984540073649,2862288035136)
assert sum(credit)==4577281910045286
off-=sum(credit)
assert off==668428397122488758
print("order-gap rebates",credit,flush=True)""")
s = swap(s, "assert paid == 705083970703979172",
            "assert paid == 700506688793933886")
s = swap(s, "98523507181825583,98491389459186552",
            "98229878242348456,98197760519709425")
exec(compile(s,"<order-gap replay>","exec"),
     {"__name__":"audit","gap_rebate":gap_rebate})
