from fractions import Fraction as F
from math import factorial

K = F(15007470831624601, 14371504259765625)
J0 = K * F(2268000, 3220063) * F(1575, 1095)
assert J0 == F(3131932635744, 2960479184375)

x = F(45, 32)
assert (sum(x**i/factorial(i) for i in range(9))
        + x**9/factorial(9)/(1-x/10)) < F(41, 10)
assert sum(F(7,10)**i/factorial(i) for i in range(5)) > 2

def slope(N):
    target = (432*J0*F(41,10))**16 * (1+F(7*N,10))**5
    lo, hi = 0, 2**20
    while hi-lo > 1:
        m = (hi+lo)//2
        if m**16 >= target:
            hi = m
        else:
            lo = m
    return hi

def energy(N):
    j = N//2
    return 1296*(F(70*(31+18*j), 2**j)
                + F(700, 2**(2*N)) + F(700, 2**(3*N)))

budget = F(1,2**27) + F(1,2**36)
best = (F(0),0,0,0)
for N in range(128,513,2):
    s,e = slope(N),energy(N)
    for k in range(35,81):
        d = F(1,2**k)
        a = (budget-e/d**2)/s-d
        if a > best[0]:
            best = (a,N,k,s)

limit,N,k,s = best
a,d = F(72,10**14),F(1,2**k)
err = s*(a+d)+energy(N)/d**2
assert a <= limit and err <= budget
print(N,k,s,float(limit),float(10**6*err))
for B,cap in ((224885250841757,224893),
              (227577731963248,227586)):
    answer = F(B,10**18)+err
    assert answer < F(cap,10**9)
    print(float(10**6*answer))
