from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, lcm, prod

L, W0 = 65, F(5,6)
def norms(m):
    sq = [x*x%m for x in range(m)]
    return Counter((a+b)%m for a in sq for b in sq)

def order(x,m):
    d,a = 1,x%m
    while a!=1:
        a = a*x%m
        d += 1
    return d

H = {p:norms(p) for p in (8,27,5,13,64)}
ac = lcm(*(order(3,m) for m in (8,5,13)))
ad = lcm(*(order(5,m) for m in (8,27,13)))
assert (ac,ad)==(12,36)
W = []
for r in range(L):
    z = 0
    for c,d in product(range(ac),range(ad)):
        z += (H[8][(11-pow(3,c,8)-pow(5,d,8))%8]
              *H[27][(11-pow(5,d,27))%27]
              *H[5][(r-pow(3,c,5))%5]
              *H[13][(r-pow(3,c,13)-pow(5,d,13))%13])
    W.append(F(z,ac*ad*216*L))
W5 = [sum(W[r::5])/13 for r in range(5)]
assert sum(W)/L==W0
assert W5==[F(2,3),F(13,12),F(2,3),F(2,3),F(13,12)]
energy = tuple(sum((w-W0)**2 for w in v)/len(v) for v in (W5,W))
assert energy==(F(1,24),F(3413,73008))
print("split-5 conditional means",W5)
print("energy at 5 and 65",*energy)

X = 2**18
NS = [n for n in range(X+1,2*X+1) if n%216==11]
J = len(NS)
CORE = 1728
PH = tuple(product(range(2),range(18)))
D0 = CORE*16*144

def weights(n):
    w = [0]*36
    for c,d in product(range(16),range(144)):
        t = n-pow(3,c+16,CORE)-pow(5,d,CORE)
        w[18*(c%2)+d%18] += H[64][t%64]*H[27][t%27]
    return tuple(w)

ws = {weights(n%CORE) for n in {n%CORE for n in NS}}
assert len(ws)==1
w = ws.pop()
assert F(sum(w),D0)==W0
PS = (7,11,19)
A = lcm(*(order(pow(3,16,p),p) for p in PS))
B = lcm(*(order(pow(5,144,p),p) for p in PS))
assert (A,B)==(45,5)
MP = prod(PS)
labels = Counter()
for (c,d),weight in zip(PH,w):
    if weight:
        for u,v in product(range(A),range(B)):
            label = tuple((pow(3,c+16*u,p)+pow(5,d+144*v,p))%p
                          for p in PS)
            labels[label] += weight

def profile(n):
    a,b,c = (n%p for p in PS)
    z = sum(w*(8-7*(t==a))*(12-11*(s==b))*(20-19*(r==c))
            for (t,s,r),w in labels.items())
    return F(z,D0*A*B*MP)

phi = {r:profile(r) for r in {n%MP for n in NS}}

# Aggregate actual Gaussian counts by residue mod 216*65.
M = 216*L
r2 = [0]*(2*X+1)
for a in range(isqrt(2*X)+1):
    for b in range(isqrt(2*X-a*a)+1):
        r2[a*a+b*b] += (1+(a>0))*(1+(b>0))
pref = []
for i in range(M):
    row = [0]
    for t in range(i,2*X+1,M):
        row.append(row[-1]+r2[t])
    pref.append(row)

def disk(t,r):
    return pref[r][max(0,(t-r)//M+1)]

def powers(base):
    v = 1
    while v<=2*X:
        yield v
        v *= base

ss = Counter(a+b for a in powers(3) for b in powers(5) if a+b<=2*X)
GG = []
for a in range(L):
    r = 11+216*((a-11)*pow(216,-1,L)%L)
    GG.append(sum(w*(disk(2*X-s,(r-s)%M)-disk(X-s,(r-s)%M))
                  for s,w in ss.items()))
N,PV = [0]*L,[F(0)]*L
for n in NS:
    N[n%L] += 1
    PV[n%L] += phi[n%MP]
assert J==1214 and all(N) and sum(GG)==338440
assert GG[0]==sum(w*r2[n-s] for n in NS if n%L==0
                  for s,w in ss.items() if s<=n)
print("window J, actual Gaussian sum",J,sum(GG))

def log_interval(n):
    z = F(n-1,n+1)
    a = 2*sum(z**(2*j+1)/(2*j+1) for j in range(45))
    return a,a+2*z**91/(91*(1-z*z))

def atan_interval(n):
    a = sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(28))
    return a,a+F(1,57*n**57)

a,b = atan_interval(5)
c,d = atan_interval(239)
p0,p1 = 16*a-4*d,16*b-4*c
a,b = log_interval(2)
c,d = log_interval(3)
e,f = log_interval(5)
beta = (c*e/(18*b)**2/p1,d*f/(18*a)**2/p0)
scale = 10**12

for l,means in ((5,W5),(65,W)):
    bias = [v-W0 for v in means]
    dG = sum(bias[k%l]*v for k,v in enumerate(GG))/J
    dP = sum(bias[k%l]*v for k,v in enumerate(PV))/J
    b2 = sum(bias[k%l]**2*n for k,n in enumerate(N))/J
    gains = [2*(t*dG-dP)-b2 for t in beta]
    assert min(gains)>0
    gs = [sum(GG[j::l]) for j in range(l)]
    ps = [sum(PV[j::l]) for j in range(l)]
    ns = [sum(N[j::l]) for j in range(l)]

    def low(g,p):
        u,v = g*beta[0]-p,g*beta[1]-p
        return 0 if u<=0<=v else min(u*u,v*v)

    lb = sum(low(g,p)/n for g,p,n in zip(gs,ps,ns))/J
    interval = ((min(gains)*scale).__floor__(),
                (max(gains)*scale).__ceil__())
    print("modulus, gain interval, Jensen lower",
          l,interval,(lb*scale).__floor__())
