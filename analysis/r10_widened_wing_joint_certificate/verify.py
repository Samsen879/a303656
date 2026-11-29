from math import isqrt, lcm
from functools import cache

@cache
def fac(n):
    f = {}
    for d in range(2, isqrt(n)+1):
        if d*d > n:
            break
        while n % d == 0:
            f[d] = f.get(d,0)+1
            n //= d
    if n > 1:
        f[n] = 1
    return f

def order(z,p,m):
    a = p-1
    for q in fac(a):
        while a%q == 0 and pow(z,a//q,p) == 1:
            a //= q
    return p*a if p!=m and pow(z,a,m)!=1 else a

def row(p):
    m = p if p%4==3 else p*p
    a,b = order(9,p,m), 1 if p==5 else order(5**18,p,m)
    f = fac(lcm(a,b))
    q = max(f)
    return a,b,q,f[q]

R = {p:row(p) for p in range(5,29282) if fac(p)=={p:1}}
def per(P):
    return tuple(lcm(*(R[p][j] for p in P)) for j in (0,1))

H = {p for p,(_,_,q,e) in R.items() if p<=12251 and p>=q*q}
B = H | {p for p,(_,_,q,e) in R.items() if q<=103 and p<q*q}
B |= {12323,12343}
E = fac(lcm(*per(B)))
assert max(2*q**(e+1) for q,e in E.items()) == 29282
L = {p for p,(_,_,q,e) in R.items() if e<=E.get(q,0) and p<2*q**(e+1)}
C = L-B
assert (len(H),len(B),len(L),len(C),max(C)) == (245,347,205,20,20807)
assert per(B|C) == per(B)

def peel(P):
    P,trace = set(P),[]
    while P:
        G = {}
        for p in P:
            for j,o in enumerate(R[p][:2]):
                for q,e in fac(o).items():
                    a,S = G.get((j,q),(0,set()))
                    if e>a: G[j,q] = e,{p}
                    if e==a: S.add(p)
        batch = [(j,q,e,S) for (j,q),(e,S) in sorted(G.items())
                 if len(S)<q]
        if not batch:
            break
        for j,q,e,S in batch:
            S = S&P
            if S:
                trace.append((j,q,e,S))
                P -= S
    old = set(P)
    for j,q,e,S in reversed(trace):
        assert not old&S and 0<len(S)<q and per(old)[j]%q**e
        assert all(fac(R[p][j])[q]==e for p in S)
        old |= S
    return P,trace

P,T = peel(B|C)
assert P==peel(B)[0] and len(T)==35 and len(P)==77
assert per(P)==(1206079875,134008875)
p = 131071
assert fac(p)=={p:1} and row(p)==(65535,21845,257,1) and p<2*257**2
assert (pow(9,per(B)[0],p)+1)%p==104694
print([(p,R[p][:2]) for p in sorted(C)])
from collections import Counter
def info(p):
    k=(p-1)//17
    g,h=pow(3,k,p),pow(5,k,p)
    d=(-2*pow(18*next(j for j in range(1,17) if pow(g,j,p)==h),-1,17))%17
    return d,max(Counter((pow(x,17,p),pow(1-x,17,p)) for x in range(2,p)).values())
mix=sorted(p for p in P if all(o%17==0 for o in R[p][:2]))
t=[info(p) for p in mix]
print(list(zip(mix,t)),'caps',sum(b for a,b in t),'ndir',len({a for a,b in t}))
M=0
for mask in range(1<<len(t)):
    Z={d for i,(d,h) in enumerate(t) if mask>>i&1}
    U=(1+16*len(Z) if Z else 0)+sum(h for i,(d,h) in enumerate(t) if not(mask>>i&1))+34
    M=max(M,U)
print('COARSE_PHASE_FREE',M,289-M)
assert M<289

from fractions import Fraction as Q
from math import gcd,prod
from collections import Counter
A=sorted(p for p in P if all(o%17 for o in R[p][:2]))
assert len(A)==58 and per(A)==(70945875,7882875)
anchors=({7,19,163},{11,151,251,2251},{23,67})
ap=(3,5,11)
assert set().union(*anchors)<=set(A)
for q,group in zip(ap,anchors):
    assert all(set(fac(R[p][0])|fac(R[p][1]))<={q} for p in group)
H58={}
for p in A:
    assert p%4==3
    a,b=R[p][:2]
    if a==1 or b==1:
        for c in range(2):
            for d in range(18):
                H58[p,c,d]=Q(1,max(a,b))
        continue
    X=[pow(9,i,p) for i in range(a)]
    Y=[pow(5,18*j,p) for j in range(b)]
    n=lcm(a,b); cache={}; mask=(1<<p)-1
    for c in range(2):
        for d in range(18):
            s=pow(5,d,p)*pow(3,-c,p)%p
            tag=pow(s,n,p)
            if tag not in cache:
                xx=sum(1<<x for x in X)
                yy=sum(1<<(-s*y%p) for y in Y)
                cache[tag]=Q(max((xx&((yy<<j|yy>>(p-j))&mask)).bit_count() for j in range(p)),a*b)
            H58[p,c,d]=cache[tag]
mn=None
for c in range(2):
    for d in range(18):
        mass=[1-sum(H58[p,c,d] for p in group) for group in anchors]
        assert min(mass)>0
        bad=sum(H58[p,c,d]/prod(m for q,m in zip(ap,mass) if any(o%q==0 for o in R[p][:2])) for p in set(A)-set().union(*anchors))
        assert bad<1
        v=prod(mass)*(1-bad)
        mn=min(mn,(v,c,d)) if mn is not None else (v,c,d)
assert mn==(Q(320783061607,2959034203125),1,0)
recover=prod(Q(q-len(group),q) for _,q,_,group in T)
lo=mn[0]*Q(56,289)*recover
assert lo>Q(98,10**11)
print('ROOT',mn,'RECOVER',recover,'LOWER',lo,float(lo))

