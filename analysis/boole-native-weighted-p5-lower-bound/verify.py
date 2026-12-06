from fractions import Fraction as Q

beta, b, kappa = Q(54, 1000), Q(225, 1000), Q(233, 1000)
lam = Q(5, 8)
assert 4*beta < kappa and beta < b < kappa
assert lam * (6 - Q(990, 1000)/b) == 1
assert Q(12, 1000) + kappa < Q(493, 2000)
assert beta/kappa + Q(1, 3) - beta/(kappa-beta) == Q(32959, 125121)
assert Q(32959, 125121) < Q(4, 15)
assert sum(Q(3, 2)**j / (1, 1, 2, 6, 24)[j]
           for j in range(5)) > b/beta
assert Q(13, 48) - lam*Q(2, 5) == Q(1, 48)
print("P5, margin 1/48 in units of 2*exp(gamma)")
