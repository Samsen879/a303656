from itertools import combinations, product
from math import comb, isqrt

p = 1009
A = (0,1,681,545,869,391,607,689,126,884,900,981,991,686,169,759,557,911)
D = (0,1,3,4)
I = [0]+[pow(x,-1,p) for x in range(1,p)]
sq = {u*u%p for u in range(1,p)}
for scale, good, eps in ((1,132,-1),(11,160,1)):
    a = [scale*x%p for x in A]
    bad = {0} | {(f-d)*I[(x-y)%p]%p for x,y in combinations(a,2)
                 for d,f in product(D,repeat=2)}
    assert len(bad) == 717 and len(sq-bad) == good
    x,y = 16*303*scale%p, -16*303*scale%p
    assert pow((1-x)*(1-y)%p,(p-1)//2,p) == eps%p

q,r = 4036001,4098559
res = []
for ell,z in ((q,1021526),(r,3757566)):
    assert all(ell%d for d in range(2,isqrt(ell)+1))
    assert z!=1 and pow(z,p,ell)==1
    E = [pow(z,h,ell) for h in range(p)]
    S = 0
    for x in range(1,p):
        K = -sum(E[(u+x*I[u])%p] for u in range(1,p)) % ell
        S += K**6-5*p*K**4+6*p*p*K*K-p**3
    res.append((-1-S)%ell)
assert res == [2791770,1839322] and q*r > 4*p**4
N = res[0]+q*((res[1]-res[0])*pow(q,-1,r)%r)
if 2*N > q*r:
    N -= q*r
assert N == 12530*p*p

def v2(n):
    return (abs(n)&-abs(n)).bit_length()-1

assert [v2(p*(p+1)-e*12530) for e in (-1,1)] == [2,5]
t = 8*(comb(18,6)-comb(18,5))*(comb(18,9)-comb(18,8))**7
assert t == 5135951524391318250364365164544
print(N, (2,5), t, 2*t)
