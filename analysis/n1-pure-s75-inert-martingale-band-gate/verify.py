from fractions import Fraction as Q
from math import factorial, isqrt, lcm

K, E, H = 10**30, 10**18, 180
Z, B = 21*2**69, 2**20

def up(x):
    return -(-x.numerator // x.denominator)

def su(x, s=K):
    k = isqrt(x.numerator*s*s // x.denominator)
    return Q(k + (Q(k*k, s*s) < x), s)

def sl(x):
    return Q(isqrt(x.numerator*K*K // x.denominator), K)

def log0(x):
    u = (x-1)/(x+1)
    v = sum((2*u**(2*j+1)/(2*j+1) for j in range(40)), Q())
    return v, v + 2*u**81/(81*(1-u*u))

l2, u2 = log0(Q(2))

def lg(x):
    x = Q(x)
    i = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2)**i:
        i -= 1
    assert i >= 0
    lo, hi = log0(x/Q(2)**i)
    return Q((K*(lo+i*l2)).__floor__(), K), Q(up(K*(hi+i*u2)), K)

pi = Q(314159, 100000)
assert 16*sum((Q((-1)**i, (2*i+1)*5**(2*i+1)) for i in range(4)),
              Q()) - Q(4,239) > pi

clock = 1
for m in range(1,32):
    clock = lcm(clock, 3**m-1)
    if m >= 13:
        assert lg(clock)[1] < Q(39,100)*m*m

v = Q(891,500)*Q(11,14)
for p in (5,13,17):
    v *= 1-Q(1,p*p)
lb = lg(B)[0]
assert 3**12 < B and lb > 12 and Q(B,B-1) < Q(1000001,1000000)
assert v/(1-Q(6,125)*(1/lb+Q(3,2)/lb**2)) < Q(27,20)
assert (
    (Q(4,3)*Q(1000001,1000000)**2*Q(251,500)*Q(22,7))**2
    * Q(27,20)*Q(39,100)/Q(249,500) < Q(217,100)**2
)

C = Q(693147,10**6)*2**75
aZ,bZ = lg(Z)
aC,bC = lg(C)
assert Q(693147,10**6) < l2 and Z >= 3**31 and aZ > 32
assert C > max(140,2*Z) and Q(27,20)*bZ < 81
assert Q(104,69)*Z+230 < 2**74
assert 2**70 > 10*2**33+320 and 1000*(1+Q(1,2**230)) < 1024

A = 1/(1-Q(291803558458345998,10**24))
beta = A*Q(271772074279126736580-759407019371064967,10**24)
c,w = Q(8,225),Q(347,2000)
G = su(Q(301,500)*bZ,10**6)
t = c*w/G
delta = Q(15,2)*Q(4*11**11,13**13)*(w-beta)**13/A**12/w**2
u0 = (G/c)**2
Dtest = u0/A**3*((A-1)*Q(7,20)+beta*Q(31,100))+delta/t**2
L3,L5 = Q(9,10)*C,Q(3,5)*C

def h(u):
    return max(min(u/4,Q(171573,10**6)),1-1/u)

assert (3-Q(171573,10**6))**2 < 8 and 1+18/w < 128
V = [su(Q(2**i)) for i in range(H)]
H3 = [h(2*v/(L3-3)) for v in V]+[Q(1)]
H5 = [[h(2*3**max(e-1,0)*v/L5) for v in V]+[Q(1)] for e in range(4)]

def phi(g):
    d3 = (Q(100,27)*sum(u*v for u,v in zip(g,H3))/(K*L3)
          + Q(40,9)*sum(g)/(K*L3**2))
    d5 = Q(5,2)*sum(
        sum(u*v for u,v in zip(g,hh))/3**e for e,hh in enumerate(H5)
    )/(K*L5)
    return (su(d3)+su(d5))**2

def shift_add(out,row,j,n,d):
    stop = max(0,H-j)
    for i in range(stop):
        out[i+j] += (row[i]*n+d-1)//d
    out[H] += (sum(row[stop:])*n+d-1)//d

ok = bytearray(b'\1')*(B+1)
ok[:2] = b'\0\0'
for p in range(2,isqrt(B)+1):
    if ok[p]:
        ok[p*p::p] = bytes((B-p*p)//p+1)
row = [K]+[0]*H
for p in range(7,B+1,4):
    if ok[p]:
        shift_add(row,row[:],(((p-1)//2)**2-1).bit_length(),1,p)

d,r = [phi(row)],[Dtest]
a = B
for j in range(41,149):
    b = min(Z,isqrt(2**j))
    if a == b:
        break
    la,_ = lg(a)
    lb,ub = lg(b)
    err = Q(1,840) if a >= 8*10**9 else Q(3,125)
    mass = Q(up(K*(lg(ub/la)[1]/2
                   + err*(Q(3,2)/la**2+Q(1,2)/lb**2+1/la-1/ub))),K)
    assert 0 < mass < 1 and 9*(j-2) >= H
    block = [0]*(H+1)
    for n in range(1,9):
        v = mass**n/factorial(n)
        shift_add(block,row,n*(j-2),v.numerator,v.denominator)
    block[H] += up(2*mass**9/factorial(9)*sum(row))
    d.append(phi(block))
    r.append(min(Dtest,u0*Q(31,100)*Q(217,100)/sl(a*la)))
    row = [u+v for u,v in zip(row,block)]
    a = b
assert a == Z
r.append(Q())
assert all(a >= b for a,b in zip(r,r[1:]))

i,pools,signed = 0,0,Q()
D = [Q()]
for v in d:
    D.append(D[-1]+v)
while i < len(d):
    _,j = max(((r[i]-r[j+1])/(D[j+1]-D[i]),j) for j in range(i,len(d)))
    signed += 2*su((r[i]-r[j+1])*(D[j+1]-D[i]))
    i,pools = j+1,pools+1

f,eps = 1+Q(1,E),Q(1,2**220)
tail = (24*(Q(12,isqrt(isqrt(Z**3)))+Q(168,isqrt(isqrt(isqrt(Z**7))))
            +(6019+10*bZ+37/aZ)/Z)+Q(3936,25*Z))/pi**2
Sy = Q(891,500)*(2*bC+1/(4*aC))
Err = 4/pi**2*((2*Sy-2*aZ+Q(9,4))*Q(50,9)/C+2*Sy*Q(1475,324)/C**2)
raw = (su(tail)+su(Err))**2+(Q(208,3)*(1+2*bC)+512)/C
S = Q(891,500)*(bZ+1/(2*aZ))
Phi = Q(50,9)/C*(Q(3,2)*(S-aZ)+Q(8,5))+Q(325,108)*Z/C**2+Q(775,72)*S/C**2
assert Phi < Q(1,16) and 2*Q(891,500)*(2*aC)-2*bZ+Q(9,4) > 4*Q(891,500)
bare = delta+f*(raw+Phi+3*eps)/t**2+6*f*128*eps/t
ticks = up(E*(bare+f*signed))
assert ticks < 784431391
print(len(d),pools,up(E*bare),up(E*f*signed),ticks,224201585006408+ticks+2)

assert (len(d),pools,up(E*bare),up(E*f*signed),ticks,224201585006408+ticks+2)==(108,96,774412232,9492437,783904668,224202368911078)
