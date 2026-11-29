import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

P = (7,19,31,11,71)
Q = (43,127,211,631,883)
n = int(sys.argv[1]) if len(sys.argv)>1 else 566731091
assert n in (566731091,169283315,530124059) and n%216==11

def order(a,p):
    return next(j for j in range(1,p) if pow(a,j,p)==1)

assert [(order(9,p),order(5**18,p)) for p in P+Q] == [
    (3,1),(9,1),(15,1),(5,5),(35,5),
    (21,7),(63,7),(105,35),(315,35),(63,7)]

def label(phi,u,v,p):
    c,d = phi
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

grid = list(product(range(315),range(5)))
eligible = [(c,d) for c,d in product(range(2),range(18))
            if (1,2,2,0,1,2,0,0)[(n-3**c-5**d)%8]
            and ((n-5**d)%3 or (n-5**d)%27 in (9,18))]
seed = {x:[(u,v) for u,v in grid
           if all(label(x,u,v,p)!=n%p for p in P)] for x in eligible}
phi = min(eligible,key=lambda x:(-len(seed[x]),x))
live = seed[phi]
k = len(live)
E = Counter(u%21 for u,v in live)

def ker(p):
    return F(p,(p-1)**2)

def groups(ids):
    return [[i for i,h in enumerate(ids) if h==j] for j in range(21)]

def fibres(states,ps):
    return [tuple(tuple(label(phi,u,v+5*j,p) for p in ps)
                  for j in range(7)) for u,v in states]

def linear(score,base,ids,cap):
    top = F(0)
    for h,g in enumerate(groups(ids)):
        left = E[h]
        for x in sorted((score[i] for i in g),reverse=True):
            m = min(cap,left)
            top += m*x
            left -= m
        assert left==0
    return 2*top/k-sum(x*y for x,y in zip(score,base))

def coarse():
    ps = (43,127,883)
    T = fibres([(u,0) for u in range(63)],ps)
    I = [u%21 for u in range(63)]
    Gp = groups(I)
    den = 49*prod((p-1)**2 for p in ps)
    G = [[prod(ps)*sum(prod(p-2+(a==b) for p,a,b in zip(ps,x,y))
                        for x,y in product(A,B))-den for B in T] for A in T]
    R = [[sum(row[j] for j in g) for g in Gp] for row in G]
    S = [[sum(R[i][j] for i in g) for j in range(21)] for g in Gp]
    norm = max(sum(abs(9*G[i][j]-3*(R[i][I[j]]+R[j][I[i]])
                        +S[I[i]][I[j]]) for j in range(63))
               for i in range(63))
    e = [F(E[h],3*k) for h in I]
    score = [sum(x*y for x,y in zip(row,e))/den for row in G]
    return 25*F(norm,9*den),linear(score,e,I,25)

def histograms(T,ids):
    H = [Counter() for _ in range(max(ids)+1)]
    for row,i in zip(T,ids):
        H[i].update(row)
    return H

def zeros(p):
    return [[0]*p for _ in range(p)]

def outer(A,H,c):
    for h in H:
        for i,x in h.items():
            row = A[i]
            for j,y in h.items():
                row[j] += c*x*y

def rownorm(A):
    return max(sum(map(abs,row)) for row in A)

def single_data(states,p,size,cap):
    I = [u%21 for u,v in states]
    T = [tuple(label(phi,u,v+5*j,p) for j in range(7)) for u,v in states]
    assert all(len(set(row))==7 for row in T)
    H = histograms(T,I)
    target = [sum(F(E[h]*H[h][x],k*size*7) for h in range(21))
              for x in range(p)]
    score = [ker(p)*(sum(target[x] for x in row)/7-F(1,p)) for row in T]
    e = [F(E[h],size*k) for h in I]
    return T,H,linear(score,e,I,cap)

AC,LC = coarse()
T,H,LF = single_data(list(product(range(105),range(5))),211,25,3)
G = zeros(211)
outer(G,map(Counter,T),25)
outer(G,H,-1)
AF = 3*ker(211)*F(rownorm(G),25*49)
assert AC>0 and AF>0

T,H,LG = single_data(grid,631,75,1)
C = histograms(T,[u%63 for u,v in grid])
J = histograms(T,[5*(u%105)+v for u,v in grid])
TC,TF,TH = [zeros(631) for _ in range(3)]
outer(TC,C,3); outer(TC,H,-1)
outer(TF,J,25); outer(TF,H,-1)
outer(TH,map(Counter,T),75)
outer(TH,C,-3); outer(TH,J,-25); outer(TH,H,1)
assert all(sum(row)==0 for A in (TC,TF,TH) for row in A)
factor = ker(631)/(75*49)
iso = factor*max(sum(abs(x+y+z) for x,y,z in zip(c,f,h))
                 for c,f,h in zip(TC,TF,TH))
sig = factor*F(max(sum(abs(4*x+2*y+z) for x,y,z in zip(c,f,h))
                   for c,f,h in zip(TC,TF,TH)),4)

B = F(1,k)-sum(F(t*t,75*k*k) for t in E.values())
def marginal(cap):
    return B-sum(F((t%cap)*(cap-t%cap),cap*k*k) for t in E.values())
BC,BF = marginal(25),marginal(3)

allowed = {0}|{a*s for a in (2,3) for s in range(12,26)}
def gap(t):
    return (F(t*(75-t),75)-F((t%25)*(25-t%25),25)
            -F((t%3)*(3-t%3),3))
assert min(map(gap,allowed-{0,75}))==F(6,25)
assert all(t in allowed for t in E.values())
assert BC+BF-B==sum(gap(t) for t in E.values())/k**2>0

def quadratic(a,b,c):
    left,value = B,F(0)
    for w,cap in sorted(((AC+a,BC),(AF+b,BF),(c,B)),reverse=True):
        take = min(left,cap)
        value += w*take
        left -= take
    assert left==0
    return value

prior = [row for group in fibres(grid,Q) for row in group]
actual = [row for group in fibres(live,Q) for row in group]
N = len(actual)
def fill(H):
    left,z = N,0
    for c in sorted(H.values(),reverse=True):
        t = min(c,left)
        z += t*t
        left -= t
    assert left==0
    return F(z,N*N)

mixed,upper,exact = F(0),F(0),F(0)
for bits in product((0,1),repeat=5):
    D = {i for i,b in enumerate(bits) if b}
    key = lambda row: tuple(row[i] for i in range(5) if i in D)
    h = fill(Counter(map(key,prior)))
    w = prod(Q[i]-2 for i in range(5) if i not in D)
    upper += w*h
    exact += w*F(sum(v*v for v in Counter(map(key,actual)).values()),N*N)
    if D and not (D<={0,1,4} or D in ({2},{3})):
        mixed += prod(ker(Q[i]) for i in D)*h
projection = prod(map(ker,Q))*upper-1
real = prod(map(ker,Q))*exact-1
base = LC+LF+LG+mixed
bound = base+quadratic(sig,2*sig,4*sig)
control = base+quadratic(iso,iso,iso)
assert real<bound<control<projection
def up(x):
    return (10**12*x.numerator+x.denominator-1)//x.denominator
print(n,phi,k,*map(up,(real,bound,control,projection)))

if n==566731091:
    H = [Counter(T[5*u]) for u in (0,105,63,168)]
    diff = H[0][2]-H[1][2]-H[2][2]+H[3][2]
    assert diff==1 and 2<=E[0]<=73
    print("631 rectangle:",F(diff,7))
