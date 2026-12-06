from fractions import Fraction as F
from itertools import product

X, Y = range(3), range(5)
A = lambda x: int(x != 0)
B = lambda y: int(y >= 2)
C = lambda x,y: int((x,y) not in {(1,2),(1,3),(2,0),(2,1)})

lx = max(sum(2-A(x)-C(x,y) for x in X) for y in Y) / F(3)
ly = max(sum(2-B(y)-C(x,y) for y in Y) for x in X) / F(5)
gx = [F(sum(A(x)*C(x,y) for x in X), 3) for y in Y]
gy = [F(sum(B(y)*C(x,y) for y in Y), 5) for x in X]
after_x = sum(2-B(y)-gx[y] for y in Y) / F(5)
after_y = sum(2-A(x)-gy[x] for x in X) / F(3)

assert (lx, ly, after_x, after_y) == (F(2,3), F(4,5), F(1), F(13,15))
assert sum(A(x)*B(y)*C(x,y) for x,y in product(X,Y)) == 4
local=F(2*30119,1369*30120)+F(11027,37*11028)+F(42403,37*42404)
assert local == F(11150038613591,200858754747660)
print(lx,ly,after_x,after_y,local)
