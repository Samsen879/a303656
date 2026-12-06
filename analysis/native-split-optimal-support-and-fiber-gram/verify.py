from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

p, q, m = 17, 41, 697

def orbit(a,b):
    seen = {}
    x = 1 % b
    while x not in seen:
        seen[x] = len(seen)
        x = x*a % b
    return list(seen)[seen[x]:]

def norm(b):
    sq = Counter(x*x%b for x in range(b))
    h = Counter()
    for x,y in product(sq,repeat=2):
        h[(x+y)%b] += sq[x]*sq[y]
    return [h[t] for t in range(b)]

def solve(A):
    n = len(A)
    for k in range(n):
        i = next(i for i in range(k,n) if A[i][k])
        A[i],A[k] = A[k],A[i]
        t = A[k][k]
        A[k] = [x/t for x in A[k]]
        for i in range(n):
            if i != k and A[i][k]:
                t = A[i][k]
                A[i] = [x-t*y for x,y in zip(A[i],A[k])]
    return [a[-1] for a in A]

def variance(x):
    r = [sum(x[i::p])/q for i in range(p)]
    c = [sum(x[j::q])/p for j in range(q)]
    y = [(x[t]+(q-1)*r[t%p]+(p-1)*c[t%q])/m for t in range(m)]
    return sum(z*z for z in y)/m

tick = lambda z: z*10**15//1
K = norm(216)
S = {(x+y)%m for x,y in product(orbit(3,216*m),orbit(5,216*m))
     if K[(71-x-y)%216]}
assert len(S)==430

T = set(range(m))-S
rows = [{t%q for t in T if t%p==i} for i in range(p)]
cols = [{t%p for t in T if t%q==j} for j in range(q)]
D = m*m
a,b,c = F(p*p*(q*q-1),q),F(q*q*(p*p-1),p),F((p*p-1)*(q*q-1)-1,m)
A = []
for i,J in enumerate(rows):
    k = len(J)
    A.append([c*k+(D-a*k if z==i else 0) for z in range(p)]
             +[-b if j in J else F(0) for j in range(q)]+[F(k)])
for j,I in enumerate(cols):
    k = len(I)
    A.append([c*k-(a if i in I else 0) for i in range(p)]
             +[F(D)-b*k if z==j else F(0) for z in range(q)]+[F(k)])
z = solve(A)
R,C = z[:p],z[p:]
U = sum(R)
assert U==sum(C)
x = [F(-1) if t in T else a*R[t%p]+b*C[t%q]-c*U for t in range(m)]
assert sum(x)==0 and min(x[t]+1 for t in S)>0
assert variance(x)==U/m and tick(U/m)==1657589021

states = list(product((0,2),range(20)))
V = []
for i,j in states:
    h = Counter((pow(3,u,m)+pow(5,v,m))%m
                for u,v in product(range(i,16,4),range(j,80,20)))
    r,c = Counter(),Counter()
    for t,k in h.items():
        r[t%p] += k
        c[t%q] += k
    V.append([m*h[t]+p*(q-1)*r[t%p]+q*(p-1)*c[t%q]
              +16*((p-1)*(q-1)-m) for t in range(m)])
G = [[sum(a*b for a,b in zip(x,y)) for y in V] for x in V]
I = [i for i in range(40) if i not in (18,33,34)]
z = solve([[F(G[i][j]) for j in I]+[F(1)] for i in I])
assert min(z)>0
assert all(sum(G[i][j]*a for j,a in zip(I,z))>=1 for i in range(40))
gamma = 1/(sum(z)*m*(16*m)**2)
assert tick(gamma/(1+gamma))==49629297771

seed = (7,19,31,11,71)
mods = (8,27,5)+seed+(13,)
B = prod(mods)
N = {d:norm(d) for d in mods}
period = [len(orbit(a,B)) for a in (3,5)]
assert period==[1260,180] and [gcd(x,y) for x,y in zip(period,(16,80))]==[4,20]
old = [[tuple(pow(a,i+3*L,d) for d in mods) for i in range(L)]
       for a,L in zip((3,5),period)]

def frozen(n):
    E = [(c,d) for c,d in product(range(2),range(18))
         if (1,2,2,0,1,2,0,0)[(n-3**c-5**d)%8]
         and ((n-5**d)%3 or (n-5**d)%27 in (9,18))]
    def score(cd):
        c,d = cd
        return sum(all((pow(3,c+2*u,k)+pow(5,d+18*v,k)-n)%k
                       for k in seed) for u,v in product(range(315),range(5)))
    w = min(E,key=lambda cd:(-score(cd),cd))
    return w,score(w)

out = []
for n in (71,179,287,503):
    W = Counter()
    for i,x in enumerate(old[0]):
        for j,y in enumerate(old[1]):
            w = prod(N[d][(n-a-b)%d] for d,a,b in zip(mods,x,y))
            W[i%4,j%20] += w
    h = Counter()
    for i,j in product(range(16),range(80)):
        h[(pow(3,i,m)+pow(5,j,m))%m] += W[i%4,j%20]
    assert {t for t in h if h[t]}==S
    v = variance([F(m*h[t],sum(h.values()))-1 for t in range(m)])
    out.append((*frozen(n),tick(v/(1+v))))
assert out==[
    ((0,0),1344,460713359439), ((0,2),1413,329917329474),
    ((0,2),1347,347221104523), ((0,0),1359,261450925567)]
