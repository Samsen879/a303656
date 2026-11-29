from fractions import Fraction as F
from math import gcd, prod

g = 1512
G = g*19*31*11
b8 = (1,2,2,0,1,2,0,0)
b27 = tuple(1 if x==0 else 4 if (x%3 or x%9==0) else 0
            for x in range(27))
b7 = (1,8,8,8,8,8,8)
states = [(c,d,(pow(3,c+6,g)+pow(5,d,g))%g)
          for c in range(6) for d in range(18)]
N = len(states)*21*57*8525

def cyc(a,q):
    seen = {}
    x = 1%q
    while x not in seen:
        seen[x] = len(seen)
        x = x*a%q
    return list(seen)[seen[x]:]

assert (len(cyc(3,g)),len(cyc(5,g))) == (6,18)
assert (len(cyc(3,G)),len(cyc(5,G))) == (90,90)
assert [len(cyc(3,p)) for p in (19,31,11)] == [18,30,5]
assert [len(cyc(5,p)) for p in (19,31,11)] == [9,3,5]

def bn(x):
    return b8[x%8]*b27[x%27]*b7[x%7]

C = []
for c in range(6):
    a = {pow(3,c+6*j,19) for j in range(3)}
    assert len(a) == 3
    for d in range(9):
        C.append([60-19*int((y-pow(5,d,19))%19 in a)
                  for y in range(19)])
assert all(sum(x)==19*57 for x in C)

H = set(cyc(5,11))
assert H == set(cyc(3,11)) and len(H) == 5
h11 = [300-11*sum((y-u)%11 in H for u in H) for y in range(11)]
assert sorted(h11) == [267]*5+[278]*5+[300]
l11 = [[60-11*int((y-pow(3,c,11))%11 in H) for y in range(11)]
       for c in range(30)]
log31 = {pow(3,c,31):c for c in range(30)}
hits = []
for z in range(31):
    row = []
    for t in range(3):
        a = (z-pow(5,t,31))%31
        if a:
            c = log31[a]
            row.append((3*(c%6)+t,c))
    hits.append(row)

D = [[32*h11[y]-31*sum(l11[c][y] for i,c in hits[z] if i==j)
      for z in range(31) for y in range(11)] for j in range(18)]
assert all(sum(v)==341*8525 for v in D)
idx = [(9*c+d%9,3*c+d%3,s) for c,d,s in states]

best = 10**40
checked_pairs = checked_targets = 0
witness = None
for x in range(g):
    active = [(i,j,bn(x-s)) for i,j,s in idx if bn(x-s)]
    for a in range(19):
        W = [0]*18
        for i,j,b in active:
            W[j] += b*C[i][a]
        S = sum(W)
        if 32*267*S-31*60*sum(max(W[t::3]) for t in range(3)) >= best:
            continue
        checked_pairs += 1
        for z,sel in enumerate(hits):
            if 32*267*S-31*60*sum(W[i] for i,c in sel) >= best:
                continue
            for y in range(11):
                value = 32*h11[y]*S-31*sum(W[i]*l11[c][y] for i,c in sel)
                checked_targets += 1
                if value < best:
                    best = value
                    witness = (x,a,y,z)

crt = sum(r*(G//m)*pow(G//m,-1,m)
          for r,m in zip(witness,(g,19,11,31)))%G
literal = sum(bn(crt-u-v)*prod(1 if (crt-u-v)%p==0 else p+1
              for p in (19,11,31)) for u in cyc(3,G) for v in cyc(5,G))
assert F(literal,90**2*21*19*11*31) == F(best,N)
lo = F(best,N)
ret = lo*F(18,19)*F(22,23)*F(511,512)
assert (lo,crt,checked_pairs,checked_targets) == (
    F(4638848,10204425),9519608,45,605)
assert ret == F(2645593,6434825) > F(41,100)
print("core, minimum, witness, exact targets",G,lo,crt,checked_targets)
print("uniform revised chain",ret)

def dot_table(rows):
    return [[sum(a*b for a,b in zip(x,y)) for y in rows] for x in rows]

Cc,Dd = dot_table(C),dot_table(D)
def corr(v):
    return [sum(x*v[(i+d)%len(v)] for i,x in enumerate(v))
            for d in range(len(v))]
a8,a27,a7 = map(corr,(b8,b27,b7))

def base_pair(x,y,r):
    h = x-y
    if r is None:
        w = a8[h%8]*a27[h%27]
    else:
        w = b8[(r-x)%8]*b8[(r-y)%8]*b27[(r-x)%27]*b27[(r-y)%27]
    return w*a7[h%7]

def energies(r):
    s = [0]*4
    for i,j,x in idx:
        for k,l,y in idx:
            w = base_pair(x,y,r)
            c,d = Cc[i][k],Dd[j][l]
            for t,v in enumerate((w,w*c,w*d,w*c*d)):
                s[t] += v
    b = (g if r is None else 7)*(108*21)**2
    scales = (1,19*57**2,341*8525**2,19*341*57**2*8525**2)
    return [F(x,b*m) for x,m in zip(s,scales)]

def singleton_energy(p,r):
    C3,C5 = cyc(3,p),cyc(5,p)
    u,v = gcd(6,len(C3)),gcd(18,len(C5))
    rows = [[0]*p for _ in range(u*v)]
    for i,x in enumerate(C3):
        for j,y in enumerate(C5):
            rows[i%u*v+j%v][(x+y)%p] += 1
    m = (len(C3)//u)*(len(C5)//v)
    dots = dot_table([[(p+1)*m-p*z for z in row] for row in rows])
    phases = [(c%u*v+d%v,s) for c,d,s in states]
    s = sum(base_pair(x,y,r)*dots[i][j] for i,x in phases for j,y in phases)
    return F(s,(g if r is None else 7)*p*(108*21*p*m)**2)

expected = [
    (F(514266860053123,303643924417102500),
     F(57235838687479,33738213824122500),
     F(213922033547,75910981104275625)),
    (F(92913308819,69707053355625),
     F(11264064156473,8434553456030625),
     F(2394865486,937172606225625)),
]
for k,r in enumerate((None,11)):
    a,p,j,b = energies(r)
    ans = (p+j-2*a,b-a,b-p-j+a)
    assert ans == expected[k]
    print("slice, two old terms, full fixed component, interaction",r,*ans)
    rem = sum(singleton_energy(p,r)-a for p in
              (23,43,47,59,67,71,79,83,103,107,127))
    floor = rem.numerator*10**12//rem.denominator
    assert floor == (146285404,118580606)[k]
    print("remaining old floor at scale 10^12",floor)
