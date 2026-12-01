from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

assert 10**229 < E < 10**230 and S > 0
assert 24641**2 < 24640**2+70400 < 24642**2
assert 6*2**8*19 < 2**15 and 2**16+172 < 2**17
assert 2*30**6*3**5*16*3*100*2**33 < 2**84
assert 2*2**84 < 9*2**82

# log(E) < 690. The power 50 clears the exponent 7/50.
scale = 2**78*690**3
assert scale*10**196 < E and scale**50 < E**7

def eta(k, p=None):
    def mul(x, y):
        a,b = x
        c,d = y
        out = a*c+10*b*d, a*d+b*c
        return out if p is None else tuple(z % p for z in out)
    x,y = (1,0),(19,6)
    while k:
        if k & 1:
            x = mul(x,y)
        y = mul(y,y)
        k //= 2
    return x

assert eta(10)[0] > 2**50
x,y = eta(10*E,79)
assert (x,y) == (9,18) and eta(10*S,79) == (1,0)
assert 22**2 % 79 == 10

u,v = 61*10**22+79, 73*10**22
d = u*u+v*v
a0 = 280*v*v+80*u*u-400*u*v
h0 = 200*(v*v-u*u)+200*u*v
g = gcd(a0,d)
assert g == 1 and gcd(u,v) == 1
assert 10**24 < d < 10**49
for a,b,H,expected in ((172,181,24244,(45,22)),
                       (a0,d,h0,(73,55))):
    A,B,C = 17600*b*b+2*a*b, a*(2*b-a), 356*a*b
    P,J,Q = A*B, C*(A+B), (A-B)**2+C*C
    assert gcd(a,b) == 1 and 0<a<2*b and A+B+C == H*H
    assert 4*P+2*J+Q == H**4
    assert J*J-4*P*Q == (A-B)**2*(C*C-4*P) != 0
    local = tuple(((A+B)*x+C+(A-B)*y*r) % 79 for r in (22,-22))
    assert local == expected and all(pow(z,39,79) == 1 for z in local)
    print(b, local)
