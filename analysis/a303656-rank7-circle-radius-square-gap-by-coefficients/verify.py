from fractions import Fraction as Qq
from math import comb

A = 3**540 - 3**113 + 7986363
T0 = 5**5
D = 441*39929
C, rem = divmod(T0**54-T0**40+A, D)
assert rem == 0 and C.bit_length() == 832

# Coefficients of F(T0+s), then F(T0+s)F(T0-s) in X=s*s.
f = [sum(c*comb(k,j)*T0**(k-j)
         for k,c in ((54,1),(40,-1),(0,A)) if j <= k)
     for j in range(55)]
R = [sum((-1)**j*f[j]*f[2*k-j]
         for j in range(max(0,2*k-54),min(54,2*k)+1))
     for k in range(55)]

# p[j] is the coefficient of X**(27-j).
p = [Qq(1)]
for j in range(1,28):
    p.append((Qq(R[54-j])-sum(p[k]*p[j-k] for k in range(1,j)))/2)
assert all(x.denominator == 1 for x in p)
p = list(map(int,p))
W = [R[j]-sum(p[k]*p[54-j-k]
              for k in range(28) if 0 <= 54-j-k < 28)
     for j in range(55)]
assert not any(W[27:]) and W[26] > 0

X = 2**33
p_tail = sum(Qq(abs(p[j]),X**j) for j in range(1,28))
w_tail = sum(Qq(abs(W[j]),X**(26-j)) for j in range(26))
assert p_tail < Qq(1,2)
assert w_tail < W[26] and W[26]+w_tail < 2**891

def scaled(a,b):
    def Fh(x):
        return x**54 - x**40*b**14 + A*b**54
    N = Fh(T0*b+a)*Fh(T0*b-a)
    Q = sum(p[j]*a**(54-2*j)*b**(2*j) for j in range(28))
    return N,Q

N,Q = scaled(2**446,1)
assert Q*Q < N < (Q+1)**2

N,Q = scaled(2**444*3**28+1,3)
assert (Q+1)**2 < N < (Q+7)**2
assert Q % 9 == 1 and (N-Q*Q) % 9 == 0
assert all(d*(d+2) % 9 for d in range(2,7))
print("coefficient bounds, integer gap, and denominator veto passed")
