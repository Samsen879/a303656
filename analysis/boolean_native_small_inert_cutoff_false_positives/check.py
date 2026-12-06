from fractions import Fraction as F

for h in (4944, 1320):
    rows = [(u, (u+h) % 121) for u in range(121)]
    unit = sum(a % 11 != 0 and b % 11 != 0 for a,b in rows)
    good = lambda a: a == 0 or a % 11 != 0
    no_v1 = sum(good(a) and good(b) for a,b in rows)
    print(h, unit, no_v1)

assert sum(u % 11 == 0 and u % 19 != 0 and (u+1320) % 19 != 0
           for u in range(11*19)) == 17

# 逐坐标凸性给 3×3 复合梯形上界。
w = [1,2,2,1]
mu_hi = sum(F(90*w[i]*w[j], 36*(21-i-3*j))
            for i in range(4) for j in range(4))
x = F(9,29)
log_lo = 2*sum(x**k/k for k in (1,3,5))
assert mu_hi == F(10425139,1662804)
assert log_lo/F(203,2000) - mu_hi > F(1,20)
