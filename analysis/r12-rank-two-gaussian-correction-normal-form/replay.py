from math import isqrt

for F, roots in (
    ((2660,-4658,264), ((79,8,13,32,38),(31,28,15,12,11))),
    ((-627,83,636), ((79,8,7,14,21),(31,28,7,14,16))),
):
    a,b,c = F
    for p,n,x,y,j in roots:
        assert (x*x+y*y-n)%p == 0
        assert (a*x*x+2*b*x*y+c*y*y+4)%p == 0
        assert 4*(x*(b*x+c*y)-y*(a*x+b*y))%p == j

assert (35*19,-(19+35*66),66) == (665,-2329,66)
assert 66*35-19 == 2291 and 67%2291 != 0
assert isqrt(405661)**2 != 405661
print("rank-two split veto and both nonsingular local controls: PASS")

