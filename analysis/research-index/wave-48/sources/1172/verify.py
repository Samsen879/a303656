import numpy as np
from itertools import product
from math import prod, isqrt
from fractions import Fraction as F

P = (7,19,31,11,71)
P5 = (43,127,211,631,883)
M, R = prod(P), 10**20
phases = list(product(range(2),range(18)))
LL = np.array(list(product(range(7),range(19))),dtype=np.int16)
RR = np.array(list(product(range(31),range(11),range(71))),dtype=np.int16)

for p,pu,pv in zip(P,(9,9,105,105,105),(1,1,5,5,5)):
    assert pow(3,2*pu,p) == pow(5,18*pv,p) == 1

B,C = np.indices((11,71))
left, right = [], []
for c,d in phases:
    def lab(p,u,v):
        return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

    left.append(np.stack([
        sum((LL[:,0]!=lab(7,u,0)) & (LL[:,1]!=lab(19,u,0))
            for u in range(r,9,3))
        for r in range(3)
    ],axis=1))

    cells = np.array([
        sum((B!=lab(11,u,v)) & (C!=lab(71,u,v))
            for v in range(5)).ravel()
        for u in range(105)
    ],dtype=np.int16)
    v31 = np.array([lab(31,u,0) for u in range(105)])
    right.append(np.stack([
        ((np.arange(31)[:,None]!=v31[None,r::3]).astype(np.int16)
         @ cells[r::3]).ravel()
        for r in range(3)
    ],axis=1))

z,inv,cnt = np.unique(
    np.stack(right,axis=1).reshape(len(RR),-1),axis=0,
    return_inverse=True,return_counts=True)
assert len(z)==7552 and int(cnt.sum())==len(RR)
z = z.reshape(len(z),36,3)
# 非负整数点积的上限为 3*3*175=1575，int16 足够。
scores = np.stack([a.astype(np.int16)@z[:,i,:].T
                   for i,a in enumerate(left)])

def eligible(r):
    return tuple(i for i,(c,d) in enumerate(phases)
                 if (1,2,2,0,1,2,0,0)[(r-3**c-5**d)%8]
                 and ((r-5**d)%3 or (r-5**d)%27 in (9,18)))

js = [eligible(r) for r in range(216)]
assert len(set(js))==114
i = int(np.flatnonzero(np.all(LL==3,axis=1))[0])
j = int(np.flatnonzero(np.all(RR==3,axis=1))[0])
w = max(js[11],key=lambda k:(int(scores[k,i,inv[j]]),-k))
assert phases[w]==(0,5) and scores[w,i,inv[j]]==1341
assert sum(all((pow(3,2*u,p)+pow(5,5+18*v,p))%p!=3 for p in P)
           for u in range(315) for v in range(5))==1341

Y = 35801
prime = bytearray(b'\1')*(Y+1)
prime[:2] = b'\0\0'
for p in range(2,isqrt(Y)+1):
    if prime[p]:
        prime[p*p::p] = b'\0'*((Y-p*p)//p+1)
d0 = prod(F(p-1,p) for p in P)
W = F(7,4)
assert d0*prod(F(p,p-1) for p in range(7,Y+1,4) if prime[p])<W
K = F(15007470831624601,14371504259765625)
K5 = K/prod(1+F(p-(7-i),p*p*(6-i)) for i,p in enumerate(P5))
C,D,E = (F(n,10**24) for n in
         (271772074279126736580,759407019371064967,291803558458345998))
A,beta = 1/(1-E),(C-D)/(1-E)
k = beta/A

def gain(n):
    m = F(n,1575)/d0
    J,U = K5/m,W*m
    c = (U-m)/(U*J-1)
    return beta*k*(m*J-1)/(A*A*(1+k*J)*(c+k)*(U+k))

floor = [0]*1095+[int(R*gain(n)) for n in range(1095,1576)]
group = {}
all_min,all_max = 1575,0
Wgt = np.broadcast_to(cnt,(len(LL),len(cnt)))
for inds in dict.fromkeys(js):
    best = scores[inds[0]].copy()
    for i in inds[1:]:
        np.maximum(best,scores[i],out=best)
    assert 1095<=best.min()<=best.max()<=1575
    all_min = min(all_min,int(best.min()))
    all_max = max(all_max,int(best.max()))
    hist = np.zeros(1576,dtype=np.int64)
    np.add.at(hist,best,Wgt)
    assert int(hist.sum())==M
    group[inds] = sum(int(h)*g for h,g in zip(hist,floor))

total,least = sum(group[j] for j in js),min(group.values())
g,r = total//(216*M*100),least//(M*100)
assert g>830_000_000 and r>830_000_000
print(len(z),len(group),all_min,all_max)
print(total,least)
print(g,r)
print(224885250841757-g,227577731963248-r)
print([i for i,j in enumerate(js) if group[j]==least])
