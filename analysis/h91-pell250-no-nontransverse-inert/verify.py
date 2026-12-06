from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[x] for x in ("R", "M", "pell"))

def W(z):
    return 100*z**4 + 36*z*z + 5

for p in (3, 11, 23):
    assert pell(2*R, p*p) == pell(2*M, p*p) == (1, 0)

p = 23
assert pell(6, p*p) == (299, 358)
assert pell(24, p*p) == (1, 322)
for m, expected in [(3, 2), (207, 4)]:
    _, z = pell(2*m, p**5)
    assert W(z) % p**2 == 230
    d = 625*W(z) - 3036
    assert d % p**expected == 0 and d % p**(expected+1) != 0

p = 823
u, z = pell(2*(R+42*M), p*p)
g, h = pell(2*M*103, p*p)
assert W(z) % p**2 == p*624
assert ((g-1)*z + u*h)//p % p == 289
assert (400*z**3 + 72*z) % p == 457
print('three frozen exclusions, second-order off-orbit controls, and p823 derivative passed')
