from fractions import Fraction as F
from math import factorial

H = sum(F(1,j) for j in range(1,9))
E = sum(H**j/factorial(j) for j in range(13))
assert 15 < E < E+H**13/factorial(13)/(1-H/14) < 16
S, k, K = 10**9, F(41,20), F(".481")
assert k*K < F(".988")
assert F(".2475")*F(".05")/(F(".484")-K*F(".95")) > F(".45")

def logs(r):
    v = (r-1)/(r+1)
    lo = 2*sum(v**(2*j+1)/F(2*j+1) for j in range(12))
    return lo, lo+2*v**25/(25*(1-v*v))

assert (logs(F(41,6))[0]-F(7,12))/F(19,5) > F(8,25)

for cap, xc, margin in [(999,500,F(1,50)), (950,450,F(1,60))]:
    best = (F(1), 0, 0)
    for i in range(100,500):
        a, b = F(i,1000), F(i+1,1000)
        f = F(3,10) if i < 250 else min(F(3,10), b*logs(1/a-1)[1])
        W = V = 0
        for j in range(i+2,1000):
            if j <= cap:
                w = max(S*1000//(4*j),
                        S*1000*min(i,xc)//(j*(1000-j)))
                W += w
                V += j*w
            if 60*(j+1) > 41000:
                J = F(j*W-V,S*1000**2)/(3*F(j+1,1000)-k)
                best = min(best,(J-f,i,j))
    assert best[0] > margin
    print(best[1],best[2],best[0]*S//1)
