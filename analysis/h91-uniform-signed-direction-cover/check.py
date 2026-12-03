from fractions import Fraction as F
from math import isqrt, prod

primes = (5, 1439, 10079, 90227, 2017, 20278919)
eta = prod((1-F(1,p))**2 if p % 4 == 1 else 1-F(1,p*p)
           for p in primes)
assert eta/2-F(2,2017)-F(128,20278918) > F(159,500)
assert sum(F(1,k*k) for k in range(1,6))+F(1,5) < F(5,3)
assert F(159,500)*F(3,8)*F(5,8)-F(20000,2**26) > F(7,100)

edges = (80,88,94,98,101,103,105,106,107,108,109)
caps = (389,188,98,59,38,27,19,16,13,10)
for k, D in zip(edges, caps):
    s = F(k,400)
    g = 1-11*s*s
    B = g/(22*s)+F(1,10000)
    assert D > 2*g*(11*44**2*B*B+1)
rate = F(63,100)*sum(F(b-a,400*(D+1))
                     for a,b,D in zip(edges,edges[1:],caps))
assert rate == F(821719,972400000) > F(1,1200)
s = F(5449,20000)
assert F(109,400)-s == F(1,20000)
assert (1+11*s*s)/(1-11*s*s)-F(44,2**23) > F(99,10)

A = 50*404641512**2+9
M = A*A+44
X,Y,m = 14193815121543561700,-3495993995253725755,2017
assert X*X-11*Y*Y == M
a,b,c = 19**2+11*5**2,2*5*19,19**2-11*5**2
assert tuple((a*X-sign*11*b*Y-c*A)%m for sign in (1,-1)) == (1942,1621)
X1 = X+88*m*((isqrt(a*a*M)//c-X+44*m)//(88*m))
assert X1 == 60543780846859765508
assert (X1-44*m)**2*c*c < a*a*M < (X1+44*m)**2*c*c
R = 2*((X1-A)//11)
D2 = 11*R*R+4*A*R-16
assert R%8 == 2 and 0 < 11*R <= 18*A and isqrt(D2)**2 != D2
from pathlib import Path
from runpy import run_path
native=run_path(str(Path(__file__).with_name("native_phase_inputs.py")))
s=native["s"]
for h in (1,2):
    p,q,C=s["p"],s["q"],s["C"]
    P=5*C*p**h
    m=P*C*p*q*q
    assert m<2**179
    # The positive frozen index is far above 1200; the Pell generator's
    # positive coefficient implies Z>=2^n for every n>=1.
    assert s["E"]>1200
    assert (2**1200)//(389*m) > (2**60*m*m+1)**2
print("PASS: exact uniform rate, both native size regimes, and true/false height controls")
