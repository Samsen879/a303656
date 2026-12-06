from collections import Counter
from fractions import Fraction as F
from itertools import product

P = (7,19,31,11,71)
phases = list(product(range(2),range(18)))
left_targets = list(product(range(7),range(19)))
right_targets = list(product(range(31),range(11),range(71)))

def label(phi,u,v,p):
    c,d = phi
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

def prepare(phi):
    g7 = {label(phi,r,0,7):r for r in range(3)}
    g19 = {label(phi,u,0,19):u%3 for u in range(9)}
    g31 = {label(phi,u,0,31):(u%3,u%5) for u in range(15)}
    g11 = [{label(phi,i,v,11):v for v in range(5)} for i in range(5)]
    g71 = [{label(phi,u,v,71):v for v in range(5)} for u in range(35)]
    assert (len(g7),len(g19),len(g31))==(3,9,15)
    assert all(len(g)==5 for g in g11+g71)
    left = [tuple(0 if g7.get(a,-1)==r else 3-int(g19.get(b,-1)==r)
                  for r in range(3)) for a,b in left_targets]
    assert len(set(left))==13
    right = []
    for b,c in product(range(11),range(71)):
        d = [g11[i].get(b,-1) for i in range(5)]
        cells = [5-len({d[u%5],g71[u].get(c,-1)}-{-1}) for u in range(35)]
        cols = tuple(tuple(cells[i+5*((j-i)*3%7)] for j in range(7))
                     for i in range(5))
        right.append((tuple(map(sum,zip(*cols))),cols))

    def packet(a,b,c):
        sums,cols = right[71*b+c]
        r,i = g31.get(a,(-1,0))
        return sums,r,cols[i] if r>=0 else ()

    return left,packet

def score(packet):
    b,r,col = packet
    return tuple(sum(b)-(sum(col) if i==r else 0) for i in range(3))

def vector(a,packet):
    b,r,col = packet
    return tuple(a[h%3]*(b[h%7]-(col[h%7] if h%3==r else 0))
                 for h in range(21))

def eligible(r):
    return [i for i,(c,d) in enumerate(phases)
            if (1,2,2,0,1,2,0,0)[(r-3**c-5**d)%8]
            and ((r-5**d)%3 or (r-5**d)%27 in (9,18))]

A = [prepare(phi) for phi in phases]
ids = eligible(11)
classes = Counter(tuple(score(p(*t)) for _,p in A) for t in right_targets)
local = Counter()
for key,count in classes.items():
    local[tuple(key[i] for i in ids)] += count
assert (len(classes),len(local),sum(local.values()))==(7552,3186,24211)
print("right score classes:",len(classes),len(local))

def local_key(t):
    return tuple(score(A[i][1](*t)) for i in ids)

key = local_key((3,3,3))
target_class = [t for t in right_targets if local_key(t)==key]
hist = {i:Counter(A[i][1](*t) for t in target_class) for i in ids}
direct = grouped = 0
for j in range(len(left_targets)):
    k,neg = max((sum(a*b for a,b in zip(A[i][0][j],s)),-i)
                for i,s in zip(ids,key))
    i = -neg
    grouped += sum(w*sum(x*x for x in vector(A[i][0][j],p))
                   for p,w in hist[i].items())
    for t in target_class:
        rows = [(i,vector(A[i][0][j],A[i][1](*t))) for i in ids]
        w,h = max(rows,key=lambda row:(sum(row[1]),-row[0]))
        assert (w,sum(h))==(i,k)
        direct += sum(x*x for x in h)
assert (len(target_class),direct,grouped)==(6,72250758,72250758)
print("grouped control:",len(target_class),grouped)

def select(n):
    assert n%216==11
    t = tuple(n%p for p in P)
    j = left_targets.index(t[:2])
    out = []
    for i in ids:
        phi = phases[i]
        h = vector(A[i][0][j],A[i][1](*t[2:]))
        raw = Counter(u%21 for u,v in product(range(315),range(5))
                      if all(label(phi,u,v,p)!=z for p,z in zip(P,t)))
        assert h==tuple(raw[r] for r in range(21))
        out.append((sum(h),-i,h))
    k,i,h = max(out)
    return phases[-i],k,h

phi,k,t = select(566731091)
assert (phi,k)==((0,5),1341)
for n,want in ((507953603,86301),(449176115,86337)):
    x,m,h = select(n)
    assert (x,m,sum(z*z for z in h))==(phi,k,want)
    print("same phase and mass:",n,x,m,want)

def top(values,cap,mass):
    values = sorted(values,reverse=True)
    q,r = divmod(mass,cap)
    return cap*sum(values[:q])+(r*values[q] if r else 0)

def orbit(p,A,b):
    s = pow(5,18*21,p)
    d = next(u for u in range(A) if pow(9,u,p)==s)
    assert d%21==0 and s!=1 and pow(s,5,p)==1
    rep = [tuple(label(phi,u,5*j,p) for j in range(7)) for u in range(A)]
    H = [Counter() for _ in range(21)]
    for u,row in enumerate(rep):
        for v in range(5):
            H[u%21].update(x*pow(s,v,p)%p for x in row)
    m = 5*A//21
    den = 49*m*(p-1)**2
    def scores(row):
        return tuple(p*sum(h[x] for x in row)-49*m for h in H)
    R = [scores(row) for row in rep]
    full = []
    for u,v in product(range(A),range(5)):
        row = tuple(label(phi,u,v+5*j,p) for j in range(7))
        z = scores(row)
        assert z==R[(u-v*d)%A]
        full.append(z)
    def value(rows,ids,cap,size):
        dots = [sum(a*b for a,b in zip(row,t)) for row in rows]
        out = F(0)
        for h in range(21):
            g = [a for a,i in zip(dots,ids) if i==h]
            assert len(g)==size
            out += 2*top(g,cap,t[h])-F(t[h]*sum(g),size)
        return out/(den*k*k)
    old = value(full,[u%21 for u in range(A) for v in range(5)],b,m)
    new = value(R,[u%21 for u in range(A)],5*b,m//5)
    assert old==new
    print("orbit rows, shift, linear ceil /1e12:",
          p,5*A,A,d,(10**12*new.numerator+new.denominator-1)//new.denominator)

orbit(211,105,3)
orbit(631,315,1)
rect = sum(s*sum(label(phi,u,5*j,631)==2 for j in range(7))
           for u,s in ((0,1),(105,-1),(63,-1),(168,1)))
assert rect==1
print("631 rectangle:",F(rect,7))
