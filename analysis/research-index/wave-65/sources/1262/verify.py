from math import isqrt

D = 2396217167350200
R, M = 256670809, 1370627844

def data(E):
    assert E > 1 and E % 2
    a, b = 500*E, 180*E
    c = -(E-1)*(25*E-1)//4
    assert c < 0 and a-b*D+c*D*D < 0
    return a,b,c

def pullback(E,X,Y):
    a,b,c = data(E)
    assert Y*Y == X*(X*X+b*X+a*c)
    if X <= 0 or X % a:
        return None
    Z = isqrt(X//a)
    if a*Z*Z != X or Y % (a*Z):
        return None
    return Z,Y//(a*Z)

p = 6947
assert p%4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
assert R == p*36947 and R+M == 1627298653

E, Z, k = 98881, 6, 60060
a,b,c = data(E)
X,Y = a*Z*Z,a*Z*k
assert pullback(E,X,Y) == (Z,k)
assert pullback(E,0,0) is None
assert isqrt(1+D*Z*Z)**2 != 1+D*Z*Z
print(R+M, X, Y)
