from math import gcd, isqrt
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[x] for x in ("R", "M", "pell"))
B = 2*M
assert B % 7 == 0 and B % 49 != 0 and 2*R % 7 == 0

for p, field, outer in [
    (3486631751, [1424001236], [
        (2531070251,968402860,1424001236,548229856,2206019065),
        (2531070251,2518228891,1424001236,548229856,3341040820)]),
    (69555585751, [31943567577,62652029044], [
        (36499789270,26792450488,31943567577,40964251245,1)]),
]:
    assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
    n = p-1
    d = gcd(n,B)
    m = n//d
    theta = pow(250,(p+1)//4,p)
    assert theta*theta%p == 250
    def scalar(w):
        return (w[0]+theta*w[1])%p
    assert m%35 == 0 and pow(scalar(pell(1,p)),n//35,p) == 1
    inv = pow(scalar(pell(2*R,p)),-1,p)

    def sqrt_mod(x):
        y = pow(x%p,(p+1)//4,p)
        return y if y*y%p == x%p else None

    roots = set()
    s = sqrt_mod(-11)
    for w in (s,-s):
        z = sqrt_mod((-9+2*w)*pow(50,-1,p))
        if z is not None:
            u = sqrt_mod(1+250*z*z)
            if u is not None:
                roots.update((x%p,y%p) for x in (u,-u) for y in (z,-z))

    assert sorted({z*z%p for _,z in roots}) == field
    got = []
    for u,z in sorted(roots):
        y = scalar((u,z))*inv%p
        if pow(y,m,p) == 1:
            got.append((u,z,z*z%p,pow(y,m//5,p),pow(y,m//7,p)))
    assert got == outer
    if len(got) == 2:
        assert got[0][-1]*got[1][-1]%p == 1
assert 24642**2+2-64*3036*3125==28166
print('both genuine native pairing controls; quotient octic constants')
