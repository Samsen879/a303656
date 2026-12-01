from collections import Counter, defaultdict
from hashlib import sha256
from math import gcd
from pathlib import Path

src = Path("verify/root_s66_tail_certificate.py").read_bytes()
assert sha256(src).hexdigest() == (
    "432d435bf03d914c4c8a7346925f9a0719e7f5fbf9ee7df4b7d931c7321e9df3"
)
exec(src.decode().split("Z = 37*2**59")[0])

Z,H3,H5 = 35*2**58,53000**2,1000**2
A3,A5,B3,B5 = F(167,500),F(49,100),F(3339,10000),F(4891,10000)
rank,C = F(391,100),F(12,5)
t = F(3,35)
LZ = 63*L2+sum(t**j/j for j in range(1,65))
K = F(Z,Z-1)/LZ
a = F(891,3700)
eps = 1/(840*LZ)
c0 = a/10+F(3,185)

def local(q):
    u = max(F(H3),sqrtlo((q+B3*H3**2)/A3))
    v = max(F(H5),sqrtlo((q+B5*H5**2)/A5))
    m = max(u,v)
    h = max(m,cubelo((q/rank)**2))
    return 1/(u*v),logup(u),C/cubelo((m*h)**2),logup(m)

def bound(marks,mod,n0,left,right,bins,alternating):
    residues = [r for r in range(mod) if gcd(r,mod)==1]
    ph = len(residues)
    patterns = Counter(tuple(d//gcd(d,r-1) for p,d in marks)
                       for r in residues)
    phi = list(range(n0+1))
    for p in range(2,n0+1):
        if phi[p]==p:
            for j in range(p,n0+1,p):
                phi[j] -= phi[j]//p

    coeff = defaultdict(lambda:[F(),F()])
    sphi = 0
    for n in range(1,n0+1):
        sphi += phi[n]
        weights = Counter()
        for orders,count in patterns.items():
            w = F(1)
            for (p,_),d in zip(marks,orders):
                if n<d:
                    w *= F(p-1,p)
            weights[w] += count
        left_count,prev = ph,F()
        for w,count in sorted(weights.items()):
            scale = (w-prev)/(n*(n+1))
            coeff[left_count][0] += scale*a
            coeff[left_count][1] += scale*(a*logup(F(sphi))+c0)
            left_count -= count
            prev = w
        assert left_count==0

    assert all(d<=n0 for _,d in marks)
    coeff[ph][0] += a/(n0+1)
    coeff[ph][1] += (2*a*(logup(F(n0+1))+1)+c0)/(n0+1)
    layers = []
    for count,(A,B) in coeff.items():
        if count==ph:
            u,ell = F(10001,10000),F(9999,10000)
        else:
            u,ell = count*(F(1,ph)+eps),count*(F(1,ph)-eps)
        assert ell>0
        layers.append((ell*Z,u*A,u*B))

    d,ld,e,le = local(F())
    low_d = sum((A*ld+B)*d*F(2**left)/M for M,A,B in layers)
    low_e = sum((A*le+B)*e*F(2**left)/M for M,A,B in layers)
    acc_d = acc_e = 0
    for k in range(left,right):
        width = F(2**k,bins)
        for j in range(bins):
            q = F(2**k)+j*width
            ai = bi = 0
            for M,A,B in layers:
                if alternating:
                    z = width/(M+q)
                    wt = z-z*z/2+z*z*z/3
                else:
                    z = width/(M+q+width)
                    wt = z+z*z/(2*(1-z))
                ai += fup(wt*A,SUMGRID)
                bi += fup(wt*B,SUMGRID)
            d,ld,e,le = local(q)
            acc_d += fup(d*(ld*ai+bi),1)
            acc_e += fup(e*(le*ai+bi),1)

    q = F(2**right)
    m,v,h = sqrtlo(q/A3),sqrtlo(q/A5),cubelo((q/rank)**2)
    A,B = (sum(row[i] for row in layers) for i in (1,2))
    r = F(7,9)
    far_d = (A*logup(m)+B+A/2)/(m*v)
    far_e = C*(A*logup(m)+B+A/(2*r))/(r*cubelo((m*h)**2))
    retained = (F(53,10)*F(15,37)
                *(F(297,250)*logup(F(H3))+F(86,125))
                /(H3*isqrt(Z)*LZ))
    total = K*(low_d+low_e+F(acc_d+acc_e,SUMGRID)+far_d+far_e)
    return fup(total+retained+F(9,Z),10**24)

small = [(5,4),(13,3),(17,16),(29,28)]
large = small+[(37,18),(41,8),(61,10),(73,12),(97,48),(113,112)]
small_ceiling = bound(small,336,2048,28,108,96,True)
print("four-prime ceiling at 1e24",small_ceiling,flush=True)
assert small_ceiling == 1635120103
large_ceiling = bound(large,5040,4096,24,112,128,False)
print("ten-prime ceiling at 1e24",large_ceiling,flush=True)
assert large_ceiling == 1577360025
