from collections import defaultdict
from functools import cache
from itertools import product
from math import gcd, isqrt, prod

M,N,D = 46189,11305,13
b,a = 3**M,3**(2*N)
A,B = (b*b-a)//2,(b*b+a)//2
P = (73,1181,29,5501,53,956353,5301533)
C = (20748,45220,13260,184756,15708,20020,12540)
I = (7,11,19,23,31,101399)
ports = (D,*P[:5])
Q = prod(ports)
p,q = P[-2:]
K = Q*p*q
assert all(all(d%j for j in range(2,isqrt(d)+1)) for d in P+I+(D,))
assert A%13==0 and B%13!=0 and B%8==1
for i,d in enumerate(P,1):
    assert any((i&j).bit_count()%2 and pow(3,c,d)==1
               for j,c in enumerate(C,1))

@cache
def cycl(g,d):
    z = 3**(g*d)-1
    for e in range(1,d):
        if d%e == 0:
            z,r = divmod(z,cycl(g,e))
            assert r == 0
    return z

def vp(a,p):
    e = 0
    while a%p == 0:
        e += 1
        a //= p
    return e

def strip(z,ps):
    return z//prod(p**vp(z,p) for p in ps)

def parts(g,indices,ps):
    out = []
    for d in indices:
        z = cycl(g,d)
        e = tuple(vp(z,p) for p in ps)
        k = g*sum(gcd(j,d)==1 for j in range(1,d+1))
        out.append((k,e,strip(z,ps)%K))
    return out

def states(items,n):
    S = [(0,(0,)*n,1,1)]
    for k,e,z in items:
        S = [r for h,f,x,y in S for r in
             ((h,f,x,y*z%K),(h+k,tuple(a+b for a,b in zip(f,e)),x*z%K,y))]
    return S

def keep(n,d):
    return 10000*n>792*d and 9900*n<4700*d

tiles = [16*k for k in range(1,8722) if 8721%k==0]
right = parts(1,tiles,(2,17,97))
assert len(right)==16
assert tuple(map(sum,zip(*(e for _,e,_ in right))))==(1,2,1)
assert tuple(vp(B,p) for p in (2,17,97,3))==(0,2,1,22610)
assert tuple(vp(A,p) for p in (2,5,7,19,3))==(4,1,1,2,22610)
pow3 = [1]
for h in range(2*N):
    pow3.append(pow3[-1]*3%K)

@cache
def right_menu(e):
    h,t,j = e
    out = []
    for i,k,d in product(range(3),range(2),range(-12,11)):
        a,b = 17**i*97**k,17**(2-i)*97**(1-k)
        n = a*3**max(d,0)
        r = 2**h*17**t*97**j*3**max(-d,0)
        if keep(n,r):
            out.append((d,a,b))
    return out

R = defaultdict(set)
XP,XQ = set(),set()
nr = 0
for k,e,v,t in states(right,3):
    for delta,j,l in right_menu(e):
        h = M+delta-k
        if not 0<=h<=2*N:
            continue
        v0,t0 = v*j*pow3[h]%K,t*l*pow3[2*N-h]%K
        Y = (t0*t0+169*v0*v0)%K
        nr += 1
        R[Y%Q].add((Y%p,Y%q))
        for z in (26,-26):
            XP.add((z-Y)%(13*p))
            XQ.add((z-Y)%(13*q))
assert (nr,len(R),len(XP),len(XQ))==(76364,76356,79836,81517)

