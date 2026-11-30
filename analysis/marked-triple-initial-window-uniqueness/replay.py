from fractions import Fraction as Q
from itertools import product
from math import prod

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,c,M)+pow(5,d,M))%M for c,d in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

ls = (2,103,131,151)
M = prod(ls)
rows = {}
for r in (2,12,14,22,46,104):
    choices = [[0]]
    for l in ls[1:]:
        d,t = dif(l)
        p = r*pow(5,nu,l)%l
        choices.append([s for s in range(l)
          if ((t-1-s*s)**2-4*d*(1+s*s)+4*p*p)%l==0])
    rows[r] = sorted(
        sum(x*(M//l)*pow(M//l,-1,l) for x,l in zip(xs,ls))%M
        for xs in product(*choices)
    )

pts = sorted((s,r) for r,R in rows.items() for s in R)
gaps = [((pts[(i+1)%len(pts)][0]-s)%M,(s,r),pts[(i+1)%len(pts)])
        for i,(s,r) in enumerate(pts)]
assert len(pts)==104 and min(gaps)==(870,(65098,104),(65968,14))
cross = min((min((a-b)%M,(b-a)%M),a,b)
            for a,b in product(rows[2],rows[12]))
assert cross == (20944,1929010,1908066)

d,t = dif(5)
assert (d,t)==(0,4) and dif(2)[1]==1
for s in range(5):
    A = 1+s*s
    roots = [k for k in range(5) if (d+t*k+k*(k-1)*A)%5==0]
    assert len(roots)<=2 and all((t+(2*k-1)*A)%5 for k in roots)

# Compressed checks for the native scales used in (1).
assert C>100000 and C-U>100 and 0<K+U<=C and 1000*K>=999*C
assert 2*(U+W)<K and 100000*3**100<5**100
assert 99999*4*5**32>100000*138**2*G
assert 100001*4*5**32<100000*139**2*G
assert (3**999)**100>10*G*(5**680)**100
assert 5**(137*4000-1184)>3**(200*4000)
# Thus 69g < b < 69.5g and g**.36 < lambda < g**.37.
assert nu>100 and Q(695,10)**2*Q(3350,10**9)<1
assert Q(51,100)**2+Q(1,10**8)<Q(511,1000)**2
assert Q(1000,1022)-Q(511,200000)>Q(97,100)
for B,S,gap in ((3350,Q(58,100),870),(80000,Q(3),20944)):
    assert S*S>Q(B,10000)
    width=(Q(51,100)*B+Q(604,100)*S+Q(151,100)**2/Q(3500))/Q(197,100)
    assert width+Q(3,10000)+Q(1,100)<gap

print(M,[len(R) for R in rows.values()],min(gaps),cross)
