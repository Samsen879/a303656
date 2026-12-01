from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod

W, a = 695533608, 644012603
s, t = 3**10 + 5**8, 3**12 + 5**8

# Base 2 Pocklington witnesses. Each tuple gives a certified factor of p-1.
CERT = {
    2502259: (1223, 31),
    3544309: (98453,),
    22341289: (2593, 359),
    82180513: (4019, 71),
    731475893: (239671,),
    1513306259: (398029,),
    1803323447: (261427,),
    2365578323: (245851,),
    7595060999: (102611,),
    300851604089: (2502259,),
    984614602063: (1803323447,),
    2113648045973: (11257, 8009),
    3938458408253: (984614602063,),
    4227296091947: (2113648045973,),
    7876916816507: (3938458408253,),
    2433889477080011: (300851604089,),
    18352597443122357: (1513306259,),
    9066183136902444359: (18352597443122357,),
    232558139534995051051: (2433889477080011,),
    10000000000006178262409: (3544309, 26513, 71),
    10000000000010351464057: (7595060999, 631),
}

@lru_cache(None)
def prime(p):
    if p not in CERT:
        return p > 1 and all(p % d for d in range(2, isqrt(p)+1))
    factors = CERT[p]
    assert len(factors) == len(set(factors)) and all(prime(q) for q in factors)
    factor = prod(factors)
    assert (p-1) % factor == 0 and factor**2 > p
    assert pow(2, p-1, p) == 1
    assert all(gcd(pow(2, (p-1)//q, p)-1, p) == 1 for q in factors)
    return True

# Exact first native projection bin at X=10^40, residue 1 mod W.
# ln(10) = 2 atanh(9/11), with an explicit positive-tail bound.
r = F(9, 11)
lo = 2*sum(r**(2*j+1)/(2*j+1) for j in range(160))
hi = lo + 2*r**321/(321*(1-r*r))
X = 10**40
U = 10**22
assert X**550 == U**1000 and 40*hi < 10000  # M=W.
first = U + (1-U) % W
ns = [first+j*W for j in range(23)]
assert U < first < U+W and all(n % W == 1 for n in ns)
assert ns[-1] <= U+U/(40*hi)**6
assert ns[-1]+W > U+U/(40*lo)**6
assert U+U/(40*lo)**6 < U*F(1001, 1000)
assert (U*1001)**1000 < X**551*1000**1000  # First bin is not clipped.

# A tuple certifies full inert-squarefree support. A positive integer
# certifies a split divisor. A negative integer certifies a prime square.
evidence = [
    5, 149, 22341289, 157, (1103, 9066183136902444359), 5,
    (43, 232558139534995051051), 113, 10000000000006178262409,
    13, 5, 17, 731475893, 267893, 10000000000010351464057,
    5, -23, (2365578323, 4227296091947), 82180513, 2141, 5,
    (127, 2083, 4799, 7876916816507), 13,
]
flags = []
for n, datum in zip(ns, evidence, strict=True):
    if isinstance(datum, tuple):
        assert all(prime(p) and p % 4 == 3 for p in datum)
        assert len(set(datum)) == len(datum) and prod(datum) == n
        flags.append(1)
    elif datum < 0:
        assert prime(-datum) and n % datum**2 == 0
        flags.append(0)
    else:
        assert prime(datum) and datum % 4 == 1 and n % datum == 0
        flags.append(0)
assert [j for j, hit in enumerate(flags) if hit] == [4, 6, 17, 21]
g = F(sum(flags), len(flags))  # chi4=+1 in this cell.
h = [flag-g for flag in flags]
assert g == F(4, 23) and sum(h) == 0
assert sum(z for z, flag in zip(h, flags) if flag == 0) == -F(76, 23)
assert h[16] == -F(4, 23) and h[0] == -F(4, 23)

# Actual original h at an untracked inert factor. The original cell,
# the subcell on multiples of m, and the scaled cell are all literal.
for m, index, mean in ((43, 6, F(1)), (5, 0, F(0))):
    ids = [i for i, u in enumerate(ns) if u % m == 0]
    assert index in ids and gcd(m, W) == 1
    assert all((ns[i]//m) % W == pow(m, -1, W) for i in ids)
    assert F(sum(flags[i] for i in ids), len(ids)) == mean
    if m == 43:
        assert ids == [6] and flags[6] == 1
        assert h[6] == F(19,23)
    else:
        assert all(flags[i] == 0 for i in ids) and h[index] == -F(4,23)
    print("actual h transport", m, mean-g)

# Certified physical controls for the spectral fusion.
CERT.update({
    234930391: (1873,113), 1338425243: (45503,),
    31974496075883: (234930391,), 38895962602570571: (1338425243,),
})

def dt(ps):
    return {prod(p): ((-1)**k, prod(x-1 for x in p))
            for k in range(len(ps)+1) for p in combinations(ps,k)}

def rt(Q,v,s0,t0):
    L = W*Q
    w = a + W*((s0-a)*pow(W,-1,Q)%Q)
    return (t0+v*((w-t0)*pow(v,-1,L)%L))%(L*v)

def psi(x):
    return x - x.__floor__() - F(1,2)

def discrepancy(lo,hi,Q,w,s0,t0):
    if gcd(Q,w)>1:
        return F(0)
    R,P=rt(Q,w,s0,t0),W*Q*w
    hits=(hi-R)//P-(lo-R)//P
    j0=(a-s0)*pow(Q,-1,W)%W
    def native(T):
        return (F(T-t0,W*Q*w)+F((t0-s0)*pow(w,-1,W*Q),W*Q)
                -F(j0*pow(w,-1,W),W)).__floor__()
    assert native(hi)-native(lo)==hits
    return hits-F(hi-lo,P)

fixtures = [
    (22,10302403162558613718923, (23,43,1272946427),1421612381911,(23,)),
    (30,1000000131336497555412635678579,(23,43,31974496075883),
     38895962602570571,(23,43)),
]
for nn,N,ups,v,mps in fixtures:
    X=10**nn
    u,m = prod(ups),prod(mps)
    assert all(prime(p) and p%4==3 for p in ups+(v,))
    assert X<N<2*X and N%W==a and gcd(u*v,W)==1
    assert X**550<u**1000<=X**551 and X**552<v**1000<=X**553
    # H_real at the lower endpoints of the original box exceeds m.
    assert X**103>(m**1000)
    for u0,v0,s0,t0,mm,ps in ((u,v,s,t,m,mps),(v,u,t,s,1,())):
        Q=u0//mm
        rtab=dt(ps)
        assert gcd(Q,v0)==1
        P,R=W*Q*v0,rt(Q,v0,s0,t0)
        B=(t0-R)//v0
        c=-B*pow(W*Q,-1,mm)%mm

        def phase(T):
            x=F(T-t0,W*u0*v0)+F(B*pow(mm,-1,W*Q),W*Q)
            assert (x-F(T-R,mm*P)-F(c,mm)).denominator==1
            return x

        def chamber(T,A):
            x=phase(T)
            muA=rtab[A][0]
            ans=F(0)
            for d in rtab:
                if d%A: continue
                e,r=d//A,mm//d
                mur,pe=rtab[r][0],rtab[e][1]
                ans+=F(muA*mur*pe,A*e*e*r)*sum(
                    F(muj*mul,j)*psi((r//ell)*j*e*x)
                    for j,(muj,_) in rtab.items() if A%j==0
                    for ell,(mul,_) in rtab.items() if r%ell==0)
            fused=F(muA,mm)*sum(F(muj,j)*psi(j*x)
                                 for j,(muj,_) in rtab.items())
            assert ans==fused
            return ans

        for lo,hi in ((X,2*X),(N-1,N),(N,N+1)):
            vals={A:chamber(lo,A)-chamber(hi,A) for A in rtab}
            physical=F(rtab[mm][0],mm*mm)*sum(
                muj*j*discrepancy(lo,hi,Q,j*v0,s0,t0)
                for j,(muj,_) in rtab.items())
            assert vals[1]==physical
            assert sum(vals.values())==(physical if mm==1 else 0)
            if mm==1:
                assert physical==discrepancy(lo,hi,u0,v0,s0,t0)
        if mm>1:
            full=chamber(N-1,1)-chamber(N,1)
            assert full!=0
            print("native fused", nn, mm, full, -full)
