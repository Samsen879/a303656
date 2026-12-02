from collections import Counter
from fractions import Fraction as F

def read(p,i,j):
    return (pow(3,630*i,p)+pow(5,5+90*j,p)) % p

h = Counter(read(199,i,j) for i in range(11) for j in range(11)
            if read(23,i,j) and read(67,i,j))
assert sum(h.values()) == 100 and h[141] == 2 and h[0] == 0

R = [F(199*(100-h[t]),198*100) for t in range(199)]
assert sum(R) == 199
v = sum((r-1)**2 for r in R)/199
assert (R[141], R[0], v) == (F(9751,9900), F(199,198), F(4067,98010000))
print(R[141], R[0], v)
