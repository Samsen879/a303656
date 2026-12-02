from math import gcd
from subprocess import check_output
from pathlib import Path

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E, S)
d, rem = divmod(S, 657*275*g)
assert (g, rem) == (600836544, 0)
assert (5215595*(E//g)) % 9 == 2
PHASE = True

def D(n, x, two, mul, sub):
    a, b = two, x
    for bit in bin(n)[2:]:
        z = sub(mul(a,b), x)
        if bit == "1":
            a, b = z, sub(mul(b,b), two)
        else:
            a, b = sub(mul(a,a), two), z
    return a

def mul(u, v):
    a,b = u
    c,e = v
    return a*c-49284*b*e, a*e+b*c-356*b*e
def sub(u, v):
    return u[0]-v[0], u[1]-v[1]
def norm(u):
    a,b = u
    return a*a-356*a*b+49284*b*b
def pell(n):
    return D(n,38,2,int.__mul__,int.__sub__)
def modD(n, x, M):
    return int(check_output([str(Path(__file__).with_name('mod_dickson'))],input=f'{n:x} {x:x} {M:x}'.encode()),16)

for a in (1,2):
    y = D(5**a,(0,1),(2,0),mul,sub)
    z = D(11,(-356,-1),(2,0),mul,sub)
    b,c = mul(y,z)
    s,t = sub(mul(y,y),sub((4,0),mul(z,z)))
    if PHASE:
        rows = []
        for i,l,h in ((1,2,6040),(2,4,12080),(4,1,3020)):
            r = pell(1152*l)
            rows.append((i,norm((r*r-b*r+s,t-c*r)),24178*l,h))
    else:
        r = pell(1152)
        rows = [("sum",norm((b-r,c)),12089,1510),
                ("product",norm((s-r,t)),12089,1510)]
    for label,M,bits,h in rows:
        assert M.bit_length() == bits and 257**h <= M+1 < 257**(h+1)
        u = modD(15*g*d,38,M)
        assert gcd(u-1,M) == gcd(modD(257**h,u,M)-1,M) == 1
        print(a,label,bits,h)
