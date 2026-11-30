from functools import cache
from math import prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
b,a,D = 3**46189,3**22610,13
A,B = (b*b-a)//2,(b*b+a)//2
H = 25+b**4

@cache
def phi(g,d):
    z = 3**(g*d)-1
    for e in range(1,d):
        if d%e == 0:
            z,r = divmod(z,phi(g,e))
            assert r == 0
    return z

def odd(z):
    return z//(z&-z)

def marked(U,i,p):
    V = [(U*U-pow(3,c,p*p))%(p*p) for c in C]
    return all(V) and all((z%p==0)==bool((i&j).bit_count()%2)
                          for j,z in enumerate(V,1))

def layer(m,targets):
    Q = {x*x%m for x in range(m)}
    def image(f):
        return {x for x in range(m)
                if (x+2*D*f)%m in Q and (x-2*D*f)%m in Q}
    X,Y = image(A%m),image(B%m)
    J = {x for x in X if any((2*D*u-x)%m in Y for u in targets)}
    return X,Y,J

for p,want in ((53,(98,638,689,426,28196,26068)),
               (73,(138,2628,1314,1022,85264,80592))):
    m = p*p
    T0 = [u for u in range(m) if (u*u-1)%p == 0]
    T = [u for u in T0 if marked(u,P.index(p)+1,p)]
    X,Y,J = layer(m,T)
    def number(U):
        return sum((2*D*U-x)%m in Y for x in X)
    got = (len(T),len(X),len(Y),len(J),
           sum(map(number,T0)),sum(map(number,T)))
    assert got == want
    print("layer",p,got)

X,Y,_ = layer(73**2,[802])
assert 8 in X and 4857 in Y and (8+4857-26*802)%73**2 == 0
assert 802%73 == 72 and (802**2-pow(3,C[6],73**2))%73**2 == 0
assert not marked(802,1,73)

us = (1,2,17,34,38,68,76,102,114,204,408,456,2584,3876,7752)
u = 8*prod(odd(phi(9,d)) for d in us)
assert A%u == 0 and u%13 == 0
s = A//u

for h,vs,low,marks,regs in (
    (3252,(16,432,816,912,2448,139536),
     3272182747,(73,53),(1605,1061)),
    (21396,(16,304,816,912,2448,7344,8208,15504,46512),
     2749631963,(73,29,53),(2554,521,1591)),
):
    v = 3**h*prod(odd(phi(1,d)) for d in vs)
    assert B%v == 0
    t = B//v
    z = 3*s+2*t-D*(3*u+2*v)
    w = -2*s+3*t-D*(-2*u+3*v)
    assert z%26 == w%26 == 0
    x,y = z//26,w//26
    U = b*b+2*(x*x+y*y)
    n = 25+U*U
    assert H<n<=2*H and (U%3,U%64,U%2**32)==(2,27,low)
    for row,((r,s0),(z,w)) in (
        (4,((x,y),(x+3*u+2*v,y-2*u+3*v))),
        (2,((x+3*u,y-2*u),(x+2*v,y+3*v))),
    ):
        X,Y = 2*(r*z-s0*w),2*(r*w+s0*z)
        assert X*X+Y*Y == n-25-3**C[row-1]
    good = tuple(p for i,p in enumerate(P,1) if marked(U,i,p))
    assert good==marks and tuple(U%(p*p) for p in marks)==regs
    assert all((U*U-pow(3,c,p))%p for p in I for c in C)
    print("positive",low,good,regs)
