from math import gcd, isqrt

def saturate(n, f):
    return gcd(n, pow(f, n.bit_length(), n))

def proper_saturated(n, f):
    # Requires a proper factor f of n and n not a perfect power.
    assert 1 < f < n and n % f == 0
    d = saturate(n, f)
    if d < n:
        return d
    L = n.bit_length()**2 + 1
    F = f**L
    lo, hi = 0, L
    while hi-lo > 1:
        k = (lo+hi)//2
        if saturate(n, F//gcd(F,n**k)) == n:
            lo = k
        else:
            hi = k
    d = saturate(n, F//gcd(F,n**hi))
    assert 1 < d < n and gcd(d,n//d) == 1
    return d

# f=15 meets every prime here, so simple saturation alone gives n.
assert proper_saturated(3**2*5**3, 15) == 9

for M,n,x,y,d in [(101,105,11350757,342824,7),
                  (149,153,42209486,1102153,9)]:
    assert all(M % k for k in range(2,isqrt(M)+1))
    assert n == M+4 and x*x+M*y*y == n**7
    assert gcd(gcd(x,y),n) == 1 and gcd(n,x-2*y) == d
    assert gcd(d,n//d) == 1
    print(n, "j=7 split", d, n//d)
assert 105 % 49 == 7 and 153 == 3**2+12**2

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
M = C-2370**2
assert rem == 0 and M % 8 == 5 and M % 9 == 2
assert 2*3**524 < M < 3**525
assert (M+16) % 9 == 0 and gcd(gcd(9,8),(M+16)//9) == 1
print("literal: [9,8,(M+16)/9], odd order >= 525")
