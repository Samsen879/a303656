from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[key] for key in ("R", "M", "pell"))
q = 625

def f(z, u):
    return (4*z*z+1)*u*u - 6*z*u + 25*z*z+5

assert pell(2*R, q) == (501, 533)
assert pell(2*M, q) == (1, 575)
for k in range(5):
    _, z = pell(2*(R+M*k), q)
    assert z == (533+575*k) % q
    roots = [u for u in range(q) if f(z, u) % q == 0]
    assert roots == sorted([(285+375*k) % q, 329])
    assert [f(z, u) % 125 for u in (10, 85)] == [75, 100]
    assert f(z, 79) % q == 500
    print(k, z, roots)
