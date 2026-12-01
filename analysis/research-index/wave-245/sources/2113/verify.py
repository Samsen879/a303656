from collections import Counter
from fractions import Fraction as F

def orbit(a, q):
    x, values = 1, []
    while x not in values:
        values.append(x)
        x = a*x % q
    return values[values.index(x):]

def prefix(a, X):
    x, values = 1, []
    while 4*x <= X:
        values.append(x)
        x *= a
    return values

def signed(q, X):
    nu = Counter((a*a+b*b) % q for a in range(q) for b in range(q))
    def profile(A, B):
        labels = Counter((a+b) % q for a in A for b in B)
        return [F(sum(c*nu[(r-j) % q] for j,c in labels.items()),
                  q*len(A)*len(B)) for r in range(q)]
    H = profile(orbit(3,q), orbit(5,q))
    J = profile(prefix(3,X), prefix(5,X))
    return sum((j-h)*max(F(0),1-h) for j,h in zip(J,H))/q

assert (signed(7,F(61,2)), signed(7,F(201,2))) == (F(1,1764),-F(1,5292))
assert (signed(91,F(61,2)), signed(91,F(201,2))) == (
    F(182501,651085344), -F(243973,1953256032))
