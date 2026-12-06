A = 3**540 - 3**113 + 7986363
T0, D = 5**5, 441*39929

def F(t):
    return t**54 - t**40 + A

def valuation(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

C, rem = divmod(F(T0), D)
assert rem == 0 and C.bit_length() == 832
assert D == 21**2 * (100**2 + 173**2)
s = 21**3
assert [(valuation(F(T0),p), valuation(s,p), C%p)
        for p in (3,7)] == [(2,3,2), (2,3,1)]
assert F(9) % 11 == 0
assert (54*9**53 - 40*9**39) % 11 == 6
assert (s*s - (9-T0)**2) % 11 == 5**2 % 11 == 3
t = (T0 + 4*s*pow(5,-1,121)) % 121
assert t == 31 and F(t) % 121 == 11 and D % 11 != 0
assert C % 11 == 4
assert all(valuation(11*s,p) > valuation(F(T0),p) for p in (3,7,11))
print("9261 passes 3,7 and fails 11; 101871 passes 3,7,11")
