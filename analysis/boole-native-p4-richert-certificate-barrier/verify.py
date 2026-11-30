from fractions import Fraction as Q
from math import factorial

# gamma > H_8 - log(9), and exp(H_8) > 15.
H8 = sum(Q(1, j) for j in range(1, 9))
assert sum(H8**j / factorial(j) for j in range(13)) > 15

def log_lower(a, b, terms):
    u = Q(a-b, a+b)
    return 2*sum(u**(2*j+1)/(2*j+1) for j in range(terms))

l1 = log_lower(84, 19, 4)
l2 = log_lower(42, 25, 1)
target = Q(33, 40)
assert l1 - Q(13, 20) > target
assert Q(10, 3)*Q(19, 100)*l1 > target
assert Q(5, 3)*l2 > target
assert 1 - Q(5, 4)*target == -Q(1, 32)
assert Q(235, 1000)*Q(21, 5) < Q(988, 1000)
print("uniform Richert certificate margin < -1/32")
