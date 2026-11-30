from itertools import product
from math import lcm

G = 18
ps = (7, 19)
P = lcm(6*7**3, 18*19**3)
box = list(product(range(1,14), repeat=2))

def delta(c,d,p,e,x,y):
    m = p**e
    return (pow(3,c,m) + pow(5,d,m)
            - pow(3,c-G*x,m) - pow(5,d-G*y,m)) % m

def val(z,p):
    return next((k for k in range(4) if z % p**(k+1)), 4)

def slope(c,d,p):
    a,b = [pow(g,z,p)*((pow(g,G,p*p)-1)//p) % p
           for g,z in ((3,c),(5,d))]
    assert a and b
    return -a*pow(b,-1,p) % p

for p in ps:
    assert all(pow(g,G,p) == pow(g,P,p**4) == 1 for g in (3,5))

for i in (0,1):
    c,d = 725+i*P,728+i*P
    assert [slope(c,d,p) for p in ps] == [11%7,11%19]
    assert all(c-G*x >= 2 and d-G*y >= 0
               and delta(c,d,2,3,x,y) == delta(c,d,3,2,x,y) == 0
               for x,y in box)
    candidates = [(x,y) for x,y in box
                  if all(delta(c,d,p,2,x,y)==0 for p in ps)]
    assert candidates == [(1,11),(13,10)]
    for offsets,expected in (
        ((0,0),[(2,2),(3,2)]),
        ((1078,48735),[(3,2),(2,3)])
    ):
        assert all(o == 0 or val(o,p)==2 for p,o in zip(ps,offsets))
        assert [tuple(val((delta(c,d,p,4,x,y)+o) % p**4,p)
                      for p,o in zip(ps,offsets))
                for x,y in candidates] == expected

    c,d = 2700+i*P,2712+i*P
    assert [slope(c,d,p) for p in ps] == [6,18]
    assert not any(all(delta(c,d,p,2,x,y)==0 for p in ps) for x,y in box)
    assert [val(delta(c,d,p,4,1,6),p) for p in ps] == [2,1]
    assert [val(delta(c,d,p,4,9,10),p) for p in ps] == [1,2]

print("PASS: same H gives 1/0 common survivors; shape obstruction verified")

