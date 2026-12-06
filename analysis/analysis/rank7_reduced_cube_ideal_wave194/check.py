from math import isqrt

def reduced_leading(a, b, c):
    while True:
        q = (a-b)//(2*a)
        b, c = b+2*a*q, c+b*q+a*q*q
        if a <= c:
            return a
        a, b, c = c, -b, a

def power_two_gate(P):
    assert P % 24 == 7
    d = (P+1)//4
    end = isqrt(P//3).bit_length()-1
    roots = [0]
    for j in range(1, 3*end+1):
        r = roots[-1]
        if (r*r-r+d) % (1 << j):
            r += 1 << (j-1)
        assert (r*r-r+d) % (1 << j) == 0
        roots.append(r)

    def leading(j):
        a, r = 1 << j, roots[j]
        return reduced_leading(a, 1-2*r, (r*r-r+d)//a)

    ks = [k for k in range(1, end+1) if 4*(1 << (3*k)) >= P]
    return ks, [k for k in ks if leading(k) != 1 and leading(3*k) == 1]

z = 3**540+5**270+7986363-3**113-5**200
C, rem = divmod(z, 441*39929)
assert rem == 0 and C.bit_length() == 832
s = isqrt(C)+452
P = s*s-C  # Primality from the prior donor ECPP certificate.
assert P > 4*s
assert power_two_gate(P) == (list(range(142, 213)), [])
assert power_two_gate(31) == ([1], [1])
assert power_two_gate(367) == ([3], [3])
print("Literal: 71 eligible powers, zero order-three classes.")