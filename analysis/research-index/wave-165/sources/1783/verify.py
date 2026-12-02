def b2(n):
    assert n > 0
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if p % 4 == 3 and e % 2:
            return False
        p += 1
    return n % 4 != 3

s = 3**4 + 5**3
for j in range(1, 7):
    H, Q2 = 2**j, 2**(j+3)
    assert pow(5,H,Q2) == 1 + Q2//2
    # b tracks the power of 5 in the unit group (sign, 5-power).
    b = {(sign * pow(5,k,Q2)) % Q2: k
         for sign in (1,-1) for k in range(2*H)}
    assert len(b) == Q2//2
    for r in (71,179):
        for g in (1,81,81*49):
            base = (r-s) % 8
            assert g % 8 == 1
            for y in range(base,Q2//2,8):
                yy = y+Q2//2
                u = ((g*y+s-r)//8)*pow(27,-1,H) % H
                uu = ((g*yy+s-r)//8)*pow(27,-1,H) % H
                assert (g*y+s-r) % 8 == (g*yy+s-r) % 8 == 0
                assert (uu-u) % H == H//2
                assert (b[yy]-b[y]) % (2*H) == H
                for k in range(2*H):
                    chi_ratio = (k*H) % (2*H)
                    if k % 2 == 0:
                        assert chi_ratio == 0   # signed pair cancels
                    else:
                        assert chi_ratio == H
                        assert k not in (0,H)  # nonreal on 5

for r,z,expected in [(71,1,(24,16,0)), (179,2,(24,13,-1))]:
    targets = hits = signed = 0
    for u in range(400,900):
        if u % 3 != z or u % 7 != 2:
            continue
        v = r+216*u-s
        assert v > 0 and v % 81 == 0
        targets += 1
        if b2(v):
            hits += 1
            signed += (-1)**u
    assert (targets,hits,signed) == expected

print("joint higher dyadic controls passed")