def crt(t):
    return sum(z*(Q//d)*pow(Q//d,-1,d) for z,d in zip(t,ports))%Q

keys = {crt((0,*t)) for t in product((26,-26),repeat=5)}
assert len(keys)==32

@cache
def left_menu(e,delta):
    j,k,t,l = e
    rem = 2**j*5**k*7**t*19**l
    out = []
    for h,i,f,g in product((1,3),range(2),range(2),range(3)):
        a = 2**h*5**i*7**f*19**g
        b = 2**(4-h)*5**(1-i)*7**(1-f)*19**(2-g)
        if keep(a*3**max(delta,0),rem*3**max(-delta,0)):
            out.append((a,b))
    return out

def join(g):
    n = 2*(M-N)//g
    left = parts(g,[d for d in range(1,n+1) if n%d==0],(2,5,7,19))
    assert len(left)==32
    assert tuple(map(sum,zip(*(e for _,e,_ in left))))==(5,1,1,2)
    tail = defaultdict(list)
    for k,e,x,y in states(left[16:],4):
        tail[k].append((e,x,y))
    shifts = [d for d in range(-12,11) if (M+d)%g==0]
    count = [0]*6
    for k,e,x,y in states(left[:16],4):
        for delta in shifts:
            for f,z,t in tail.get(M+delta-k,()):
                u0 = x*z%K
                if u0%13:
                    continue
                s0 = y*t*pow3[2*N]%K
                for a,b in left_menu(tuple(c+d for c,d in zip(e,f)),delta):
                    u,s = u0*a%K,s0*b%K
                    X = (s*s+169*u*u)%K
                    lp,lq = X%(13*p) in XP,X%(13*q) in XQ
                    count[0] += 1
                    count[1] += lp
                    count[2] += lq
                    if not (lp or lq):
                        continue
                    prefix = X%Q
                    for key in keys:
                        for yp,yq in R.get((key-prefix)%Q,()):
                            count[3] += 1
                            count[4] += (X+yp)%p in (26,p-26)
                            count[5] += (X+yq)%q in (26,q-26)
    return count

for g,want in ((17,[3150464,118917,16337,1,0,0]),
               (19,[2965544,81994,7887,1,0,0]),
               (9,[1971290,54929,10257,0,0,0])):
    got = join(g)
    assert got==want
    print(g,got)

def blocks(g,ds,ps):
    return prod(strip(cycl(g,d),ps) for d in ds)

def literal(u,v):
    assert A%u==B%v==0
    s,t = A//u,B//v
    x,y = 3*s+2*t-13*(3*u+2*v),-2*s+3*t-13*(-2*u+3*v)
    assert x%26==y%26==0
    x,y = x//26,y//26
    U = b*b+2*(x*x+y*y)
    assert b**4<U*U<=2*b**4+25
    for j,((r,k),(z,w)) in ((4,((x,y),(x+3*u+2*v,y-2*u+3*v))),
                            (2,((x+3*u,y-2*u),(x+2*v,y+3*v)))):
        assert 4*((r*z-k*w)**2+(r*w+k*z)**2)==U*U-3**C[j-1]
    return U

def marked(U):
    hits = []
    for i,p in enumerate(P,1):
        r = [(U*U-pow(3,c,p*p))%(p*p) for c in C]
        if all(r) and all((z%p==0)==bool((i&j).bit_count()%2)
                          for j,z in enumerate(r,1)):
            hits.append(p)
    return tuple(hits)

L,T = (2,5,7,19),(2,17,97)
u = 722*blocks(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672),L)
v = 97*3**951*blocks(1,(432,816,912,2448,5168,139536),T)
U = literal(u,v)
assert (U%2**32,U%3,U%64)==(174009051,2,27) and marked(U)==P[:5]
assert all((U*U-pow(3,c,p))%p for p in I for c in C)

u = 190*blocks(17,(2,3,6,8,9,19,24,36,57,76,152,342,456,684,1026,1368,4104),L)
for m,h,ds,lo,hits in (
    (1649,3236,(16,48,144,304,432,816,2736,139536),2700862779,P[:5]),
    (1,19244,(144,304,816,2736,5168,7344,8208,15504,46512),938788539,
     (73,956353)),
):
    U = literal(u,m*3**h*blocks(1,ds,T))
    assert (U%2**32,U%3,U%64)==(lo,2,59) and marked(U)==hits
print("PASS")
