from fractions import Fraction as F
from math import factorial

H = sum(F(1, j) for j in range(1, 9))
T = sum(H**j / factorial(j) for j in range(13))
assert 15 < T < T + H**13 / factorial(13) / (1-H/14) < 16
assert F(235,1000)*F(21,5) < F(988,1000)

def log_bounds(r):
    v = (r-1)/(r+1)
    lo = 2*sum(v**(2*j+1)/F(2*j+1) for j in range(8))
    return lo, lo+2*v**17/(17*(1-v*v))

assert log_bounds(F(84,19))[0] > F(59,40)
M = 10**9
best = (1, 0)
for i in range(190, 500):
    lower = sum(
        M*max(3*(1000-j), min(10*i, 6*(1000-j)))//(3000*j)
        for j in range(i+2, 841)
    )
    upper_f = (1 if i < 250 else
               min(1, 4*F(i+1,1000)*log_bounds(F(1000,i)-1)[1]))
    best = min(best, (F(lower,M)-F(4,5)*upper_f, i))
assert best[0] > F(1,40)
print(best[1], best[0]*M//1)
