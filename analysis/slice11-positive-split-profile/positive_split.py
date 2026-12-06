from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

P = (8,27,5,13,7)
def norms(m):
    sq = [x*x%m for x in range(m)]
    return Counter((x+y)%m for x in sq for y in sq)

N = {p:norms(p) for p in P+(64,)}
assert all(N[64][r]==(128 if r%8 in (1,5) else 0)
           for r in range(1,64,2))

rows = []
for d in range(18):
    w = F(N[27][(11-pow(5,d,27))%27],486)
    for u in range(3):
        if w:
            rows.append((w/3,(pow(3,2*u,7)+pow(5,d,7))%7,
                         pow(3,2*u,13),pow(5,d,13)))
W = sum(row[0] for row in rows)
assert W==F(5,6)

m = F(12,13)
def m5(a):
    return F(4,5)+F(int(a%5 in (1,4)),2)

def f7(t,r):
    return F(8,7)-int(t==r)

def f13(a,c,d):
    return m+F(int(a%13 in ((c+d)%13,(c-d)%13)),2)

F7 = [sum(w*f7(t,r) for w,r,c,d in rows) for t in range(7)]
T = [[m5(a)*sum(w*f7(t,r)*f13(a,c,d) for w,r,c,d in rows)
      for t in range(7)] for a in range(65)]

def avg(xs):
    xs = list(xs)
    return sum(xs)/len(xs)

# Direct full eventual periods. The bases 3 mod 27 and 5 mod 5
# have already reached their zero residue.
h = Counter()
for c,d in product(range(12),range(36)):
    w = (N[8][(11-pow(3,c,8)-pow(5,d,8))%8]
         *N[27][(11-pow(5,d,27))%27])
    if w:
        h[pow(3,c,5),(pow(3,c,13)+pow(5,d,13))%13,
          (pow(3,c,7)+pow(5,d,7))%7] += w
den = 12*36*prod(P)
for a,t in product(range(65),range(7)):
    exact = F(sum(w*N[5][(a-i)%5]*N[13][(a-j)%13]*N[7][(t-k)%7]
                  for (i,j,k),w in h.items()),den)
    assert exact==T[a][t]

HH = [avg(row) for row in T]
assert avg(HH)==W
assert all(avg(T[a][t] for a in range(65))==F7[t] for t in range(7))
add = avg((x-W)**2 for x in HH)
joint = avg((T[a][t]-F7[t])**2 for a,t in product(range(65),range(7)))
scalar = avg(avg(z*z for z in row)
             -avg(x*y for x,y in zip(row,F7))**2/avg(x*x for x in F7)
             for row in T)
assert (add,joint,scalar)==(
    F(3413,73008),F(113695661,2414739600),F(8849675,52844585976))

for n,diff in ((32843,False),(33059,True)):
    base = F7[n%7]
    exact = T[n%65][n%7]
    naive = HH[n%65]*base/W
    assert 2**15<n<=2**16 and n%216==11 and ((exact!=naive)==diff)
    print("native n, base, split, scalar",n,base,exact,naive)
print("additive, joint, extra, scalar residual",add,joint,joint-add,scalar)

E = sorted({tuple(sorted(((a-b)%13,(a+b)%13)))
            for a in (1,3,9) for b in (1,5)})
assert E==[(0,2),(1,4),(2,4),(6,9),(8,10),(8,11)]
cover = {2,4,6,8}
assert all(cover.intersection(e) for e in E)
for v in range(13):
    alt = ({0,1,4,6,8} if v==2 else {1,2,6,8} if v==4 else
           {2,4,8,9} if v==6 else {2,4,6,10,11} if v==8 else cover)
    assert v not in alt and len(alt)<=5
    assert all(alt.intersection(e) for e in E)

def mass(edges):
    p = [F(0)]*13
    for i,j in edges:
        p[i] += F(1,len(edges))
        p[j] += F(1,len(edges))
    return sorted(p,reverse=True)

s = [(0,2),(1,4),(6,9),(8,10)]
assert mass(s)[0]==F(1,4) and mass(s+[(8,11)])[1]==F(1,5)
C5 = F(55,52)
C13 = F(11,13)/m+F(1,13)/(m+F(1,10))+F(1,13)/(m+F(1,8))
q0 = F(230534015944024,10**18)
C = F(273,10**6)
ps = (7,11,19,23,31,43,47,59,67,71)
kap = F(2,27)*F(71,72)*prod(1-F(1,p*p) for p in ps)
slope = q0/(C*(1-q0))/kap*C5*C13
assert slope<F(13511,1000)
print("split envelopes",C5,C13,C5*C13)
print("new slope ceiling at 1e6",(slope*10**6).__ceil__())
