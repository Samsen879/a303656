p,U,V = 19,342,2736
q,P = p**4,18*p**3

def delta(c,d,t,m):
    assert 0 <= t*U <= c and 0 <= t*V <= d
    return (pow(3,c,m) + pow(5,d,m)
            - pow(3,c-U*t,m) - pow(5,d-V*t,m)) % m

def val(z):
    return next((k for k in range(4) if z % p**(k+1)), 4)

assert pow(3,U,p*p) == pow(5,V,p*p) == 1
assert pow(3,P,q) == pow(5,P,q) == 1
assert pow(3,U,8) == pow(5,V,8) == pow(5,V,9) == 1
for i,j in ((0,0),(1,2)):
    c,d = 6840+P*i,54720+P*j
    assert c-19*U >= 2
    assert delta(c,d,1,q) == 17*p**3
    assert delta(c,d+1,1,p**3) == 4*p**2
    offset = (p**3-delta(c,d+1,1,q)) % q
    assert val(offset) == 2
    for t in range(1,20):
        for D in (d,d+1):
            assert delta(c,D,t,8) == delta(c,D,t,9) == 0
        assert val(delta(c,d,t,q)) == (3 if t < 19 else 4)
        assert val((offset+delta(c,d+1,t,q))%q) == (3 if t == 1 else 2)
print("PASS: zero slope rejects 18, unit slope rejects 1")

