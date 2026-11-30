from functools import cache
from math import gcd, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
b,a = 3**46189,3**22610
A,B = (b*b-a)//2,(b*b+a)//2
H = 25+b**4

@cache
def phi(g,d):
    x = 3**(g*d)-1
    for e in range(1,d):
        if d%e == 0:
            x,r = divmod(x,phi(g,e))
            assert r == 0
    return x

def odd(x):
    return x//(x&-x)

def blocks(g,ds):
    return prod(odd(phi(g,d)) for d in ds)

def good(U,p):
    i = P.index(p)+1
    r = [(U*U-pow(3,c,p*p))%(p*p) for c in C]
    return all(r) and all((x%p==0)==bool((i&j).bit_count()%2)
                         for j,x in enumerate(r,1))

def inert_fail(U):
    return tuple(p for p in I if any((U*U-pow(3,c,p))%p==0 for c in C))

def literal(u,v,r,j):
    D = r*r+j*j
    assert gcd(r,j)==1 and A%u==B%v==0
    s,t = A//u,B//v
    z = r*s-j*t-D*(r*u-j*v)
    w = j*s+r*t-D*(j*u+r*v)
    assert z%(2*D)==w%(2*D)==0
    x,y = z//(2*D),w//(2*D)
    U = b*b+2*(x*x+y*y)
    n = 25+U*U
    assert H<n<=2*H and (U%3,U%64)==(2,27)
    for row,((x0,y0),(x1,y1)) in (
        (4,((x,y),(x+r*u-j*v,y+j*u+r*v))),
        (2,((x+r*u,y+j*u),(x-j*v,y+r*v)))):
        X,Y = 2*(x0*x1-y0*y1),2*(x0*y1+y0*x1)
        assert X*X+Y*Y==n-25-3**C[row-1]
    return U

old = (73,1181,29,53)
five = (73,1181,29,5501,53)
us = (1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672)
vs = (432,816,912,2448,5168,139536)
raw_u,raw_v = 2*blocks(19,us),3**951*blocks(1,vs)
assert raw_u%7==0 and B%(97*raw_v)==0
U = literal(raw_u//7,97*raw_v,3,-2)
assert U%2**32==174009051 and inert_fail(U)==()
assert tuple(p for p in P if good(U,p))==five
assert tuple(U%(p*p) for p in five)==(4965,183054,523,20243681,531)

us = (2,3,6,9,17,18,24,54,68,102,108,153,204,306,612,918,1224,3672)
vs = (144,272,816,2448,5168,7344,15504,46512)
raw = 8*blocks(19,us)
assert raw%7==0
V = literal(raw//7,17*3**21945*blocks(1,vs),3,-2)
assert V%2**32==2682968731 and inert_fail(V)==(23,)
assert tuple(p for p in P if good(V,p))==five
assert (V*V-pow(3,C[2],23**2))%23**2==460

u = 2*blocks(17,(2,3,4,12,24,38,54,108,342,456,1368,2052,4104))
v = 3**18508*blocks(1,(48,304,816,2448,2736,5168,7344,8208,15504,46512))
W = literal(u,v,3,2)
assert W%2**32==608661275 and not inert_fail(W)
assert tuple(p for p in P if good(W,p))==old
s = A//u
assert 4*u>b and 100*s>199*b and u%3 and s%3==0
for p in old:
    i = P.index(p)+1
    assert any((i&j).bit_count()%2 and pow(3,c,p)==1
               for j,c in enumerate(C,1))

F = [(sum(gcd(i,d)==1 for i in range(1,d+1)),phi(1,d))
     for d in range(16,139537,16) if 139536%d==0]
assert len(F)==16 and sum((z&-z).bit_length()-1 for _,z in F)==1
for D,expected in ((13,[11748,1476,2,1,0]),
                   (25,[11748,1564,0,0,0])):
    K = 2*D*prod(p*p for p in five)
    X = (s*s+D*D*u*u)%K
    states = [(0,0,1,1)]
    for degree,z in F:
        e,f = (z&-z).bit_length()-1,odd(z)%K
        states = [r for k,l,x,y in states for r in
                  ((k,l,x,y*f%K),(k+degree,l+e,x*f%K,y))]
    counts = [0]*5
    for k,e,x,y in states:
        for delta in ((-1,) if e else (-2,-1)):
            h = 46189+delta-k
            if not 0<h<22610:
                continue
            counts[0] += 1
            v0 = x*pow(3,h,K)%K
            t0 = y*pow(3,22610-h,K)%K
            z = (X+t0*t0+D*D*v0*v0)%K
            if z%(2*D):
                continue
            counts[1] += 1
            q = z//(2*D)
            if not all((q*q-1)%p==0 for p in old):
                continue
            counts[2] += 1
            if all(good(q,p) for p in old):
                counts[3] += 1
                counts[4] += good(q,5501)
    assert counts==expected
    print("fixed-u",D,counts)
print("PASS",U%2**32,five,"inert countercontrol",V%2**32)
