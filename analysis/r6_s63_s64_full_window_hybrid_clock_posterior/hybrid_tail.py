from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt
import sys

GRID, SUMGRID = 10**32, 10**64
A3, A5, B3, B5 = F(167,500), F(49,100), F(3339,10000), F(4891,10000)
D = F(21,10)
alpha = F(891,3700)
constant = alpha/10 + F(3,185)
MARKS = [(5,4),(13,3),(17,16),(29,28),(37,18),(41,8),
         (61,10),(73,12),(97,48),(113,112)]
MOD = 5040

def up(n, d=1):
    return -(-n//d)

def fup(x, scale=GRID):
    return up(x.numerator*scale, x.denominator)

def root3(n):
    lo, hi = 0, 1 << ((n.bit_length()+2)//3)
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**3 <= n:
            lo = m
        else:
            hi = m
    return hi if hi**3 == n else lo

def sqrtlo(x):
    return F(isqrt(x.numerator*GRID**2//x.denominator), GRID)

def cubelo(x):
    return F(root3(x.numerator*GRID**3//x.denominator), GRID)

def sqrthi(x):
    return sqrtlo(x) + F(1,GRID)

L2 = sum(F(1,j*2**j) for j in range(1,121))
LOG2UP = fup(L2 + F(1,121*2**120))

def logup(x):
    assert x >= 1
    e = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**e:
        e -= 1
    # At the normalized x, t=1-1/x lies in [0,1/2].
    t = fup(1-1/(x/F(2)**e))
    term, value = t, 0
    for j in range(1,65):
        value += up(term,j)
        term = up(term*t,GRID)
    value += up(term*GRID,65*(GRID-t))
    return F(value+e*LOG2UP,GRID)

def layers(Z, LZ, n0, coarse):
    residues = [r for r in range(MOD) if gcd(r,MOD)==1]
    ph = len(residues)
    assert ph == 1152
    assert all(MOD%d==0 and d<=n0 for _,d in MARKS)
    patterns = Counter(tuple(d//gcd(d,r-1) for _,d in MARKS)
                       for r in residues)
    phi = list(range(n0+1))
    for p in range(2,n0+1):
        if phi[p]==p:
            for j in range(p,n0+1,p):
                phi[j] -= phi[j]//p

    coeff = defaultdict(lambda: [F(),F()])
    sphi = 0
    for n in range(1,n0+1):
        sphi += phi[n]
        weights = Counter()
        for orders,count in patterns.items():
            w = F(1)
            for (p,_),d in zip(MARKS,orders):
                if n<d:
                    w *= F(p-1,p)
            weights[w] += count
        remaining, prior = ph,F()
        for w,count in sorted(weights.items()):
            scale = (w-prior)/(n*(n+1))
            coeff[remaining][0] += scale*alpha
            coeff[remaining][1] += scale*(alpha*logup(F(sphi))+constant)
            remaining -= count
            prior = w
        assert remaining == 0

    coeff[ph][0] += alpha/(n0+1)
    coeff[ph][1] += (2*alpha*(logup(F(n0+1))+1)+constant)/(n0+1)
    eps = 1/(840*LZ)
    result = []
    for count,(A,B) in coeff.items():
        if count==ph:
            u,ell = F(10001,10000),F(9999,10000)
        else:
            u = count*(F(1,ph)+eps)
            ell = count*(F(1,ph)-eps)
        assert ell>0
        A,B = u*A,u*B
        if coarse:
            A = F(fup(A,SUMGRID),SUMGRID)
            B = F(fup(B,SUMGRID),SUMGRID)
        result.append((ell*Z,A,B,u))
    return result

def tail(Z,H3,H5,LZ,coarse):
    n0,bins = (256,32) if coarse else (2048,64)
    layer = layers(Z,LZ,n0,coarse)
    root57 = sqrthi(F(57))

    def local(t, far=False):
        if far:
            x,y,n = sqrtlo(t/A3),sqrtlo(t/A5),cubelo((t/D)**2)
        else:
            x = max(F(H3),sqrtlo((t+B3*H3**2)/A3))
            y = max(F(H5),sqrtlo((t+B5*H5**2)/A5))
            n = max(x,y,cubelo((t/D)**2))
        n14 = sqrtlo(sqrtlo(n))
        q = (1/(x*y), 6/sqrtlo(x*y*n),
             root57/(sqrtlo(x)*n14), root57/(sqrtlo(y)*n14))
        return q, logup(x), logup(n)

    sums = [0]*4
    def cell(t,w,near=False):
        Ax=Bx=Ap=Bp=0
        for E,A,B,u in layer:
            v = F(w,E+t)
            if not near:
                if coarse:
                    z = F(w,E+t+w)
                    v = z+z*z/(2*(1-z))
                else:
                    v = v-v*v/2+v*v*v/3
            p12 = sqrtlo(max(F(Z),(E+t)/u))
            Ax += fup(v*A,SUMGRID)
            Bx += fup(v*B,SUMGRID)
            Ap += fup(v*A/p12,SUMGRID)
            Bp += fup(v*B/p12,SUMGRID)
        q,lx,ln = local(t)
        for i,(A,B,L) in enumerate(
            ((Ax,Bx,lx),(Ax,Bx,lx),(Ap,Bp,lx),(Ap,Bp,ln))
        ):
            sums[i] += fup(q[i]*(A*L+B),1)

    cell(F(),2**28,near=True)
    for k in range(28,108):
        w = F(2**k,bins)
        for j in range(bins):
            cell(2**k+j*w,w)

    R = F(2**108)
    q,lx,ln = local(R,far=True)
    far = [F()]*4
    # (decay exponent, endpoint log, coefficient of log(t/R))
    exponents = ((F(1),lx,F(1,2)),(F(5,6),lx,F(1,2)),
                 (F(11,12),lx,F(1,2)),(F(11,12),ln,F(2,3)))
    for E,A,B,u in layer:
        for i,(r,L,d) in enumerate(exponents):
            p_factor = sqrthi(u/R) if i>=2 else F(1)
            far[i] += q[i]*p_factor*(A*L+B+A*d/r)/r

    K = F(Z,Z-1)/LZ
    retained = (F(53,10)*F(15,37)
                *(F(297,250)*logup(F(H3))+F(86,125))
                /(H3*isqrt(Z)*LZ))
    fixed = F(19,4*Z)+retained
    terms = [K*(F(m,SUMGRID)+v) for m,v in zip(sums,far)]
    return [fup(v,10**24) for v in (*terms,fixed,sum(terms)+fixed)]

for p,d in MARKS:
    assert next(j for j in range(1,p) if pow(3,j,p)==1)==d

fine = "--fine" in sys.argv
expected = {
    (False,63): [60102,874297476,14885007,24158100,2487299,915887981],
    (False,64): [31890,484688625,7468548,11616674,1233451,505039187],
    (True,63):  [59844,870704022,14835655,24072619,2487299,912159437],
    (True,64):  [31749,482655792,7443329,11575582,1233451,502939901],
}
for s,Z,H3,H5,k,t in (
    (63,18*2**57,35000**2,1000**2,61,F(1,9)),
    (64,20*2**58,36000**2,1000**2,62,F(1,5)),
):
    LZ = k*L2+sum(t**j/j for j in range(1,65))
    assert Z==F(2**k)/(1-t) and 40<LZ<logup(F(Z))
    result = tail(Z,H3,H5,LZ,coarse=not fine)
    assert result==expected[fine,s], (s,result)
    print(s,*result)

