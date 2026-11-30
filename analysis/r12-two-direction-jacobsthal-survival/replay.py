from math import lcm

U = 2394
P = lcm(6*7**3, 18*19**3)
assert P == 42347466

def delta(c,d,x,y,m):
    assert 0 <= x*U <= c and 0 <= y*U <= d
    return (pow(3,c,m) + pow(5,d,m)
            - pow(3,c-U*x,m) - pow(5,d-U*y,m)) % m

def val(z,p):
    return next((k for k in range(4) if z % p**(k+1)), 4)

for p in (7,19):
    assert all(pow(g,U,p*p)==1 and pow(g,P,p**4)==1 for g in (3,5))
assert pow(3,U,8) == pow(5,U,8) == pow(5,U,9) == 1

for i,j in ((0,0),(1,1)):
    c,d = 47882+P*i,95773+P*j
    assert c-18*U >= 2 and d-36*U >= 0
    for p,slopes in ((7,(0,5)),(19,(3,0))):
        z = [delta(c,d,1,y,p**3) for y in (1,2)]
        assert all(a % p**2 == 0 for a in z)
        assert tuple(-(a//p**2)%p for a in z) == slopes
    assert delta(c,d,1,1,7**4) == 2*7**3
    assert delta(c,d,1,2,19**4) == 7*19**3
    assert all(val(delta(c,d,r,r,7**4),7)==3 for r in range(1,7))
    assert all(val(delta(c,d,r,2*r,19**4),19)==3 for r in range(1,19))

    for r in range(1,7):
        for s in range(1,7):
            x,y = r+s,r+2*s
            assert c-x*U >= 2
            assert delta(c,d,x,y,8) == delta(c,d,x,y,9) == 0
            assert all(val(delta(c,d,x,y,p**4),p)==2 for p in (7,19))

    if i:
        assert delta(c,d,2*19**2,3*19**2,19**4) == 0
        for r in range(1,20):
            for s in range(1,7):
                x,y = 19*(r+s),19*(r+2*s)
                assert c-x*U >= 2
                assert delta(c,d,x,y,8) == delta(c,d,x,y,9) == 0
                assert val(delta(c,d,x,y,19**4),19) == (3 if r<19 else 4)
print("PASS: single rays reject 6 and 18, mixed box leaves 36, odd layer blocks 108")

