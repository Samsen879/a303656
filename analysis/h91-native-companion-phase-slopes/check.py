from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E, S)
d, rem = divmod(S, 657*275*g)
assert (g, rem) == (600836544, 0)
assert d % 13 == 0 and gcd(d, 36) == 1
u = 5215595*(E//g)
assert u % 9 == 2 and gcd(u, 9*d) == 1
phases = tuple((u*j+4)%9-4 for j in (-1, 2, -4))
assert phases == (-2, 4, 1)

def D(n, x, two, mul, sub):
    a, b = two, x
    for bit in bin(n)[2:]:
        z = sub(mul(a,b), x)
        if bit == "1":
            a, b = z, sub(mul(b,b), two)
        else:
            a, b = sub(mul(a,a), two), z
    return a

def mul(x, y):
    a,b = x
    c,e = y
    return a*c-49284*b*e, a*e+b*c-356*b*e

def sub(x, y):
    return x[0]-y[0], x[1]-y[1]

def norm(x):
    a,b = x
    return a*a-356*a*b+49284*b*b

Y = D(11, (-356,-1), (2,0), mul, sub)
for a,v in ((1,4), (2,-1)):
    m = 5**a
    h = 11-m*v
    assert h % 9 == 0 and gcd(h,d) == 1
    for e in (1,-1):
        X = D(m*abs(1-e*h), (0,1), (2,0), mul, sub)
        b,c = mul(X,Y)
        f,t = sub(mul(X,X), sub((4,0), mul(Y,Y)))
        for i,s in zip((1,2,4), phases):
            C = D(1152*abs(s), 38, 2, int.__mul__, int.__sub__)
            M = norm((C*C-b*C+f, t-c*C))
            V = D(15*g*d, 38, 2,
                  lambda x,y:x*y%M, lambda x,y:(x-y)%M)-1
            assert gcd(M,V) == 1
            print(a,i,e,M.bit_length())
