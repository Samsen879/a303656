from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, lcm

X, Q, b = 2**20, 216*65*7, 59
ns = list(range(b+216*((X-b)//216+1),2*X+1,216))
J = len(ns)
idx = {n:i for i,n in enumerate(ns)}

def powers(p):
    x = 1
    while x < 2*X:
        yield x
        x *= p

tags = [x+y for x in powers(3) for y in powers(5) if x+y<=2*X]
assert (J,len(tags),len(set(tags)),tags.count(28)) == (4854,137,136,2)
norm = bytearray(2*X+1)
for x in range(isqrt(2*X)+1):
    for y in range(isqrt(2*X-x*x)+1):
        norm[x*x+y*y] = 1

def strip(u,p):
    k = 0
    while u%(p*p)==0:
        assert norm[u]==norm[u//(p*p)]
        u //= p*p
        k += 1
    assert u%p
    return u,k

raw = defaultdict(lambda:[0]*J)
for t,n in enumerate(ns):
    for s in tags:
        u = n-s
        if u>0 and norm[u]:
            v,i = strip(u,3)
            _,j = strip(v,7)
            raw[i,j][t] += 1

def project(v,q):
    count,total = Counter(n%q for n in ns),defaultdict(int)
    for n,w in zip(ns,v):
        total[n%q] += w
    return [F(total[n%q],count[n%q]) for n in ns]

def sub(x,y):
    return [a-b for a,b in zip(x,y)]

def dot(x,y):
    return F(sum(a*b for a,b in zip(x,y)),J)

def sq(x):
    return dot(x,x)

def resid(v):
    return sub(v,project(v,Q))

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
    err = F(0)
    for a,points in fibers.items():
        assert (b-a)%g==0
        m0 = (b-a)//g * pow(D//g,-1,step) % step
        lo,hi = (X-a)//D,(2*X-a)//D
        ms = list(range(lo+1+(m0-lo-1)%step,hi+1,step))
        assert [a+D*m for m in ms]==points
        count,total = Counter(),defaultdict(int)
        for m,n in zip(ms,points):
            t = idx[n]
            us = [m-w for w in shifts[a] if m>w]
            v[t] = sum(norm[u] for u in us)
            shell[t] = sum(norm[u] for u in us if gcd(u,21)==1)
            count[m%fmod] += 1
            total[m%fmod] += v[t]
        error = F(0)
        for m,n in zip(ms,points):
            t,z = idx[n],m%fmod
            fine[t] = F(total[z],count[z])
            error += (v[t]-fine[t])**2
        err += F(len(ms),J)*error/len(ms)
    assert fine==project(v,lcm(Q,D))
    assert sq(resid(v))==sq(sub(fine,project(v,Q)))+err
    return v,shell

I,K = max(i for i,j in raw)+2,max(j for i,j in raw)+2
tails = {}
for i in range(I):
    for j in range(K):
        v,h = scaled(9**i*49**j)
        assert h==raw[i,j]
        keep = [w for (k,l),w in raw.items() if k>=i and l>=j]
        assert v==[sum(w[t] for w in keep) for t in range(J)]
        tails[i,j] = v
table = [[sum(tails[i,j]) for j in range(K)] for i in range(I)]
assert [row[1] for row in table]==[2678,592,117,17,4,0,0]
print("tail sums",table)
assert sq(tails[2,1])==F(39,1618)
assert sq(resid(tails[2,1]))==F(2879,133485)
assert dot(resid(raw[2,0]),resid(raw[2,1]))==F(293,17798)
stop = [sum(raw[i,0][t] for i in range(2)) for t in range(J)]
rest = [x+y-z for x,y,z in zip(tails[2,0],tails[0,1],tails[2,1])]
assert [x+y for x,y in zip(stop,rest)]==tails[0,0]

# Independent pair expansion on the actual Q-fibers at depth (1,1).
D = 9*49
sizes = Counter(n%Q for n in ns)
cols = []
for s in tags:
    mask,marks = 0,Counter()
    for k,n in enumerate(ns):
        u = n-s
        if u>0 and u%D==0 and norm[u//D]:
            mask |= 1<<k
            marks[n%Q] += 1
    if mask:
        cols.append((s,mask,marks))
pair,centered = [0,0],[F(0),F(0)]
for s,m,u in cols:
    for t,n,v in cols:
        e = int(s!=t)
        hits = (m&n).bit_count()
        pair[e] += hits
        centered[e] += hits-sum(F(k*v[a],sizes[a]) for a,k in u.items())
assert pair==[592,90] and centered==[F(5669,11),F(-959,55)]
assert F(sum(pair),J)==sq(tails[1,1])
assert sum(centered)/J==sq(resid(tails[1,1]))
print("same-value and distinct-value pairs",pair,centered)

for p in (3,7,11,19):
    def bad(u):
        return u%p==0 and u%(p*p)!=0
    for h,want in ((1,2*(p-1)),(p,p),(p*p,p-1)):
        assert sum(bad(u) or bad(u+h) for u in range(p*p))==want

def collision(i,j):
    A,B = 9**i,49**j
    P,R = 6*B//7,2*A//3
    h3,h7,h37 = Counter(),Counter(),Counter()
    for d in range(lcm(P,R)):
        a,b = pow(5,d,A),pow(5,d,B)
        for c in range(P):
            z = (pow(3,c,B)+b)%B
            h3[a] += 1
            h7[z] += 1
            h37[a,z] += 1
    N = P*lcm(P,R)
    out = tuple(F(sum(v*v for v in h.values()),N*N)
                for h in (h3,h7,h37))
    assert out==(F(1,R),F(31,36*P),F(1,R*P))
    return out

print("collisions",collision(1,1),collision(2,1))
s = 3**4+5**17
native = []
for i,j,u in ((2,1,5),(3,2,5),(2,1,69),(2,1,77)):
    w = 9**i*49**j*u
    hit = int(any(y*y==w-x*x for x in range(isqrt(w)+1)
                  for y in [isqrt(w-x*x)]))
    assert s<s+w<=2*s and (s+w)%216==11
    native.append((s+w,hit))
assert [v for n,v in native]==[1,1,0,0]
print("original slice",native)
