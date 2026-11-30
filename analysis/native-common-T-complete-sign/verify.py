x, u, v, y, z, w = 9, 1, 9, 25, 5, 5
h = x*x+y*y, u*u+z*z, v*v+w*w
T, L = y+z, 4*z

def norm(pair):
    a, b = pair
    return a*a+b*b

def check(rows, D):
    F = [(T*a, T*b) for a,b in rows]
    R = T*T*D
    for j in (1, 2):
        assert norm(F[j])-norm(F[0]) == R*(h[0]-h[j])
    return R, norm(F[0])

R, N0 = check([(z*x,z*y), (z*u,z*z), (z*v,z*w)], -z*z)
assert R < 0 and N0 == -R*h[0]

a, b = h[0]-h[1]-L*L, h[0]-h[2]-L*L
rows = [(a,b), (a+2*L*L,b), (a,b+2*L*L)]
R, _ = check(rows, 4*L*L)
assert R == (2*T*L)**2
assert all(a%(2*L) == b%(2*L) == 0 for a,b in rows)
coords = [(a//(2*L), b//(2*L)) for a,b in rows]
n = h[0]+norm(coords[0])
assert h[0] < n <= 2*h[0]
assert all(n-s == norm(c) for s,c in zip(h,coords))
print(n, coords)
# 780 [(7, 5), (27, 5), (7, 25)]

