from array import array
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, lcm

X,Q,b = 2**20,216*65*7,59
ns = list(range(b+216*((X-b)//216+1),2*X+1,216))
J = len(ns)
idx = {n:i for i,n in enumerate(ns)}

def powers(p):
    a = 1
    while a < 2*X:
        yield a
        a *= p

tags = [a+c for a in powers(3) for c in powers(5) if a+c<=2*X]
assert (J,len(tags),len(set(tags)),tags.count(28)) == (4854,137,136,2)
r = array('I',[0])*(2*X+1)
for x in range(isqrt(2*X)+1):
    for y in range(isqrt(2*X-x*x)+1):
        r[x*x+y*y] += (1+(x>0))*(1+(y>0))

def strip(u,p):
    k = 0
    while u%(p*p)==0:
        assert r[u]==r[u//(p*p)]
        u //= p*p
        k += 1
    assert u%p
    return u,k

raw = defaultdict(lambda:[0]*J)
for l,n in enumerate(ns):
    for s in tags:
        u = n-s
        if u>0 and r[u]:
            v,i = strip(u,3)
            _,j = strip(v,7)
            raw[i,j][l] += r[u]

def project(v,q):
    sizes,sums = Counter(n%q for n in ns),defaultdict(int)
    for n,w in zip(ns,v):
        sums[n%q] += w
    return [F(sums[n%q],sizes[n%q]) for n in ns]

def sub(x,y):
    return [a-b for a,b in zip(x,y)]

def dot(x,y):
    return F(sum(a*b for a,b in zip(x,y)),J)

def square(x):
    return dot(x,x)

def scaled(D):
    shifts,fibers = defaultdict(list),defaultdict(list)
    for s in tags:
        shifts[s%D].append(s//D)
    for n in ns:
        fibers[n%D].append(n)
    g = gcd(216,D)
    step = 216//g
    fmod = Q//gcd(Q,D)
    v,shell,fine = [0]*J,[0]*J,[0]*J
    residual = F(0)
    for a,points in fibers.items():
        assert (b-a)%g==0
        m0 = (b-a)//g * pow(D//g,-1,step) % step
        lo,hi = (X-a)//D,(2*X-a)//D
        ms = list(range(lo+1+(m0-lo-1)%step,hi+1,step))
        assert [a+D*m for m in ms]==points
        counts,sums = Counter(),defaultdict(int)
        for m,n in zip(ms,points):
            i = idx[n]
            us = [m-t for t in shifts[a] if m>t]
            v[i] = sum(r[u] for u in us)
            shell[i] = sum(r[u] for u in us if gcd(u,21)==1)
            counts[m%fmod] += 1
            sums[m%fmod] += v[i]
        errors = []
        for m,n in zip(ms,points):
            i,z = idx[n],m%fmod
            fine[i] = F(sums[z],counts[z])
            errors.append(v[i]-fine[i])
        residual += F(len(ms),J)*F(sum(e*e for e in errors),len(ms))
    assert fine==project(v,lcm(Q,D))
    coarse = project(v,Q)
    assert square(sub(v,coarse))==square(sub(fine,coarse))+residual
    return v,shell

I,H = max(i for i,j in raw)+2,max(j for i,j in raw)+2
tails = {}
for i in range(I):
    for j in range(H):
        v,shell = scaled(9**i*49**j)
        assert shell==raw[i,j]
        keep = [w for (k,l),w in raw.items() if k>=i and l>=j]
        assert v==[sum(w[t] for w in keep) for t in range(J)]
        tails[i,j] = v

def resid(w):
    return sub(w,project(w,Q))

table = [[sum(tails[i,j]) for j in range(H)] for i in range(I)]
assert [row[1] for row in table]==[35252,7052,1220,132,32,0,0]
print("tail sums, i rows and j columns",table)
a = square(tails[2,1])
z = square(resid(tails[2,1]))
cross = dot(resid(raw[2,0]),resid(raw[2,1]))
assert (a,z,cross)==(F(7576,2427),F(124788,44495),F(96016,44495))
print("joint tail (2,1) raw, projected, shell cross",a,z,cross)
stop = [sum(raw[i,0][t] for i in range(2)) for t in range(J)]
rest = [a+b-c for a,b,c in zip(tails[2,0],tails[0,1],tails[2,1])]
assert [a+b for a,b in zip(stop,rest)]==tails[0,0]

def period_check(i,j):
    A,B = 9**i,49**j
    P,R = 6*B//7,2*A//3
    assert len({pow(3,c,B) for c in range(P)})==P
    assert len({pow(5,d,B) for d in range(P)})==P
    assert len({pow(5,d,A) for d in range(R)})==R
    h3,h7,h37 = Counter(),Counter(),Counter()
    cs = [pow(3,c,B) for c in range(P)]
    for d in range(lcm(P,R)):
        a,a7 = pow(5,d,A),pow(5,d,B)
        for c in cs:
            z = (c+a7)%B
            h3[a] += 1
            h7[z] += 1
            h37[a,z] += 1
    total = P*lcm(P,R)
    probs = tuple(F(sum(v*v for v in h.values()),total**2)
                  for h in (h3,h7,h37))
    assert probs==(F(1,R),F(31,36*P),F(1,R*P))
    return probs

print("collision (3,7,joint)",period_check(1,1),period_check(2,1))

def direct(u):
    return sum((1+(x>0))*(1+(y>0))
               for x in range(isqrt(u)+1)
               for y in [isqrt(u-x*x)] if y*y==u-x*x)

s = 3**4+5**17
cases = [(2,1,5),(3,2,5),(2,1,69),(2,1,77)]
native = [(s+9**i*49**j*u,direct(9**i*49**j*u)) for i,j,u in cases]
assert all(s<n<=2*s and n%216==11 for n,w in native)
assert [w for n,w in native]==[8,8,0,0]
print("literal original slice",native)
