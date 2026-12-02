from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

def mul(a, b, m=None):
    x, y = a
    u, v = b
    out = (x*u+10*y*v, x*v+y*u)
    return out if m is None else tuple(c % m for c in out)

def eta(k, m=None):
    a, b = (1, 0), (19, 6)
    while k:
        if k & 1:
            a = mul(a, b, m)
        b = mul(b, b, m)
        k //= 2
    return a

a, b, H = 172, 181, 24244
A, B1, C = 17600*b*b+2*a*b, a*(2*b-a), 356*a*b
P, J, Q = A*B1, C*(A+B1), (A-B1)**2+C*C
assert A+B1+C == H*H and (A-B1)*(C*C-4*P) != 0
assert gcd(a,b) == 1 and 0 < a < 2*b

u, v = 61, 73
X = 100*(v*v-u*u)-400*u*v
Y = 200*(v*v-u*u)+200*u*v
d = v*v+u*u
g = gcd(gcd(X,Y),d)
assert g == 50 and ((X+180*d)//g, d//g, Y//g) == (a,b,H)

M = 2**35*b**4
V = 2**16*P**3*M**4
assert V.bit_length() == 409
assert 16*(isqrt(P)+1)*M**3 < 2**250
assert eta(10)[0] > 2**50
assert E+10*S >= 9 and E+29*S <= 3*(E+10*S)-5

x, y = eta(10*E,79)
assert (x,y) == (9,18) and eta(10*S,79) == (1,0)
assert [((A+B1)*x+C+(A-B1)*y*r) % 79 for r in (22,-22)] == [45,22]
assert all(pow(f,39,79) == 1 for f in (45,22))

for n in (0,10,11,12,13):
    x, y = eta(10*n)
    F0, F1 = (A+B1)*x+C, (A-B1)*y
    norm = F0*F0-10*F1*F1
    assert norm == P*(2*x)**2+J*(2*x)+Q
    root = isqrt(norm)
    if n == 0:
        assert root == H*H and root*root == norm
    else:
        assert root*root < norm < (root+1)**2
        print(n, norm.bit_length(), root % 1000003)