from math import isqrt, gcd
from random import Random

def floor_sum(n, m, a, b):
    total = 0
    while True:
        qa, a = divmod(a, m)
        qb, b = divmod(b, m)
        total += qa*n*(n-1)//2 + qb*n
        y = a*n + b
        if y < m:
            return total
        n, b = divmod(y, m)
        m, a = a, m

def strip(N, l, r, S=2**96):
    assert 0 <= l <= r and r*r < N
    stack, count = [(l,r)], 0
    while stack:
        l, r = stack.pop()
        count += 1
        if l == r:
            y = isqrt(N-l*l)
            if l*l + y*y == N:
                return count, (l,y)
            continue
        a = isqrt(S*S*(N-l*l))
        b = isqrt(S*S*(N-r*r))
        w, q = r-l, a+1
        upper = floor_sum(w+1, S*w, a-b, -a*w)
        lower = floor_sum(w+1, S*q, S*S*l, -q*q-1)
        assert upper >= lower
        if upper > lower:
            m = (l+r)//2
            stack.extend(((m+1,r),(l,m)))
    return count, None

N0 = 3**8+5**10-5**6-3**5
assert strip(N0-2873,73,89,256)[1] == (81,3122)
assert (N0-2873)//5 == 1265**2+592**2
assert (N0-2833)//5 % 49 == 7
assert strip(N0-2833,73,89,256)[1] is None

A, B = 3**270, 5**135
N = A*A+B*B+7986363-3**113-5**200
D = 441*39929
C, remainder = divmod(N,D)
assert remainder == 0 and D == 2100**2+3633**2
assert C.bit_length() == 832 and pow(2,C-1,C) != 1
assert strip(N,A-10**13,A+10**13) == (167451,None)
assert strip(N,B-10**13,B+10**13) == (1,None)
print("PASS")

assert C%8==1 and gcd(C,30*D)==1
rng=Random(213)
for _ in range(10000):
    n,m,a,b=rng.randrange(50),rng.randrange(1,100),rng.randrange(-200,201),rng.randrange(-200,201)
    assert floor_sum(n,m,a,b)==sum((a*j+b)//m for j in range(n))
for N in (120,125,325,1441,6566):
    for l in range(min(15,isqrt(N))):
        r=min(l+20,isqrt(N-1))
        hits=[x for x in range(l,r+1) if isqrt(N-x*x)**2==N-x*x]
        hit=strip(N,l,r,256)[1]
        assert (hit is not None)==bool(hits)
        assert not hit or hit[0] in hits
print("finite proof primitive controls passed")
