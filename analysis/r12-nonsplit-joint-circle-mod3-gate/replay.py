# q=79**h == 1 mod 3 and a=A/q**2 == 1 mod 3
circle = {(x,y) for x in range(3) for y in range(3)
          if (x*x+y*y)%3 == 1}
pell = {(x,y) for x in range(3) for y in range(3)
        if x*y%3 == 2}
assert circle and pell and circle.isdisjoint(pell)

p = 73
assert 65*79**2-4 == 73*5557
assert pow(79,36,p) == 1 and pow(79,18,p) == p-1
assert pow(79,12,p) != 1
for q in (6,-6):
    assert (65*q*q-4)%p == 0
    assert pow((8*q-5)%p,36,p) == p-1

x,y = 7,14
for p,a,jac in ((31,28,16),(79,8,21)):
    assert (x*x+y*y-a)%p == 0
    assert (-627*x*x+166*x*y+636*y*y+4)%p == 0
    assert 4*(x*(83*x+636*y)-y*(-627*x+83*y))%p == jac
print("all-depth intersection veto, ramified norm veto, native local controls: PASS")

from itertools import product
allowed=0
for a,b,c,d in product(range(3),repeat=4):
    joint=any(((a*x+b*y)**2+(c*x+d*y)**2)%3==1 for x,y in circle)
    assert joint==(((a*a+c*c)%3==1) or ((b*b+d*d)%3==1))
    allowed+=joint
assert allowed==56
print("matrix mod-3 gate: 56 compatible and 25 excluded residue classes")
