def square_part_if_norm(n):
    assert n > 0
    d, p = 1, 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if p % 4 == 3:
            if e % 2:
                return 0
            d *= p**(e//2)
        p = 3 if p == 2 else p+2
    return 0 if n % 4 == 3 else d

s, t = 3**8+5**8, 3**16+5**8
for left, expected in [(61900000, (479, -745)),
                       (65200000, (-673, 1193))]:
    first = left+1 + (71-left-1) % 216
    pairs = [(square_part_if_norm(n-s), square_part_if_norm(n-t))
             for n in range(first, left+100001, 216)]
    def numerator(ok):
        a = sum(ok(u) for u, v in pairs)
        b = sum(ok(v) for u, v in pairs)
        c = sum(ok(u) and ok(v) for u, v in pairs)
        return len(pairs)*c-a*b
    assert len(pairs) == 463
    assert (numerator(bool), numerator(lambda d: 0 < d <= 3)) == expected

t = 3**16+5**80
assert (t-s) % 864 == 0
H = (t-s)//4
for r, y in [(71, 486), (179, 864)]:
    b = 648
    x = H-b*y
    n = s+(x+1)**2+(y+b)**2
    assert n == t+(x-1)**2+(y-b)**2
    assert n % 216 == r
    assert (n-s) % 49 == 0 and (n-t) % 7 == 5
print("both signed reversals and both cross-phase norm controls passed")