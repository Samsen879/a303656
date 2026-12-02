import sys
from array import array
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path

H, N, S, J = 27225, 2**19, 10**9, 12
prime = bytearray(b"\1")*35802
prime[:2] = b"\0\0"
for p in range(2, isqrt(35801)+1):
    if prime[p]:
        prime[p*p::p] = b"\0"*len(prime[p*p::p])
ps = [p for p in range(2, 35802) if prime[p]]
inert = [p for p in ps if p%4 == 3]
panel = [p for p in ps if p <= 12000 and p%4 == 1]
bits = (2*prod(inert)*prod(panel)).bit_length()
assert (len(inert), len(panel), bits) == (1914, 707, 34215)
assert 2*prod(F(q,q-1) for q in inert) > F(37,5)
assert F(1099,1000)+F(7,10)*bits/H < 2
assert F(7,10)+F(251,1782)+2 < 3

def order(q):
    a = k = q-1
    for p in ps:
        if p*p > a:
            break
        if a%p == 0:
            while a%p == 0:
                a //= p
            while k%p == 0 and pow(3,k//p,q) == 1:
                k //= p
    if a > 1:
        while k%a == 0 and pow(3,k//a,q) == 1:
            k //= a
    return k

weights = [S*(6*q*q+3*q+2)//(6*q**3) for q in panel]
total = sum(weights)
assert total == 863452924
marks = [array("I",[0])*(N-H) for _ in range(J+1)]
for q,w in zip(panel,weights):
    k = order(q)
    for n in range(1,J+1):
        if k%n == 0:
            d = k//n
            for a in range((H//d+1)*d,N+1,d):
                if gcd(a,k) == d:
                    marks[n][a-H-1] += w

best = N*S
for a in range(H+1,N+1):
    allowed = value = 0
    for j in range(1,J+1):
        allowed += marks[j][a-H-1]
        L = total-allowed
        x = L*(2*S+L)
        value += (10*S*x)//((2*S*S+x)*j*(j+1))
    if value < best:
        best,arg = value,a
assert (best,arg) == (2155075942,327600) and best > 2155000000

def excluded(a,j):
    logs = [w for q,w in zip(panel,weights) if order(q)//gcd(a,order(q)) > j]
    return len(logs),sum(logs)

assert [excluded(327600,j) for j in (1,2,4,12)] == [
    (649,274803072),(646,274061339),(632,255331333),(585,221767568)]
assert [excluded(90267,j) for j in (1,2,4,12)] == [
    (706,783419546),(706,783419546),(703,545637690),(694,464077518)]

p,a,b = 67158649,90267,60178
assert p>2**26 and H<a<=N and 10000<b<=N
assert all(p%d for d in range(2,isqrt(p)+1))
assert all(30089%d for d in range(2,isqrt(30089)+1))
for base,k,fs in ((3,a,(3,30089)),(5,b,(2,30089))):
    assert prod(fs)==k and pow(base,k,p)==1
    assert all(pow(base,k//q,p)!=1 for q in fs)
assert lcm(a,b)==180534
assert [order(q)//gcd(a,order(q)) for q in (5,13,17,41)]==[4,1,16,8]

def swap(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b,1)

p = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_L20_hexagon.py"
data = p.read_bytes()
assert sha256(data).hexdigest()==(
    "511b0527fe837310afbe690fe673133316934295e8bdedafb377acc8fc2d6bd9")
s = data.decode()
for old,new in (
    ("503610246420658671","423372148090689461"),
    ("""(1821601498950550,515150477191262,209245445647311,
        102264013607345,56203535334955,33556117128477,
        21320179791996,14221484168950,9837217874479,166429685062)""",
     """(1491240697820312,421159920889068,170974174753790,
        83534669414222,45901298494245,27401606141919,
        17408181819862,11611158217153,8031159464900,135988692061)"""),
    ("500826680021278284","421094749234981929"),
    ("532904971692723412","453173040906427057"),
    ('("87370130660349871","87338012937710840")',
     '("82112039681070223","82079921958431193")'),
):
    s = swap(s,old,new)

offold = "row = (ln(F(a))[1]+3)*(w-w*w/2+w*w*w/3)/d"
offnew = """gm=(ln(F(a))[1]+3)/iroot(a*a,3)
            if a<=2**19:
                gm=max((ln(F(a))[1]+3-F(2155,1000))/iroot(a*a,3),
                       (ln(F(2**19))[1]+3)/iroot(2**38,3))
            row=gm*(w-w*w/2+w*w*w/3)/iroot(h*h,3)"""
gapold = "return (ln(x)[int(upper)]+3)/(lo if upper else hi)"
gapnew = """num=ln(x)[int(upper)]+3
        if x>2**19:
            return num/(lo if upper else hi)
        ml,mh=root(F(2**38),3)
        flat=(ln(F(2**19))[int(upper)]+3)/(ml if upper else mh)
        return max(flat,(num-F(2155,1000))/(lo if upper else hi))"""
step = "s = swap(s,key,patch+key)"
off_patch = "s=swap(s,"+repr(offold)+","+repr(offnew)+")\n"
add = (f"s=swap(s,{gapold!r},{gapnew!r})\n"
       f"patch+={off_patch!r}\n"
       'patch+=\'s=swap(s,"T > A*H**2","T > A*2**38")\\n\'\n')
s = swap(s,step,add+step)
assert sys.argv[3] == "hex"
exec(compile(s,"<cofactor-exclusion replay>","exec"),{"__name__":"audit"})
