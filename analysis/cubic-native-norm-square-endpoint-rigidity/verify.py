J = 78013467072450
assert J % 2 == 0 and J > 100000
assert 5**100000 > 100*(2**18981)**4

assert 630**2 + 1248**2 == 1398**2
assert (5**2 + 2**2, 1**2 + 2**2, 5*2 + 2) == (29, 5, 12)

def floor_part(p, sign):
    # floor(p * sqrt((sqrt(2)+sign)/2) / 3)
    lo, hi = 0, p
    while lo + 1 < hi:
        m = (lo + hi)//2
        t = 18*m*m - sign*p*p
        if t <= 0 or t*t <= 2*p**4:
            lo = m
        else:
            hi = m
    return lo

p = 5**6
q = p*p
r, s = 3*(floor_part(p, 1)+2), 3*floor_part(p, -1)
a, c = r*r-s*s-q, 2*r*s-q
assert (a+q)**2+(c+q)**2 == (r*r+s*s)**2
assert (a*a+c*c)%3 == 2 and a != c
assert 36*q < a*a+c*c < 400*q
print('both non-collinear exact square controls verified; native-box threshold checked')
