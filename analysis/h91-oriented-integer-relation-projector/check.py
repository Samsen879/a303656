from math import gcd, isqrt, prod

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E, S)
d, rem = divmod(S, 657*275*g)
Q = (13,17,29,37,41,43,47,53,59,61,67,71,79,83,89,97,101,103,
     107,109,113,127,131,137,151,163,167,173,179,181,193,211,227,
     233,239,251,263,271,281,283,293,307,313,331,347,359,367,379,
     419,431,439,443,463,467,479,487,503,547,563,587,593,643,
     739,751,787,839,991,1051,1187,1423,1447,1451,1459,1543,
     1747,1879,2011,2083,2143,2179,2203,2243,2467,2539,3011,
     4007,4243,4259,17923)
assert (g, rem) == (600836544, 0)
assert len(Q) == len(set(Q)) == 89 and prod(Q) == d
assert all(all(q % j for j in range(2, isqrt(q)+1)) for q in Q)
assert (2*prod(Q[-22:]))**3 < d < (2*prod(Q[-23:]))**3

p, d0 = 8566145281, 1073
O = pow(2397345324, 20*E, p)
omega = pow(O, 3*d0, p)
x, y = pow(4706502153, 4032, p), pow(1680348962, 63360, p)
x,y = (z if pow(z,3*d0,p) == omega else pow(z,-1,p) for z in (x,y))
assert pow(x,3*d0,p) == pow(y,3*d0,p) == omega
assert pow(x*y,d0,p) == pow(O,-4*d0,p)
G = pow(O,9,p)
w = x*y*pow(O,4,p) % p
b = pow(x,11,p)*pow(y,20,p)*pow(O,80,p) % p
assert (w,b,G) == (1983847934,4371684102,6489262212)
assert pow(G,d0,p) == 1 and all(pow(G,d0//q,p) != 1 for q in (29,37))

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

for A,B,C,delta in (
    ((0,-2,7),(-11,-2,-3),(-8,11,3),1),
    ((-14,-13,-16),(-25,-17,-12),(0,-2,7),29),
):
    assert all(prod(pow(u,e,p) for u,e in zip((w,b,G),R))%p == 1
               for R in (A,B,C))
    N = cross(A,B)
    assert gcd(*N) == delta
    assert abs(sum(a*b for a,b in zip(N,C))) == d0

eta=(omega-pow(omega,-1,p))%p
assert eta*eta%p==p-3
units=(O,x,y)
Ts=[(z+pow(z,-1,p))%p for z in units]
Js=[eta*(z-pow(z,-1,p))%p for z in units]
ww=x*pow(y,-1,p)*pow(O,4,p)%p
bb=pow(x,11,p)*pow(y,-20,p)*pow(O,80,p)%p
bunit=4371684102
def word(R, ws):
    return prod(pow(z,e,p) for z,e in zip(ws,R))%p
def odd(R):
    r,z,t=R
    ee=(9*t+4*(r+20*z),r+11*z,r+20*z)
    def ev(a):
        return prod(pow((3*T-(1 if e>=0 else -1)*a*J)%p,abs(e),p)
                    for T,J,e in zip(Ts,Js,ee))%p
    M=word(R,(w,bunit,G))
    coeff=(ev(eta)-ev(-eta))*pow(2*eta,-1,p)%p
    assert (coeff*2*eta-pow(6,sum(map(abs,ee)),p)*(M-pow(M,-1,p)))%p==0
    return coeff
good=((0,-2,7),(-11,-2,-3))
bad=((-5,-2,5),(-7,8,-4))
assert tuple(word(R,(w,bunit,G)) for R in bad)==(7644379242,2987085023)
assert tuple(word(R,(ww,bb,G)) for R in bad)==(1,1)
assert tuple(map(odd,good))==(0,0)
assert tuple(map(odd,bad))==(1433026601,4553669056)
print("89 primes, short bases, and actual oriented projector mod p passed")
