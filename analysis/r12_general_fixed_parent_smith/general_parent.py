from itertools import product

def source(x, p, r, a, delta, beta):
    v0, v1, v2 = x[0]-2, x[1]+1, x[2]-3
    X, Y, Z = v0+v1, v1+v2, v2
    h = p**r
    f = p**a*X + Y*Y + h*Z + h*p**a
    g = (X+h)*Y + delta*p*h*h + beta*p*h*Z
    k = h*Z-Y*Y
    return f+g, g+k, k, f-k

def control(p, r, a, delta, beta):
    h = p**r
    counts, accepted = [], None
    for j in (1, 2):
        m = p**j
        good = []
        for u, w in product(range(m), repeat=2):
            X = -h - h*p**(r-a)*(u*u+w)
            Y, Z = h*u, h*w
            x = (2+X-Y+Z, -1+Y-Z, 3+Z)
            raw = all(v % (h*h*m) == 0
                      for v in source(x,p,r,a,delta,beta))
            high = -p**(r-a)*u*(u*u+w)+p*(delta+beta*w)
            assert raw == (high % m == (w-u*u) % m == 0)
            if raw:
                good.append(u)
        counts.append(len(good)*p**(2*r+a))
        accepted = sorted({u % p for u in good})
    return counts, accepted

for p, r in product((3,5,7), (2,3,4)):
    P = p**(3*r)
    cube_roots_one = [u for u in range(p) if pow(u,3,p)==1]
    tests = [
        (r-1,0,0,[P,P],[0]),
        (r-1,2,0,[P,len(cube_roots_one)*P],cube_roots_one),
        (r-1,0,1,[P,2*P],[0,pow(2,-1,p)]),
        (r-2,0,0,[P//p,P],list(range(p))),
    ]
    for a, delta, beta, counts, roots in tests:
        found = control(p,r,a,delta,beta)
        assert found == (counts,roots)
        print(p,r,a,delta,beta,*found)

    h = p**r
    assert all(h**3 % p**e == 0 for e in (2*r+1,2*r+2,3*r))
    assert h**3 % p**(3*r+1) != 0
    old, new = p**(2*r+1), p**(2*r+2)
    assert {x for x in range(0,old,h) if x*x%old==0} == {
        x for x in range(0,old,h) if h*x%old==0}
    assert sum(x*x%new==0 for x in range(0,new,h)) == p*h
    assert sum(h*x%new==0 for x in range(0,new,h)) == h
