"""Supplement S4's paired phase checks with a full order-factor screen."""
from math import gcd, prod

p = 17982707297185911173328698426234220871
h = 999039294288106176296038801457456715
factors = (3, 5, 7, 17, 31, 181, 237693994591, 419648690089638199)
assert prod(factors) == h and pow(729,h,p) == 1
assert all(pow(729,h//q,p) != 1 for q in factors)
step = h//gcd(h,315)
phases = ((29,134,209,314), (29,104,209,239))
labels = (5291672781685909325859454413420812982,
          17214426203399959042620439502391134065)
for label, expected in zip(labels,phases):
    accepted = []
    for t in sorted(set().union(*phases)):
        x = (pow(25,t,p)-label)%p
        if (pow(x,h,p)==1 and pow(x,step,p)==pow(729,t*step,p)
                and all(pow(x,h//q,p)!=1 for q in factors)):
            accepted.append(t)
    assert tuple(accepted)==expected
    print(label, accepted, "all eight order factors screened")
