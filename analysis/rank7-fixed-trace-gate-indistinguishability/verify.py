from math import gcd, isqrt

S = 5**35
D = 1-S*S
B = 1024

def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n)+1))

def traces(w, first, step, count, d, p):
    def mul(u, v):
        a, b = u
        c, e = v
        return (a*c+d*b*e) % p, (a*e+b*c) % p

    def power(e):
        a, x = (1, 0), w
        while e:
            if e & 1:
                a = mul(a, x)
            x = mul(x, x)
            e //= 2
        return a

    current, stride = power(first), power(step)
    for _ in range(count):
        yield current[0]
        current = mul(current, stride)

def audit(p, q):
    n = p*q
    assert p != q and prime(p) and prime(q)
    assert n.bit_length() == 67 and n % 384 == 65
    for r in (p, q):
        assert gcd(r, 2*S*D) == 1
        u = pow(S, -1, r)
        for d, w in ((D, (u, u)), (-D, (S % r, 1))):
            babies = set(traces(w, 0, 1, B, d, r))
            assert babies.isdisjoint(traces(w, n, n, B, d, r))
            for m in (n-1, n+1):
                assert babies.isdisjoint(traces(w, m, B, B, d, r))
                assert babies.isdisjoint(
                    traces(w, m-B*(B-1), B, B, d, r))
    return n

C, remainder = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200,
                      441*39929)
assert remainder == 0 and C.bit_length() == 832 and C % 384 == 65

positive = audit(10000005889, 12764938817)
x, y = 6716531833, 9085024132
assert positive == x*x+y*y

p, q = 10000004359, 12764947319
negative = audit(p, q)
assert p % 4 == 3 and negative % p == 0 and negative % (p*p) != 0

print("positive:", positive, (x, y))
print("negative:", negative, f"v_{p} = 1")
print("both: 67 bits, residue 65 mod 384, every panel gcd = 1")
