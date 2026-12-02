from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, pairwise, product
from math import prod

marks=(43,127,883,211,631,271)
pre=(7,19,31,11,71)
seed=566731091

def labels(c,d,p,length):
    a=[pow(3,c+2*u,p) for u in range(315)]
    b=[pow(5,d+18*v,p) for v in range(length)]
    return [[(x+y)%p for y in b] for x in a]

opts=[]
for c,d in product(range(2),range(18)):
    q=(seed-3**c-5**d)%8
    r=(seed-5**d)%27
    if q not in (0,1,2,4,5) or (r%3==0 and r not in (9,18)):
        continue
    grids=[labels(c,d,p,5) for p in pre]
    sites=[(u,v) for u,v in product(range(315),range(5))
           if all(grid[u][v]!=seed%p for grid,p in zip(grids,pre))]
    opts.append((-len(sites),c,d,sites))
neg,c,d,sites=min(opts)
assert (neg,c,d)==(-1341,0,5)
assert all(pow(9,315,p)==pow(5,1890,p)==1 for p in pre+marks)
assert all(pow(5,90,p)==1 for p in pre)
grids=[labels(c,d,p,105) for p in marks]
rows=[tuple(grid[u][v] for grid in grids) for u,v in sites for v in range(v,105,5)]
n=len(rows)
assert n==len(set(rows))==28161 and prod(marks)==173985872558293
marginals=[Counter(row[j] for row in rows) for j in range(6)]
B=tuple(max(a.values()) for a in marginals)
assert B==(1179,474,393,180,75,1281)
assert sum(1+sum(B[i:j+1]) for i,j in combinations(range(6),2))==23559
ell=(1-F(sum(B),n))*prod(F(p,p-1) for p in marks)
variance=F(0)
for k in range(7):
    for I in combinations(range(6),k):
        C=Counter(tuple(row[j] for j in I) for row in rows)
        variance+=F(sum(w*w for w in C.values()),n*n)*prod(
            F(p*(1 if j in I else p-2),(p-1)**2) for j,p in enumerate(marks))
variance-=1
assert 0<ell<1 and variance>0
print("Literal phase and six-row posterior",(c,d),-neg,n,B,"target count",prod(marks),
      "envelope SHA256",sha256(str((ell,variance)).encode()).hexdigest())

bucket=[r[1:5] for r in rows if r[0]==0 and r[5]==24]
assert len(bucket)==84
b = 1+variance/(1-ell)
U = prod(F(p,p-1) for p in marks)
eta = marginals[0][0]+marginals[5][24]
assert U*F(n-eta+len(bucket),n)<=b
print("The forced longest-edge control is pruned by the ordinary hinge cutoff",eta)
mask=(1<<len(bucket))-1
states={(0,mask):1}
for i,p in enumerate(marks[1:5]):
    dead=defaultdict(int)
    for j,row in enumerate(bucket):
        dead[row[i]]|=1<<j
    choices=Counter((marginals[i+1][a],mask^dead[a]) for a in range(p))
    out=Counter()
    for (s,previous),w in states.items():
        for (delta,allow),v in choices.items():
            keep=previous&allow
            if keep:
                out[s+delta,keep]+=w*v
    states=out
hist=Counter()
for (s,mask0),w in states.items():
    hist[s,mask0.bit_count()]+=w
assert len(hist)==5098
linear=Counter()
D=Counter()
for (s,h),w in hist.items():
    linear[s]+=h*w
    D[s-h]+=w
    D[s]-=w
D={s:w for s,w in D.items() if w}
assert len(D)==1023 and sum(D.values())==0
expected=len(bucket)*prod(p-1 for p in marks[1:5])
assert -sum(s*w for s,w in D.items())==sum(linear.values())==expected==1235032142400
check=Counter()
for row in bucket:
    counts=Counter({0:1})
    for i,p in enumerate(marks[1:5]):
        allowed=Counter(marginals[i+1][v] for v in range(p) if v!=row[i])
        out=Counter()
        for a,w in counts.items():
            for b,v in allowed.items():
                out[a+b]+=v*w
        counts=out
    check.update(counts)
assert check==linear and len(check)==332
print("Longest edge",len(bucket),len(hist),len(linear),len(D),sum(D.values()),expected,
      "signed histogram SHA256",sha256(repr(sorted(D.items())).encode()).hexdigest())

target=(0,59,785,78,272,24)
edges=Counter()
singles=survival=full=0
for row in rows:
    hs=[i for i,(a,b) in enumerate(zip(row,target)) if a==b]
    edges.update(pairwise(hs))
    singles+=len(hs)
    survival+=int(not hs)
    full+=int(len(hs)==6)
assert survival==n-singles+sum(edges.values())==26133
assert full==1 and sum(edges.values())==216
print("Literal six-hit control",n,singles,sum(edges.values()),survival,full)

# Independently check the pointwise law and arbitrary signed-shift queries on a weighted small grid.
ps=(2,3,2,3,2,3)
small=Counter({(0,0,0,0,0,0):4,(1,2,1,2,0,2):3,(1,1,0,0,1,1):1})
marg=[Counter() for _ in ps]
for r,w in small.items():
    for i,t in enumerate(r):
        marg[i][t]+=w
f=lambda x: x**3 if x%3 else -x*x
raw=Counter()
signed=defaultdict(Counter)
for target in product(*(range(p) for p in ps)):
    h=Counter()
    survival=0
    for row,w in small.items():
        hits=[i for i,t in enumerate(target) if t==row[i]]
        for edge in pairwise(hits):
            h[edge]+=w
        if not hits:
            survival+=w
    base=sum(marg[i][t] for i,t in enumerate(target))
    assert sum(small.values())-base+sum(h.values())==survival
    for e,w in h.items():
        raw[e]+=f(base-w)-f(base)
        signed[e][base-w]+=1
        signed[e][base]-=1
assert all(raw[e]==sum(f(t)*w for t,w in shifts.items()) for e,shifts in signed.items())
print("All weighted small-grid targets preserve the pointwise law and arbitrary signed queries")
