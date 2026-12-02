from fractions import Fraction as F

K = F(15007470831624601, 14371504259765625)
J = K * F(2268000, 3220063) * F(1575, 1095)
assert J < F(9, 8)

N = 384
# #376: 2**(N-2) < w < 2**N, and sqrt(T) > 2**N
assert F(105, 2) * (4*(5+2*N)+5) < 2**18
assert 4*216 < 2**10
assert 2*F(9, 8)*216*5 < 2**12

a = F(1, 2**160)
error = 2**(12+5*N//16)*(2*a) + F(1, 2**(N-28))/a**2
global_bound = F(224885250841757, 10**18) + error
slice_bound = F(227577731963248, 10**18) + error

assert global_bound < F(224893, 10**9)
assert slice_bound < F(227586, 10**9)
print(J, error)
print(float(10**6*global_bound), float(10**6*slice_bound))
