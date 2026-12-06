from fractions import Fraction as F
from math import prod, gcd
from stock_values import stock
for s,t,k,l in ((793,799,133,-132),(799,793,-132,133)):
    assert s*k+t*l == 1 and (2*s-t-1)%3==0
    assert prod(q-1 for q in stock if s%q==0)=={793:720,799:736}[s]
for q in stock:
    a,b = -pow(3184,-1,q)%q, pow(1592,-1,q)%q
    assert a*b%q and (2*(-6*a+793*b)-1)%q==0 and (2*(6*a+799*b)-1)%q==0
print("PASS exact stock fibre and unique intersection controls")
