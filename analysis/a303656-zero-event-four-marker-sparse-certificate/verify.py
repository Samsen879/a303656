from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod

seed = 566731091
pre = (7,19,31,11,71)
panel = (43,127,211,631,883)
marks = (43,127,883)
def tag(u,v,p):
    return (pow(3,2*u,p)+pow(5,5+18*v,p)) % p

assert all(pow(3,126,p)==pow(5,126,p)==1 for p in marks)
T = [sum(all(tag(u,v,p)!=seed%p for p in pre) for v in range(5))
     for u in range(315)]
assert sum(T)==1341
n = 7*sum(T)
H = Counter()
for u,v in product(range(63),range(7)):
    w = sum(T[u::63])
    if w:
        H[tuple(tag(u,v,p) for p in marks)] += w
assert sum(H.values())==n

peaks = [max(Counter(tag(u,v,p) for u,v in
                     product(range(315),range(35))).values()) for p in panel]
ell = (1-sum(min(F(1,7),F(h,n)) for h in peaks))/prod(F(p-1,p) for p in panel)
b = 1+F(85488999,10**12)/(1-ell)
fac = (1-ell/b)/(ell*b*b)

def marginal(i):
    A = [0]*marks[i]
    for a,w in H.items():
        A[a[i]] += w
    return A

def prefix(hist):
    Y = sorted(hist)
    S = [[0] for _ in range(4)]
    for y in Y:
        for d in range(4):
            S[d].append(S[d][-1]+hist[y]*y**d)
    def ask(z,d):
        k = bisect_left(Y,z)
        return sum((-1)**j*comb(d,j)*z**(d-j)*S[j][k]
                   for j in range(d+1))
    return ask

def sparse(dims):
    p = len(dims)
    M = [marginal(i) for i in dims]
    joint = Counter()
    for a,w in H.items():
        joint[tuple(a[i] for i in dims)] += w
    U = prod(F(marks[i],marks[i]-1) for i in dims)
    c = U/n
    m = c.numerator*b.denominator
    off = b.numerator*c.denominator
    den = c.denominator*b.denominator
    hs = [Counter(m*t for t in A) for A in M]
    tail = hs[1]
    if p==3:
        tail = Counter()
        for x,a in hs[1].items():
            for y,w in hs[2].items():
                tail[x+y] += a*w
    ask = prefix(tail)
    queries = [prefix(h) for h in hs]
    edges = {}
    for i,j in ((0,1),(0,2),(1,2))[:(1 if p==2 else 3)]:
        E = Counter()
        for a,w in joint.items():
            E[a[i],a[j]] += w
        edges[i,j] = E

    sums, repairs = [], []
    for d in (2,3):
        def hinge(z):
            return max(0,z)**d
        total = sum(w*ask(m*n-off-x,d) for x,w in hs[0].items())
        for (i,j),E in edges.items():
            for (a,c0),w in E.items():
                z = m*(n-M[i][a]-M[j][c0])-off
                if p==2:
                    total += hinge(z+m*w)-hinge(z)
                else:
                    q = queries[3-i-j]
                    total += q(z+m*w,d)-q(z,d)
        before = total
        if p==3:
            for a,w in joint.items():
                z = m*(n-sum(M[i][x] for i,x in enumerate(a)))-off
                e = [m*E[a[i],a[j]] for (i,j),E in edges.items()]
                total += hinge(z+sum(e)-m*w)-hinge(z)
                total -= sum(hinge(z+t)-hinge(z) for t in e)
        scale = prod(marks[i] for i in dims)*den**d
        sums.append(F(total,scale))
        repairs.append(F(total-before,scale))
    return (fac*sums[0]+sums[1]/(b**3*U),
            fac*repairs[0]+repairs[1]/(b**3*U),
            list(map(len,edges.values())),len(tail))

L2,_,_,_ = sparse((0,1))
L3,repair,sizes,J = sparse((0,1,2))
D = Counter()
for (i,j,k),w in H.items():
    D[i,j] += w
def gap(x):
    t = max(F(0),x-b)
    return fac*t*t+t**3/(b**3*x) if t else F(0)

U2 = F(43*127,42*126)
exact2 = sum(gap(U2*F(n-a-v+D[i,j],n))
             for i,a in enumerate(marginal(0))
             for j,v in enumerate(marginal(1)))/(43*127)
assert L3 > exact2 > L2 and repair < 0
print(n,len(H),sizes,J,ell)
print(*(x*10**15//1 for x in (L2,exact2,L3,L3-exact2,repair)))
