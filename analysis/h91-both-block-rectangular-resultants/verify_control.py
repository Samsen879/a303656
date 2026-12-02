from hashlib import sha256
from math import gcd

E=41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S=13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E,S)
d, rem = divmod(S,657*275*g)
assert (g,rem,gcd(d,330)) == (600836544,0,1)

def D(n,t,two,mul,sub):
    a,b = two,t
    for bit in bin(n)[2:]:
        mid = sub(mul(a,b),t)
        a,b = (mid,sub(mul(b,b),two)) if bit=='1' else (sub(mul(a,a),two),mid)
    return a

def mul(u,v):
    a,b = u
    c,e = v
    return a*c-49284*b*e, a*e+b*c-356*b*e

def sub(u,v):
    return u[0]-v[0], u[1]-v[1]

X = (-D(576,38,2,int.__mul__,int.__sub__),0)
controller = 1
for j in range(3):
    for k in range(3):
        Y = D(25*j,(0,1),(2,0),mul,sub)
        Z = D(11*k,(-356,-1),(2,0),mul,sub)
        s,t = mul(mul(X,Y),Z)
        for u in (X,Y,Z):
            a,b = mul(u,u)
            s,t = s-a,t-b
        a,b = -s-4,-t
        n = abs(a*a-356*a*b+49284*b*b)
        residue = D(15*g*d,38,2,lambda u,v:u*v%n,lambda u,v:(u-v)%n)
        assert gcd(n,residue-1) == 1
        controller *= n**(2 << ((j>0)+(k>0)))

assert controller.bit_length() == 604447
assert sha256(hex(controller)[2:].encode()).hexdigest() == \
    "a74827e52081b64471b9ca69f7b9d7619e7a79be6219213b40f7c49682f0eeac"
print('PASS both-block 25-word rectangle controller, 604447 bits')
