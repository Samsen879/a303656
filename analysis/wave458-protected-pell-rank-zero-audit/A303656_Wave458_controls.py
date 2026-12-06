#!/usr/bin/env python3
"""Wave 458: bounded exact controls for immutable Pell-29 evidence."""
from math import gcd, isqrt, lcm

# Frozen inputs from #766 and #770. Algorithms below are independent.
FIRST = (64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040, 183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440)
SECOND = (65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340, 773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240)
FIRST_ROWS = (
 (2,73,4259),(2,-19,19),(1,34,1907),(1,36,23),(2,53,227),
 (2,9,587),(1,37,107),(2,85,59),(2,89,383),(2,-31,31),
 (2,29,163),(2,37,719),(2,41,431),(2,45,2467),(1,41,103),
 (2,-23,283),(2,61,331),(2,5,1123),(2,65,223),(1,40,439),
 (2,1,179),(2,13,1523),(1,32,347),(2,25,1019),(2,81,1447),
 (2,49,23),(2,17,1399))
SECOND_ROWS = (
 (2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
 (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
 (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
 (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
 (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
 (2,65,223),(2,81,2459),(1,41,419))
FORMS = {(1, h) for h in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
FORMS.update((2, h) for h in range(-31, 90, 4))
POS = {0, 5, 9, 16, 17, 18, 26, 29}


def matrix_product(m, n, modulus):
    return tuple(tuple(sum(m[i][k] * n[k][j] for k in range(2)) % modulus
                       for j in range(2)) for i in range(2))


def torus_power(y, w, n, modulus):
    m = ((y, 29*w), (w, y))
    ans = ((1, 0), (0, 1))
    for digit in bin(n)[2:]:
        ans = matrix_product(ans, ans, modulus)
        if digit == "1":
            ans = matrix_product(ans, m, modulus)
    return ans[0][0], ans[1][0]


def offset(z):
    return z*z*(500*z*z + 180)


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def vp(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def protected_target(phase, rows):
    r, step = phase
    modulus = lcm(64, 81, 7**2, 11**2, 23**2, 43**2, 59**2,
                  *(p*p for _, _, p in rows), 47**2)
    yr, wr = torus_power(9801, 1820, r, modulus)
    ys, ws = torus_power(9801, 1820, step, modulus)
    assert 0 < r < step
    assert (yr*yr - 29*wr*wr) % modulus == 1
    assert wr % 4 == ws % 4 == 0
    assert (yr % (49*121), wr % (49*121)) == (1, 0)
    assert (ys % (49*121), ws % (49*121)) == (1, 0)
    low = FORMS - {(c,h) for c,h,_ in rows}
    assert len(rows) == 27 and len(low) == 20 and len(FORMS) == 47
    t = offset(3*wr)
    for c, h, p in rows:
        assert (c,h) in FORMS and is_prime(p) and p % 4 == 3
        assert (ys % (p*p), ws % (p*p)) == (1, 0)
        assert vp((c*t+h) % (p*p), p) == 1
    for _, h in low:
        v = vp(h, 2)
        assert (v < 5 and (h // 2**v) % 4 == 3) or any(
            vp(h,p) in (1,3) for p in (3,7,11))
    assert (2*t+73) % 4259**2 == 17_108_403
    return t, yr, wr, ys, ws


def odd_cover_panel():
    r, step = FIRST
    bad = set()
    successful_points = 0
    # Regenerate all affine Cayley addresses at the producer's small primes.
    for p in (3,7,11,19,23,43,67,103,107):
        size = p - (1 if pow(29,(p-1)//2,p) == 1 else -1)
        two = size & -size
        assert p % 4 == 3 and is_prime(p) and gcd(p,29) == 1
        assert r % two == step % two == 0
        for s in range(p*p):
            den = 1-29*s*s
            if den % p == 0:
                continue
            inv = pow(den,-1,p*p)
            y, w = ((1+29*s*s)*inv) % (p*p), (2*s*inv) % (p*p)
            if torus_power(y,w,p*(size//two),p*p) != (1,0):
                continue
            successful_points += 1
            t = offset(3*w)
            bad.update(h for h in range(45) if (t+h)%p == 0 and (t+h)%(p*p))
    assert set(range(45))-bad == POS
    return successful_points


def squares(p):
    return {a*a%p for a in range(p)}


def direct_local_controls():
    for c,h,p,root,expected in (
        (1,37,107,23,{1,10,12,14,49,87,92}),
        (1,36,23,16,{1,3,8}),
        (2,73,4259,3496,{1,33}),
    ):
        sq = squares(p)
        z_values = {z*z%p for z in range(p) if (c*offset(z)+h)%p == 0}
        assert z_values == {root}
        aa = {x*x%p for x in range(p)
              if (x*x+15)%p in sq and (x*x+120)%p in sq and
              (9+(30-x*x)*root)%p in sq}
        if p == 107:
            assert aa == expected
            radicals = {z for z in range(p) if z*z%p == 19}
            assert len(radicals) == 2
            assert not any(all((780+a+180*z)%p in sq for z in radicals) for a in aa)
        elif p == 23:
            assert aa == expected and not any((a+60)%p in sq for a in aa)
        else:
            assert expected <= aa
            radicals = {z for z in range(p) if z*z%p == 19}
            unit = sq-{0}
            assert len(radicals) == 2
            assert all((781+180*z)%p in unit for z in radicals)
            assert 93 in unit and (33+60*pow(13,-1,p))%p in unit
            lifts = [root+p*j for j in range(p)
                     if (1000*(root+p*j)**2+360*(root+p*j)+73)%(p*p)==p*4017]
            assert len(lifts) == 1 and lifts[0]%p in unit
    assert 110**2 == 5**4+450*5**2+225
    scale = 3
    roots = {r2-r1 for r1 in range(1, 135+1) for r2 in (135//r1,)
             if r1*r2 == 135 and r2 > r1 and (r2-r1)%2 == 0}
    r = {n//2 for n in roots if 0 < (n//2)**2 < 30*scale**2
         and isqrt((n//2)**2+120*scale**2)**2 == (n//2)**2+120*scale**2}
    assert r == {3} and 30*scale**2-3**2 == 9*29


def descent(a, b, positive, moduli):
    classes = {d for d in range(1, abs(b)+1)
               if b%d == 0 and all(d%(i*i) for i in range(2,isqrt(d)+1))}
    if not positive:
        classes |= {-d for d in classes}
    results = []
    for q in moduli:
        sq = squares(q)
        pairs = [(u*u%q, v*v%q) for u in range(q) for v in range(q)
                 if gcd(gcd(u,v),q)==1]
        classes = {d for d in classes if any(
            (d*u2*u2+a*u2*v2+(b//d)*v2*v2)%q in sq for u2,v2 in pairs)}
        results.append(sorted(classes))
    return results


def reduction(a,b,p):
    assert is_prime(p) and b*(a*a-4*b)%p != 0
    return 1+sum((y*y-x*(x*x+a*x+b))%p==0 for x in range(p) for y in range(p))


# A degree-four identity follows from five distinct integer evaluations.
for z in (-2,-1,0,1,2):
    a, b = 20*z*z, 10*z*z
    pairs = ((a-6*z,b+12*z),(a-4*z+2,b+8*z+1),(a+4,b+1),
             (a+3,b+3),(a+5,b-1),(a+2,b+5))
    assert [u*u+v*v-offset(z) for u,v in pairs] == [0,5,17,18,26,29]
assert 9801**2-29*1820**2==1
t0, y0, w0, a0, b0 = protected_target(FIRST,FIRST_ROWS)
t1, y1, w1, a1, b1 = protected_target(SECOND,SECOND_ROWS)
for p, v in ((23,9),(43,21),(59,3)):
    assert ((t0+13)%(p*p), a0%(p*p), b0%(p*p)) == (p*v,1,0)
    assert (y1%p,w1%p,a1%p,b1%p) == (1,0,1,0)
    assert (t1+13)%p == 13
assert 3*w0%23 == 19 and 3*w1%23 == 0 and t0%23 != t1%23
assert (1+50*pow(3,-1,23)*19**2)%23 == 7 and 7 not in squares(23)
assert (1+250*19**2)%23 == 22 and 22 not in squares(23)
for h,p,v in ((1,31,27),(20,47,3)):
    assert is_prime(p) and p%4==3
    assert (a1%(p*p),b1%(p*p),(t1+h)%(p*p)) == (1,0,p*v)
assert all((t1+h)%p for _,_,p in SECOND_ROWS for h in (4,13))
t = offset(5460)
assert t == 444365752646088000
for h,a,b in ((4,640162002,185898800),(9,178869603,642161520),
              (13,251872962,617191837),(16,-397448796,535163720),
              (36,430672944,508808970)):
    assert a*a+b*b == t+h
assert (2*t+73)%4259**2 == 8_362_993
print("two protected classes, 47 gates each, eight positives; integer near miss verified")
n = odd_cover_panel()
print("first translated-cover exclusion regenerated:", n, "odd-order Cayley addresses")
direct_local_controls()
print("direct local tests at 107, 23, 4259 and integer scale 3 verified")

for a,b,positive,moduli,expected in (
    (75,900,False,(16,27),[[-15,-3,1,5],[-15,1]]),
    (-150,2025,True,(81,125),[[1,5,15],[1,15]]),
    (345,-1125,False,(27,125),[[-15,-5,1,3],[-5,1,3]]),
    (-690,123525,True,(16,243),[[1,5,61,305],[1,61]]),
):
    actual = descent(a,b,positive,moduli)
    assert actual == expected
    print("descent", (a,b), actual)
assert [reduction(75,900,p) for p in (7,13)] == [8,12]
assert [reduction(345,-1125,p) for p in (7,11)] == [4,10]
print("literal good-reduction point counts: (8,12), (4,10)")
