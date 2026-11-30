from itertools import combinations

c,d = 496791542,496792621
P = (7,11,19)

def rem(p,e,s,t,offset=0):
    u,v = 133*s-66*t,11*t
    m = p**e
    return (pow(3,c,m)+pow(5,d,m)+offset
            -pow(3,c-90*u,m)-pow(5,d-90*v,m)) % m

def coeff(p):
    m = p**3
    X,Y = pow(3,c,m),pow(5,d,m)
    A,B,C = pow(3,-11970,m),pow(3,5940,m),pow(5,-990,m)
    assert A%p**2 == B%p == C%p == 1
    a,b = (B-1)//p,(C-1)//p
    assert (X*a+Y*b)%p == 0
    return (-X*((A-1)//p**2)%p, (-(X*a+Y*b)//p)%p,
            -(X*a*a+Y*b*b)%p)

poly = {p:coeff(p) for p in P}
assert poly == {7:(4,6,0),11:(5,7,0),19:(8,12,4)}

def root(p,t):
    a,b,g = poly[p]
    return (-(b*t+g*t*(t-1)//2)*pow(a,-1,p)) % p

def count(lo,ps):
    n = 0
    for t in (1,2,3):
        r,m = 0,1
        for p in ps:
            r += m*((root(p,t)-r)*pow(m,-1,p)%p)
            m *= p
        n += (lo+2-r)//m-(lo-1-r)//m
    return n

for lo,pair_counts in ((289,(1,1,0)),(422,(1,1,1))):
    assert [count(lo,(p,)) for p in P] == [2,1,1]
    pairs = tuple(count(lo,pq) for pq in combinations(P,2))
    assert pairs == pair_counts

    # Independent literal check at the physical row depth.
    actual = 0
    for t in (1,2,3):
        for s in range(lo,lo+3):
            u,v = 133*s-66*t,11*t
            assert 1 <= 90*u <= c and 1 <= 90*v <= d
            assert rem(2,3,s,t,2) == 2 and rem(3,2,s,t) == 0
            good = []
            for p in P:
                z = rem(p,4,s,t)
                assert z and z%p**2 == 0
                assert (z%p**3 == 0) == (s%p == root(p,t))
                good.append(z%p**3 != 0)
            actual += all(good)
    assert actual == 7 == 9-4+sum(sorted(pairs)[-2:])
    print(lo,pairs,actual)

