from fractions import Fraction as F
from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499, 2496966)
Q = (95441, 126457)

def W(z):
    return 100*z**4+36*z*z+5

def target(z):
    return 5*W(z)-25

def mul(a,b,m):
    x,y = a
    z,w = b
    return (x*z+250*y*w)%m,(x*w+y*z)%m

def pell(n,m):
    a,b = (1,0),BASE
    while n:
        if n&1:
            a = mul(a,b,m)
        b = mul(b,b,m)
        n //= 2
    return a

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def bit(x,p):
    x = pow(x%p,(p-1)//2,p)
    assert x in (1,p-1)
    return int(x == p-1)

def char_row(j,i,a=0,m=1):
    # i=1 uses Z_j, i=0 uses U_j.
    e,step = E+S*a,S*m
    assert e%j == step%j == 0
    if not i:
        assert (e//j)%2 == 1 and (step//j)%2 == 0
    den = 1
    for p in ((2,5) if i else (2,3,5,11,23)):
        pp = p
        while pell(j,pp)[i] == 0:
            den *= p
            pp *= p

    def read(q):
        x,r = divmod(pell(j,den*q)[i],den)
        assert not r
        return x

    if i:
        rhs = bit(read(5),5)
    else:
        u = read(4*3*11*23)
        rhs = sum(bit(u,p)+(u%4 == 3) for p in (3,11,23))%2
    return tuple(bit(read(q),q) for q in Q),rhs,den

r2 = char_row(2,1)
r21 = char_row(21,1)
r64 = char_row(64,0,0,2)
assert r2 == ((0,1),1,4)
assert r21 == ((1,0),1,2)
assert r64 == ((1,1),1,1)
assert char_row(128,0,1,4) == ((1,0),1,1)

def roots(q):
    n = 1193
    assert prime(q) and prime(n)
    step = pell(2*S,q)
    assert step != (1,0) and pell(2*S*n,q) == (1,0)
    u = pell(2*E,q)
    out = []
    for t in range(n):
        tau = 2*u[0]
        if (tau*tau+356*tau+49284)%q == 0:
            out.append(t)
        u = mul(u,step,q)
    return n,out

A0,A1 = map(roots,Q)
assert (A0,A1) == ((1193,[457,561]),(1193,[1136]))

def merge(a,m,b,n):
    g = gcd(m,n)
    if (b-a)%g:
        return None
    k = (b-a)//g*pow(m//g,-1,n//g)%(n//g)
    l = m*(n//g)
    return (a+m*k)%l,l

def joint(cols,labels,b,phase=(0,1)):
    def visit(i,v,basis,state):
        if v == b:
            return state
        if i == len(cols):
            return None
        ans = visit(i+1,v,basis,state)
        if ans is not None:
            return ans

        u = cols[i]
        while u and u.bit_length() in basis:
            u ^= basis[u.bit_length()]
        if u:
            ext = dict(basis)
            ext[u.bit_length()] = u
            n,rs = labels[i]
            for r in rs:
                state1 = merge(*state,r,n)
                if state1 is not None:
                    ans = visit(i+1,v^cols[i],ext,state1)
                    if ans is not None:
                        return ans
        return None
    return visit(0,0,{},phase)

assert 2^1 == 3
assert joint([2,1],[A0,A1],3) is None
assert joint([2,1],[A0,(1193,[457,561,1136])],3) == (457,1193)
assert [sum(row[0][i] for row in (r2,r21,r64))%2 for i in range(2)] == [0,0]
assert sum(row[1] for row in (r2,r21,r64))%2 == 1

for q,t,z,v in [(95441,457,1216052983,74681),
                (126457,1136,14668478797,53143)]:
    assert pell(E+S*t,q*q)[1] == z
    assert W(z)%(q*q) == v*q
    z = pell(E+S*t,4259**2)[1]
    assert (2*target(z)+73)%4259**2 == 4259*4017

negative = [
    (1,32,2467,144,3041811),(1,34,563,2,158203),(1,36,443,106,97903),
    (1,37,2143,160,4594592),(1,40,463,16,214832),(1,41,283,2,13301),
    (2,1,487,216,237656),(2,5,307,72,46971),(2,9,163,18,13203),
    (2,13,331,96,109892),(2,17,479,102,114481),(2,25,151,6,2265),
    (2,29,643,12,206403),(2,37,227,23,25651),(2,41,467,74,108811),
    (2,45,787,33,309291),(2,49,1051,276,1105652),(2,53,751,6,56325),
    (2,61,431,8,18533),(2,65,359,36,64261),(2,73,4259,40,1209556),
    (2,81,347,20,60031),(2,85,211,28,44732),(2,89,587,35,171991),
]
for c,d,p,r,n in negative:
    assert prime(p) and p%4 == 3
    assert (E//2-r)%n == 0 and (S//2)%n == 0
    assert pell(n,p*p) == (1,0)
    a,b = pell(r,p*p)
    v = (c*target(2*a*b)+d)%(p*p)
    assert v%p == 0 and v

small = (3,7,11,19,23,31)
for p in small:
    assert pell(E//2,p*p) == pell(S//2,p*p) == (1,0)
forms = {(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,d) for d in range(-31,90,4)}

def val(d,p):
    k = 0
    while d%p == 0:
        d //= p
        k += 1
    return k

for c,d in forms-{(c,d) for c,d,*_ in negative}:
    k = val(d,2)
    assert (d//2**k%4 == 3 and k+2<=6) or any(
        val(d,p)%2 and val(d,p)<4 for p in small)
assert len(forms) == 47 and E%4 == S%4 == 0
assert BASE[0]%25 == 24 and BASE[1]%2 == 0

# After clearing denominators, the nine identities have degree at most 16.
for i in range(17):
    h = 1-250*i*i
    w,y = F(2*i,h),F(1+250*i*i,h)
    z = 2*y*w
    u,v = -60*w*w+(9+16*y)/25,80*w*w+(-12+12*y)/25
    c,d = 200*w*w+2,-100*w*w+3
    points = {
        0:(20*z*z-6*z,10*z*z+12*z),5:(20*z*z-4*z+2,10*z*z+8*z+1),
        17:(20*z*z+4,10*z*z+1),18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),29:(20*z*z+2,10*z*z+5),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        13:(u*c-v*d,u*d+v*c),
    }
    assert all(a*a+b*b == target(z)+j for j,(a,b) in points.items())

print("Phase-row replay passed")
