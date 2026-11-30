z, w, u, v = 5, 25, 3, 1
e, y0 = (z-w)//2, (z+w)//2
for x, expected in ((10, 0), (11, -42)):
    DQ = -2*(x*x+y0*y0) + u*u+v*v+z*z+w*w
    assert DQ-(u*u+v*v) == -2*(x+e)*(x-e) == expected
assert -4*(-e) == -40  # x 导数，取在 g=A=0 的点

