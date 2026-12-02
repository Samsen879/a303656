from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm, prod

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499, 2496966)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def mul(a,b,p):
    x,y = a
    z,w = b
    return (x*z+250*y*w)%p,(x*w+y*z)%p

def power(b,n,p):
    a = (1,0)
    while n:
        if n&1:
            a = mul(a,b,p)
        b = mul(b,b,p)
        n //= 2
    return a

def pell(n,p):
    return power(BASE,n,p)

def primes(n):
    f = bytearray(b"\1")*(n+1)
    f[:2] = b"\0\0"
    for p in range(2,isqrt(n)+1):
        if f[p]:
            f[p*p::p] = b"\0"*((n-p*p)//p+1)
    return [p for p in range(2,n+1) if f[p]]

def isprime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def leg(x,p):
    r = pow(x%p,(p-1)//2,p)
    return -1 if r == p-1 else r

ps = primes(578693)

def prime_factors(n):
    for p in ps:
        if p*p>n:
            break
        if n%p == 0:
            yield p
            while n%p == 0:
                n //= p
    if n>1:
        yield n

def order(b,p):
    n = p-leg(10,p)
    assert power(b,n,p) == (1,0)
    for f in prime_factors(n):
        while n%f == 0 and power(b,n//f,p) == (1,0):
            n //= f
    return n

def sqrtmod(a,p):
    a %= p
    if not a:
        return 0
    if leg(a,p) != 1:
        return None
    s,t = 0,p-1
    while t%2 == 0:
        s,t = s+1,t//2
    z = 2
    while leg(z,p) != -1:
        z += 1
    c,x,b = pow(z,t,p),pow(a,(t+1)//2,p),pow(a,t,p)
    while b != 1:
        i,u = 0,b
        while u != 1:
            i,u = i+1,u*u%p
        g = pow(c,1<<(s-i-1),p)
        x,c = x*g%p,g*g%p
        b,s = b*c%p,i
    return x

def active(p):
    r = sqrtmod(-11,p)
    if r is None:
        return False
    roots = []
    for tau in (-178+40*r,-178-40*r):
        u = tau*pow(2,-1,p)%p
        v = sqrtmod((u*u-1)*pow(250,-1,p),p)
        if v is not None:
            roots.extend([(u,v),(u,-v)])
    if not roots:
        return False
    n = order(pell(2*S,p),p)
    a,b = pell(2*E,p)
    return any(power(mul((a,-b),r0,p),n,p) == (1,0) for r0 in roots)

d0 = gcd(E,S)
assert d0 == 600836544 and pell(E,5)[1] == 3 and pell(S,5) == (1,0)
J = sorted(2**a*3**b*prod(p**v for p,v in zip((7,11,19,23,31),bits))
           for a in range(7) for b in range(3)
           for bits in product((0,1),repeat=5))
assert len(J) == 672 and J[-1] == d0



assert len(J)==672 and J[-1]==d0
def valuation(j,p):
 d=1
 while pell(j,p*d)[1]==0:d*=p
 return d
DS=[valuation(j,2)*valuation(j,5) for j in J]
I={j:i for i,j in enumerate(J)}
def Udiff(x,k,p,plus):
 a,b=1,(2*x)%p
 for _ in range(1,k):a,b=b,(2*x*b-a)%p
 return b+a if plus else b-a
# Original 672 columns, both factors for q=3,7,11,19,23,31.
COLUMNS=[(q,I[j],plus) for q in (3,7,11,19,23,31) for plus in (0,1) for j in J if d0%(q*j)==0]
BITS=672+len(COLUMNS)
def row(p):
 pts=[]; v=0
 for i,j in enumerate(J):
  x,z=pell(j,p*DS[i])
  pts.append(x%p)
  assert z%DS[i]==0
  s=leg(z//DS[i],p);assert s in (-1,1)
  v|=(s==-1)<<i
 for i,(q,j,plus) in enumerate(COLUMNS,672):
  s=leg(Udiff(pts[j],(q-1)//2,p,plus),p);assert s in (-1,1)
  v|=(s==-1)<<i
 return v
def push(b,v,r):
 while v:
  i=v.bit_length()-1
  if i not in b:b[i]=(v,r);return True
  w,s=b[i];v^=w;r^=s
 return not r
def mask(b):
 x=0
 for i,(v,r) in sorted(b.items()):
  if (x&v).bit_count()%2!=r:x|=1<<i
 return x
MASK=int('353354ff5b6e579d2eb551cb713971107eda9c8f5238e181e26a017b25aa8a0aceef69f6069c3795a9c90502800410040001000110081000401010040080000080000000108400000001000000000000000000005be0845158cc305230076501549141308610c2148518110841122010001100111100011004000000000021840810210420100020004200000000000000004000000000040000000000000000000000000000000040920c608214c4d0408904a08040401000000200010410002008000400001000000000000000000000008080080040000000000000200000000000000000000000000000000000000000000000000000000000007890b11a892040020020100100000080000000000000000000000000000000000000000000000000000020000010000000000000000000000000000000000000000000000000000000000000000000000000000056e2a20000040100008000000000000000000000000000000000000000000000000000000000000000002200000000000000000000000000000000000000000000000000000000000000000000000000000000004201000800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000c00008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000',16)
assert BITS==4928 and MASK.bit_length()<=BITS
a=[p for p in ps if p%4==1 and p!=5 and active(p)]
assert len(a)==768 and a[-2:]==[578581,578693]
b={};v=row(5)
assert (v&MASK).bit_count()%2==1 and push(b,v,1)
for p in a[:-1]:
 v=row(p)
 assert (v&MASK).bit_count()%2==0 and push(b,v,0)
assert len(b)==767
v=row(a[-1]);assert (v&MASK).bit_count()%2==1 and not push(b,v,0)
print("verified 767 active through 578692, rank 767 with p=5; family contradiction 578693; mask columns",MASK.bit_count())
