z, w = 5, 25
for r in (3, 9, 27):
    x, u, v = 15-4*r, r, r
    assert x+3*u+v-3*z == 0
    assert u*u+z*z-v*v-w*w == -600
    assert x*x-u*u == 15*r*r-120*r+225

u, v = 3, 1
assert 125*u*v-3*z*w == 0
assert u*u+z*z-v*v-w*w == -592

h = (634, 34, 34)
coords = ((3,5), (3,25), (3,25))
assert [s+a*a+b*b for s,(a,b) in zip(h,coords)] == [668]*3
assert h[0] < 668 <= 2*h[0]

