from math import gcd, prod

Q = 25000
C, rem = divmod(
    3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
n = Q*Q*49*39929*C
r, rem = divmod(Q*Q*(3**113-7986363) + 8*5**70 + 1, 9)
assert rem == 0
L = n+r
assert gcd(n, L) == 1 and r*r < L < 2**882

P = 114399845016951322909879911366867541743002035181
bases = [37, 41, 67362697, P]
assert r == 3*1627*prod(bases)
assert 67362697 < 2**27 and P < 2**157
assert 3**3 < 37 and 3**16 < 67362697 and 110 < 2**7

# Natural-log upper bounds, using log(2) < 7/10.
logs = [5, 5, 19, 110]
for Y, digits in [
    ([0], 64), ([1], 64), ([2], 70), ([3], 71),
    ([0, 1], 73), ([0, 2], 78), ([1, 2], 78),
]:
    t = 4+len(Y)
    places = sorted(bases + [bases[j] for j in Y], reverse=True)
    third = places[2]
    assert third in (41, 67362697)
    prime_factor = 46 if third == 41 else (23*third+255)//256
    regulator = prod(logs)*prod(logs[j] for j in Y)
    B = ((t+1)**5 * 48**(4*t+7) * 2**(2*t+7)
         * prime_factor * regulator * 309)
    assert 2*B < 3*10**digits
