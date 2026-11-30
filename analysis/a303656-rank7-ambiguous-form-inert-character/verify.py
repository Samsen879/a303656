from math import gcd, isqrt

def reduce_form(a, b, c):
    while True:
        q = (a - b) // (2*a)
        b, c = b + 2*q*a, c + q*b + q*q*a
        if a <= c:
            return a, abs(b) if a == c else b, c
        a, b, c = c, -b, a

def decode(form):
    a, b, c = form
    assert form == reduce_form(*form) and gcd(gcd(a,b),c) == 1
    n, rem = divmod(4*a*c-b*b, 4)
    assert rem == 0 and n > 4 and n % 4 == 1
    if b == 0:
        d, e = a, c
    elif b == a:
        d, e = a//2, 2*c-a//2
    elif a == c:
        d, e = a-b//2, a+b//2
    else:
        return None
    assert d*e == n and gcd(d,e) == 1
    return d, e, 1 if d % 4 == 1 else -1

def blocks(n, divisors):
    parts = [n]
    for d in divisors:
        assert n % d == 0 and gcd(d,n//d) == 1
        refined = []
        for a in parts:
            g = gcd(a,d)
            refined.extend(q for q in (g,a//g) if q > 1)
        parts = refined
    return sorted(parts)

def is_power(n, exponent):
    lo, hi = 1, 1 << ((n.bit_length()+exponent-1)//exponent)
    while lo < hi:
        mid = (lo+hi)//2
        if mid**exponent < n:
            lo = mid+1
        else:
            hi = mid
    return lo**exponent == n

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832 and C % 24 == 17
assert pow(2,C-1,C) != 1
for e in range(2,C.bit_length()):
    if all(e % k for k in range(2,isqrt(e)+1)):
        assert not is_power(C,e)

M = C-2370**2
i = pow(2,(M-1)//4,M)
assert (i*i+1) % M == 0 and gcd(2370,C) == 1
r = 2370*i % M
anchor = reduce_form(M,2*r,(r*r+C)//M)
assert decode(anchor) is None
assert 0 < abs(anchor[1]) < anchor[0] < anchor[2]
assert decode((2,2,(C+1)//2)) == (1,C,1)
print("literal: 832 bits, composite, not a perfect power")
print("anchor: nonambiguous; dyadic sign: +1")

assert decode((3,0,7)) == decode((5,4,5)) == (3,7,-1)
# The root 4 mod 5 lifts to 9 mod 25 for x^2 = -69.
# Squaring [5,8,17] thus gives [25,18,6], before reduction.
assert (4**2+69) % 5 == (9**2+69) % 25 == 0 and 9 % 5 == 4
assert reduce_form(25,18,6) == (6,6,13)
assert decode((6,6,13)) == (3,23,-1)
assert blocks(69,[3]) == [3,23]
assert 4361 == 35**2+56**2 == 49*89
assert decode((49,0,89)) == (49,89,1)
assert blocks(4361,[49]) == [49,89]
assert 34601 % 49 == 7 and decode((7,0,4943)) == (7,4943,-1)
assert [41-6**2,4361-66**2,34601-186**2] == [5,5,5]
print("controls: 69 square class detects v3=1; 4361 allows v7=2; 34601 has v7=1")
