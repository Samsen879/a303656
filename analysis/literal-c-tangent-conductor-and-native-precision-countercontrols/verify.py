from hashlib import sha256
from math import gcd, isqrt, prod

t = 5**10
n = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, r = divmod(n, 441*39929)
assert not r and C.bit_length() == 832 and C % 64 == 1

q = 979672971239795730861721653419
# Each row gives certified factors of n-1 with product > sqrt(n).
# Base 2 supplies every Pocklington witness in the list.
chain = [
    (841097, [105137]),
    (3265261230241, [43,158359]),
    (143199984391, [13259,360007]),
    (2624383153938539701, [143199984391]),
    (396129642021791059548343, [2624383153938539701]),
    (489836485619897865430860826709, [396129642021791059548343]),
    (q, [489836485619897865430860826709]),
]
proved = {5,11,13,17,19,43,13259,39929,105137,158359,360007}
assert all(all(a % d for d in range(2,isqrt(a)+1)) for a in proved)
for a, ps in chain:
    f = prod(ps)
    assert set(ps) <= proved and (a-1)%f == 0 and f*f > a
    assert pow(2,a-1,a) == 1
    assert all(gcd(pow(2,(a-1)//p,a)-1,a) == 1 for p in ps)
    proved.add(a)

ps = [13,39929,841097,3265261230241,q]
B = 5*prod(ps)
assert B%4==3 and gcd(B,C)==1
assert (3*5**23)**3-4 == 17*prod(ps[2:])
J0 = 1262378016842056331057095518900
b = J0*t**19*(27*t**7-20)
assert b == B*(2*21**8*5*5**95*17)**2

def legendre(a,p):
    v = pow(a%p,(p-1)//2,p)
    assert v in (1,p-1)
    return 1 if v == 1 else -1

assert [legendre(C,p) for p in [5]+ps] == [1,1,-1,1,1,1]
assert [legendre(B,p) for p in (11,19)] == [1,-1]
assert all(gcd(C,pow(a,C*C-1,C)-1)==1 for a in (3,5,B))

M = 64*3**540*5**270*prod(ps)
assert gcd(C,M)==1
seeds = [
    [(3,0),(613,1),(36987,0),(1199097902637,0),
     (55189827071140117720840604874,0)],
    [(3,0),(19258,1),(18638,0),(404821364148,5),
     (377066242823991065644657715293,0)],
    [(6,0),(3896,1),(223288,0),(968024709411,0),
     (203342213573054884511897158358,0)],
]

def lift(pair,k,p,m):
    x,y = pair
    a = p
    target = C*pow(m,-1,p**k) % p**k
    inverse = pow(2*x,-1,p)
    assert (x*x+y*y-target)%p == 0
    for _ in range(1,k):
        x += a*((target-x*x-y*y)//a*inverse % p)
        a *= p
    assert (x*x+y*y-target)%a == 0
    return a,x,y

def join(rows):
    x,y,L = 0,0,1
    for p,a,b in rows:
        inverse = pow(L,-1,p)
        x += L*((a-x)*inverse % p)
        y += L*((b-y)*inverse % p)
        L *= p
    return x,y

for i,m in enumerate((1,209,361)):
    rows = [
        (64,[1,7,5][i],0),
        lift([(1,1),(1,0),(1,1)][i],540,3,m),
        lift([(2,0),(1,0),(2,0)][i],270,5,m),
    ]
    rows += [(p,x,y) for p,(x,y) in zip(ps,seeds[i])]
    rows += [(11,1,0),(19,1,0)]
    x,y = join(rows)
    V = x*x+y*y
    N = m*V
    assert gcd(x,y)==1 and V%11==V%19==1
    assert N%M==C%M
    print(m,N.bit_length(),sha256(str(N).encode()).hexdigest())