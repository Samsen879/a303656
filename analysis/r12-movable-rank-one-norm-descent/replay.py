from fractions import Fraction as Q

q, u, v, s = 79, -76, 67, 2053
for p, a, x, y, want in ((79,8,2,2,63),(31,28,0,11,27)):
    assert (x*x+y*y-a)%p == 0
    assert (y*(2*q*u*x+(2*q*v+s)*y)+4)%p == 0
    det = 2*x*(2*q*u*x+2*(2*q*v+s)*y) - 2*y*(2*q*u*y)
    assert det%p == want

assert [y for y in (1,2,4) if (s*y*y+4)%q==0] == [2]
x = Q(-2-2*(2*q*v+s),2*q*u)
assert x == Q(3160,1501)
assert 175**2+24**2 == 5*79**2-4
assert 41475**2+5688**2 == 9*79**2*(5*79**2-4)
print("both nonsingular local roots, integer descent and ambient coordinates: PASS")

