from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E, S)
d, rem = divmod(S, 657*275*g)
assert (g, rem, d.bit_length()) == (600836544, 0, 755)
assert d % 29 == 0 and gcd(d, 330) == 1 and 221**4 > 2**31

def D(n, x, two, mul, sub):
    a, b = two, x
    for bit in bin(n)[2:]:
        c = sub(mul(a,b), x)
        if bit == "1":
            a, b = c, sub(mul(b,b), two)
        else:
            a, b = sub(mul(a,a), two), c
    return a

def sc(n, M):
    return D(n,38,2,lambda x,y:x*y%M,lambda x,y:(x-y)%M)

def mul(u, v):
    a,b = u
    c,e = v
    return a*c-49284*b*e, a*e+b*c-356*b*e

def sub(u, v):
    return u[0]-v[0], u[1]-v[1]

def nm(u):
    a,b = u
    return a*a-356*a*b+49284*b*b

def ev(f, x):
    u = (0,0)
    for c in reversed(f):
        u = sub(mul(u,x), (-c,0))
    return u

P = (1,4,-4,-1,1)
Q = (1,-12,12,43,-43,-34,34,10,-10,-1,1)

def factors(h):
    x = D(3*h,(0,1),(2,0),mul,sub)
    return (nm(ev(P,x)), nm(ev(P,D(5,x,(2,0),mul,sub))), nm(ev(Q,x)))

one, large = factors(1), factors(29)
assert tuple(x.bit_length() for x in one) == (188,936,468)
assert tuple(x.bit_length() for x in large) == (5425,27125,13563)
for x,y in zip(one,large):
    assert y % x == 0 and y//x >= 3
    assert gcd(sc(1728*d,y)-1,y) == 1

U1 = D(1728,38,2,int.__mul__,int.__sub__)-1
for A, gap, expected in zip(one[:2], (6,10), (467,931)):
    lo, hi = sorted((A,one[2]))
    x = pow(lo,-1,hi)
    if 2*x > hi:
        x -= hi
    y = (1-x*lo)//hi
    assert x*lo+y*hi == 1 and abs(y) <= abs(x)
    assert U1 > abs(x)*(lo+hi)+1
    assert abs(x).bit_length() == expected
    L = 93*d*gap//4
    assert L-12 > 2**761 and 2*L-942 > 2**762

print("fixed-factor and explicit-width controls verified")
