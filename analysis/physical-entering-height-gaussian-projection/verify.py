from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt

X, q = F(65, 2), 144
Y = int(2*X)
def powers(a):
    x = 1
    while x <= Y:
        yield x
        x *= a

S = Counter(a+b for a in powers(3) for b in powers(5) if a+b <= Y)
K = Counter((a*a+b*b)%q for a in range(q) for b in range(q))

def mobius(n):
    z = 1
    for p in range(2,isqrt(n)+1):
        if n%p == 0:
            n //= p
            if n%p == 0:
                return 0
            z = -z
    return -z if n > 1 else z

def T(h):
    z = F(0)
    for d in range(1,q+1):
        if q%d or d%4 == 2:
            continue
        g = gcd(d,h)
        c = sum(b*mobius(d//b) for b in range(1,g+1) if g%b == 0)
        z += F((4 if d%4 == 0 else 1)*c,d*d)
    return z

def height(s):
    return min(X,max(F(0),2*X-s))/X

J = [sum(m*height(s)*F(K[(a-s)%q],q) for s,m in S.items())
     for a in range(q)]
cuts = [X]+[F(s) for s in sorted(S) if X<s<2*X]+[2*X]
joint = F(0)
for lo,hi in zip(cuts,cuts[1:]):
    v = [sum(F(m*K[(a-s)%q],q) for s,m in S.items() if s<=lo)
         for a in range(q)]
    joint += (hi-lo)/X*sum(z*z for z in v)/q
diag = sum(m*m*height(s)*T(0) for s,m in S.items())
off = sum(m*k*height(max(s,t))*T(s-t)
          for s,m in S.items() for t,k in S.items() if s!=t)
j2 = sum(z*z for z in J)/q
assert S[28] == 2 and joint == diag+off and joint > j2
assert 2**265 < 320*2**257 < 2**266
print(sum(S.values()), S[28], joint, diag, off, j2, joint-j2)
