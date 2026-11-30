from functools import cache
from math import prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
b,a = 3**46189,3**22610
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

def pair(us,h,vs):
    u = 2*prod(odd(phi(323,d)) for d in us)
    v = 3**h*prod(odd(phi(1,d)) for d in vs)
    assert A%u == B%v == 0
    assert (A//u-u)%2 == (B//v-v)%2 == 0
    return u,v

def check(us,h,vs,i,low,marks,reads,fail):
    u,v = pair(us,h,vs)
    s,t = A//u,B//v
    D = 13
    zx = 3*s-i*t-D*(3*u-i*v)
    zy = i*s+3*t-D*(i*u+3*v)
    assert zx%26 == zy%26 == 0
    x,y = zx//26,zy//26
    V0 = (x,y)
    V1 = (x+3*u,y+i*u)
    V2 = (x-i*v,y+3*v)
    V3 = (x+3*u-i*v,y+i*u+3*v)
    U = b*b+2*(x*x+y*y)
    assert 2*D*U == s*s+t*t+D*D*(u*u+v*v)
    n = 25+U*U
    assert H<n<=2*H and U%3==2 and U%2**32==low
    for row,((x,y),(z,w)) in ((4,(V0,V3)),(2,(V1,V2))):
        X,Y = 2*(x*z-y*w),2*(x*w+y*z)
        assert X*X+Y*Y == n-25-3**C[row-1]
    good = []
    for i,p in enumerate(P,1):
        r = [(U*U-pow(3,c,p*p))%(p*p) for c in C]
        if all(r) and all((v%p==0)==bool((i&j).bit_count()%2)
                          for j,v in enumerate(r,1)):
            good.append(p)
    assert tuple(good)==marks and tuple(U%(p*p) for p in marks)==reads
    assert tuple(p for p in I if any((U*U-pow(3,c,p))%p==0
                                   for c in C)) == fail
    if fail:
        assert [(U*U-pow(3,c,49))%49 for c in C] == [42,25,28,32,42,25,21]
    print("positive",low,marks,reads,fail)

check((2,3,6,8,9,18,24,54,72,216),1356,(912,2448,5168,139536),
      2,3983127259,(1181,53),(591682,1114),())
check((2,3,8,12,27,54,72,216),428,(48,144,2448,2736,8208,139536),
      -2,2750686779,(1181,29,53),(61411,726,743),(7,))

u,v = pair((2,12,36,54,108,216),19533,
           (816,2448,5168,7344,8208,15504,46512))
s,t = A//u,B//v
assert tuple(z%73 for z in (u,s,v,t)) == (0,66,24,46)
assert pow(3,C[0],73) == 1
gates = []
for U,S in ((u,s),(s,u)):
    for V,T in ((v,t),(t,v)):
        d = (1-(U*U+V*V)*(S*S+T*T))%73
        assert pow(d,36,73) == 72
        gates.append(d)
assert gates == [20,42,42,20]
print("all four old orientations excluded at 73",gates)
