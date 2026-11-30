from runpy import run_path

v = run_path("verify.py")
R, M, pell = (v[k] for k in ("R", "M", "pell"))
W = lambda z: 100*z**4 + 36*z*z + 5

def resultant(a, b, q):
    def times_w(c):
        return (-49284*c[1] % q, (c[0]-356*c[1]) % q)

    c, d = (2, 0), (0, 1)
    for _ in range(a):
        c, d = d, tuple((x-y) % q for x, y in zip(times_w(d), c))
    f = ((2*pell(4*abs(R*a+M*b), q)[0]-c[0]) % q, -c[1] % q)
    g = times_w(f)
    return (f[0]*g[1]-f[1]*g[0]) % q

for p, T, roots, pairs, expected, checks in [
    (5483, 2741, [2, 2610], [(1, 2), (914, -913)],
     [25315011, 6892131], [(2, 1, 2907), (4541839, 2, 1835)]),
    (823, 103, [42, 77], [(4, -1), (19, 21)],
     [383518, 292165], [(77, 1, 137), (31389, 2, 718)]),
]:
    start = (u, z) = pell(2*R, p)
    g, h = pell(2*M, p)
    found = []
    for k in range(p+1):
        if W(z) % p == 0:
            found.append(k)
        u, z = (u*g+250*z*h) % p, (u*h+z*g) % p
        if (u, z) == start:
            break
    assert (k+1, found) == (T, roots)
    assert [resultant(a, b, p*p) for a, b in pairs] == expected
    for k, e, unit in checks:
        assert all((a*k-b) % T == 0 for a, b in pairs)
        q = p**(e+1)
        assert W(pell(2*(R+M*k), q)[1]) % q == p**e*unit
