from hashlib import sha256
from math import gcd, isqrt

A, B, S, T, K = 3**270, 5**135, 3**113, 5**100, 7986363
p = 39929
den = 441*p
N = A*A + B*B - T*T - S + K
C, rem = divmod(N, den)
assert rem == 0 and C.bit_length() == 832 and gcd(C,21*p) == 1
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
assert 100**2 + 173**2 == p
assert all(p % d for d in range(2, isqrt(p)+1))

H = 2**17
L0 = T+S+1
L = B+L0
E0 = T*T+S+K
E = B*B+E0

# Each pair is (upper bound on the remainder, smallest nonzero step).
checks = [
    (4*H**2*A*L + 2*H**2*L**2 + E, A*A),
    (2*A*H*L0 + 2*H**2*L**2 + E, 2*A*B),
    (2*A*H*(S+1) + H**2*((B+L0)**2+L0**2) + E, 2*A*T),
    (2*A*H*(S+1) + H**2*(S+1)**2 + 2*H**2*B*L0
     + H**2*L0**2 + E0, B*B),
    (2*A*H + H**2*(S+1)**2 + 2*B*H*L0 + H**2*L0**2 + E0,
     2*A*S),
    (2*A*H + H**2 + 2*B*H*(S+1) + H**2*L0**2 + E0, 2*B*T),
    (2*A*H + H**2 + 2*B*H + H**2*(S+1)**2 + E0, 2*B*S),
    (2*H*(A+B) + 2*H**2, T*T+S-K),
]
assert all(remainder < step for remainder, step in checks)

x, y = A-519, B-1343
r, rrem = divmod(100*x+173*y, 21*p)
s, srem = divmod(100*y-173*x, 21*p)
assert rrem == srem == 0
positive = r*r+s*s
assert positive.bit_length() == 832 and den*positive == x*x+y*y

negative = C+188
assert negative.bit_length() == 832
assert negative%4 == C%4 and negative%49 == 7
print("8 literal inequalities passed; both 832-bit controls verified")
