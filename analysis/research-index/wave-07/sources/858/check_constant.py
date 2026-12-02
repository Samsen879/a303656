from fractions import Fraction as F
t=F(1,3)
log2=2*sum((t**(2*j+1)/(2*j+1) for j in range(20)),F(0))
tail=2*t**41/(41*(1-t*t))
u=F(693148,10**6)
assert log2+tail < u
r=F(268329,10**6)
assert r*r > F(72,1000)
bound=(1-2*u*u)*F(49,18*18*490)/(4*r)
assert bound>F(1124,10**8)
print("Exact lower bound normalized by kappa_H*kappa_L:",bound)
