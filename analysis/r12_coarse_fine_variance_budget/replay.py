import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

P = (7,19,31,11,71)
Q = (43,127,211,631,883)
n = int(sys.argv[1]) if len(sys.argv)>1 else 566731091
assert n in (566731091,169283315) and n%216==11

def order(a,p):
    return next(j for j in range(1,p) if pow(a,j,p)==1)

assert [(order(9,p),order(5**18,p)) for p in Q] == [
    (21,7),(63,7),(105,35),(315,35),(63,7)]

def label(phi,u,v,p):
    c,d = phi
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

J = [(c,d) for c,d in product(range(2),range(18))
     if (1,2,2,0,1,2,0,0)[(n-3**c-5**d)%8]
     and ((n-5**d)%3 or (n-5**d)%27 in (9,18))]
seed = {x:[(u,v) for u,v in product(range(315),range(5))
           if all(label(x,u,v,p)!=n%p for p in P)] for x in J}
phi = min(J,key=lambda x:(-len(seed[x]),x))
k = len(seed[phi])
E = Counter(u%21 for u,v in seed[phi])

C = [(u,0) for u in range(63)]
S = list(product(range(105),range(5)))
CH,SH = [u%21 for u,v in C],[u%21 for u,v in S]
def groups(H):
    return [[i for i,h in enumerate(H) if h==r] for r in range(21)]
CG,SG = groups(CH),groups(SH)
assert all(len(g)==3 for g in CG) and all(len(g)==25 for g in SG)

def ker(p):
    return F(p,(p-1)**2)

def coarse():
    ps = Q[:2]
    T = [[tuple(label(phi,u,5*j,p) for p in ps) for j in range(7)]
         for u,v in C]
    den = 49*prod((p-1)**2 for p in ps)
    G = [[prod(ps)*sum(prod(p-2+(x==y) for p,x,y in zip(ps,a,b))
                      for a,b in product(X,Y))-den for Y in T] for X in T]
    R = [[sum(row[j] for j in g) for g in CG] for row in G]
    B = [[sum(R[i][j] for i in g) for j in range(21)] for g in CG]
    centered = [sum(abs(9*G[i][j]-3*(R[i][CH[j]]+R[j][CH[i]])
                        +B[CH[i]][CH[j]]) for j in range(63))
                for i in range(63)]
    e = [F(E[h],3*k) for h in CH]
    score = [sum(x*y for x,y in zip(row,e))/den for row in G]
    return F(max(centered),9*den),score,e

def fine():
    p = 211
    T = [[label(phi,u,v+5*j,p) for j in range(7)] for u,v in S]
    assert all(len(set(row))==7 for row in T)
    hist = [Counter(x for i in g for x in T[i]) for g in SG]
    B = [[0]*p for _ in range(p)]
    for row in T:
        for i,j in product(row,repeat=2):
            B[i][j] += 25
    for h in hist:
        for (i,a),(j,b) in product(h.items(),repeat=2):
            B[i][j] -= a*b
    assert all(sum(row)==0 for row in B)
    gamma = ker(p)*F(max(sum(map(abs,row)) for row in B),25*49)
    target = [sum(F(E[h]*hist[h][x],k*25*7) for h in range(21))
              for x in range(p)]
    e = [F(E[h],25*k) for h in SH]
    score = [ker(p)*(sum(target[x] for x in row)/7-F(1,p))
             for row in T]
    return gamma,score,e

def linear(score,e,G,cap):
    top = F(0)
    for h,g in enumerate(G):
        left = E[h]
        for x in sorted((score[i] for i in g),reverse=True):
            take = min(cap,left)
            top += take*x
            left -= take
        assert left==0
    return 2*top/k-sum(a*b for a,b in zip(score,e))

def budget(cap,size,lift):
    result = F(0)
    for t in E.values():
        a,b = divmod(t,cap)
        result += F(a*cap*cap+b*b,k*k)-F(t*t,k*k*size)
    return result/lift

gC,sC,eC = coarse()
gF,sF,eF = fine()
LC,LF = linear(sC,eC,CG,25),linear(sF,eF,SG,3)
BC,BF = budget(25,3,25),budget(3,25,3)
B = F(1,k)-sum(F(t*t,75*k*k) for t in E.values())
AC,AF = 25*gC,3*gF
assert AC>=AF and 0<B-BC<BF

prior = [tuple(label(phi,u,v,p) for p in Q)
         for u,v in product(range(315),range(35))]
live = [tuple(label(phi,u,v+5*j,p) for p in Q)
        for u,v in seed[phi] for j in range(7)]
t = len(live)
def histogram(tab,D):
    return Counter(tuple(row[i] for i in D) for row in tab)

def fill(caps):
    left,total = t,0
    for c in sorted(caps,reverse=True):
        a = min(c,left)
        total += a*a
        left -= a
    assert left==0
    return total

mixed = sum(prod(ker(Q[i]) for i in D)
            *F(fill(histogram(prior,D).values()),t*t)
            for D in ((0,2),(1,2),(0,1,2)))
oldC,old3 = LC+AC*BC,LF+AF*BF+mixed
separate = oldC+old3
joint = LC+LF+mixed+AF*B+(AC-AF)*BC

def rows(mask):
    return [i for i in range(5) if mask>>i&1]

def weight(j,d):
    return prod(Q[i]-2 for i in range(j) if not d>>i&1)

actual = prod(map(ker,Q[:3]))*sum(
    weight(3,d)*F(sum(x*x for x in histogram(live,rows(d)).values()),t*t)
    for d in range(8))-1
expected = {
    566731091:((0,5),1341,F(1113177530688384391,13603225870911688200000)),
    169283315:((0,4),1264,F(200324167827871,2516844277785600000))}
assert (phi,k,joint)==expected[n]
assert actual<joint<separate

def up(x):
    return (10**12*x.numerator+x.denominator-1)//x.denominator

print(n,phi,k)
print("actual, joint, separate at 1e12:",*map(up,(actual,joint,separate)))

if n==566731091:
    v = [F(x,10**9) for x in (69000,8000,5200,100,3000)]
    assert sum(v[:2])<=oldC and v[2]<=old3 and sum(v[:3])>joint
    L,U = [],[]
    for d in range(32):
        caps = list(histogram(prior,rows(d)).values())
        z = max(i for i in range(max(caps)+1)
                if sum(min(i,c) for c in caps)<=t)
        low = [min(z,c) for c in caps]
        L.append(sum(x*x for x in low)+(t-sum(low))*(2*z+1))
        U.append(fill(caps))

    def inc(j,X,Y):
        p = Q[j]
        a = sum(weight(j,d)*(p*X[d|1<<j]-Y[d]) for d in range(1<<j))
        return prod(map(ker,Q[:j]))*F(a,(t*(p-1))**2)

    assert all(max(0,inc(j,L,U))<=v[j]<=inc(j,U,L) for j in range(5))
    total = prod(map(ker,Q))*F(sum(weight(5,d)*U[d] for d in range(32)),t*t)-1
    assert sum(v)<=total
    print("witness first three at 1e12:",up(sum(v[:3])))
