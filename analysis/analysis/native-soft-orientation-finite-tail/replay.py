from fractions import Fraction

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s)%196 == 0
J = (t-s)//196
a, b, M, D, w = 1200991, 65016, 65016, 17*37, 191
v0 = 46761957961866
assert (w*w+1)%D == 0

def vbar5(x, y):
    k = 0
    while (2*x-y)%5 == (x+2*y)%5 == 0:
        x, y = (2*x-y)//5, (x+2*y)//5
        k += 1
    return k

targets, weights = [], []
for j, expected in ((0,(0,0)), (4,(1,0))):
    v = v0 + a*M*D*j
    u, rem = divmod(J-b*v,a)
    m = (u+a)**2+(v+b)**2
    n = s+49*m
    assert rem == 0 and (u+a-w*(v+b))%D == 0 and m%D == 0
    assert n-t == 49*((u-a)**2+(v-b)**2) > 0
    assert (n%216,n%343,n%43) == (71,341,20)
    powers = vbar5(u+a,v+b), vbar5(u-a,v-b)
    assert powers == expected
    targets.append(n)
    weights.append(Fraction(1,5**(2*sum(powers))))

assert weights == [1,Fraction(1,25)]
lo, hi = min(targets)-1, max(targets)
assert all(lo < n <= hi for n in targets)

for ell, a0, root, expected in (
    (5,1,2,(25,13)), (17,1,4,(289,32)), (17,0,4,(272,32)),
):
    total = bad = 0
    for b0 in range(ell):
        for u0 in range(ell):
            for v0 in range(ell):
                if (a0*u0+b0*v0-J)%ell or not (a0 or b0):
                    continue
                total += 1
                bad += ((u0+a0-root*(v0+b0))%ell == 0
                        or (u0-a0-root*(v0-b0))%ell == 0)
    assert (total,bad) == expected
