c, d = 496791542, 496792621

def rem(p, e, u, v, offset=0):
    assert 0 <= 90*u <= c and 0 <= 90*v <= d
    m = p**e
    return (pow(3,c,m) + pow(5,d,m) + offset
            - pow(3,c-90*u,m) - pow(5,d-90*v,m)) % m

# First carries for the entire board.
first = []
for p in (7,19):
    assert pow(3,90,p) == pow(5,90,p) == 1
    first.append(tuple(pow(g,a,p)*((pow(g,90,p*p)-1)//p) % p
                       for g,a in ((3,c),(5,d))))
assert first == [(5,2),(12,15)]
assert all((a+22*b) % p == 0
           for p,(a,b) in zip((7,19),first))
assert 6*22 == 133-1 and 0 < 1+6 <= 85+6*22 < 266

def floor_sum(n,m,a,b):
    out = 0
    while True:
        q,a = divmod(a,m)
        r,b = divmod(b,m)
        out += q*n*(n-1)//2 + r*n
        n,b = divmod(a*n+b,m)
        if not n:
            return out
        m,a = a,m

assert floor_sum(85,133,-22,0)-floor_sum(85,133,-22,-22) == 15
failed = {}
for p, expected, roots in (
    (7,(2,2,0),{6,13}), (19,(17,10,6),{9,14})
):
    m = p**3
    x,y = pow(3,c-90,m),pow(5,d-90*22,m)
    step_x,step_y = pow(3,-540,m),pow(5,90,m)
    assert step_x % p == step_y % p == 1
    a,b = (step_x-1)//p,(step_y-1)//p
    z = rem(p,3,1,22)
    assert z % p**2 == (x*a+y*b) % p == 0
    coeff = (z//p**2, (-(x*a+y*b)//p)%p, -(x*a*a+y*b*b)%p)
    assert coeff == expected
    f,g,h = coeff
    failed[p] = set()
    for t in range(15):
        u,v = 1+6*t,22-t
        assert rem(2,3,u,v,2) == 2 and rem(3,2,u,v) == 0
        z = rem(p,4,u,v)
        assert z % p**2 == 0 and z != 0
        assert (z//p**2)%p == (f+g*t+h*t*(t-1)//2)%p
        if z % p**3 == 0:
            failed[p].add(t)
    assert failed[p] == roots

assert failed[7].isdisjoint(failed[19])
assert 15-len(failed[7] | failed[19]) == 11
print("PASS: 15 projected candidates, 4 exact odd carries, 11 survivors")

