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

initial=set(B|C)
def pprime(p): return p>=5 and fac(p)=={p:1}
def depth(W):
    S={}
    for p in W:
        for q,e in fac(lcm(*R[p][:2])).items():
            S[q]=max(S.get(q,0),e)
    return S
def w2(p):
    _,_,q,e=R[p]
    return q>2 and p<2*q**(e+1)
def closure(seed):
    cur=set(seed)
    done=set()
    while True:
        new=set()
        E=depth(cur)
        for q,e in E.items():
            if q<3:
                continue
            for j in range(1,e+1):
                if (q,j) in done: continue
                done.add((q,j))
                cs=[1+2*t*q**j for t in range(1,q)]+([q] if j==1 and q%4==1 else [])
                for p in cs:
                    if pprime(p):
                        if p not in R: R[p]=row(p)
                        if R[p][2:]==(q,j) and w2(p): new.add(p)
        if new<=cur: return cur
        cur|=new


from collections import Counter,defaultdict
from fractions import Fraction as F
def split_phase_free(P,q):
    live=[p for p in P if any(o%q==0 for o in R[p][:2])]
    one_axes=[]; dirs=defaultdict(list); bad=0
    for p in live:
        m=p if p%4==3 else p*p
        u,v=R[p][:2]
        if ((u%q)==0) != ((v%q)==0):
            one_axes.append(p);continue
        if p%4!=3 or (p-1)%(q*q)==0 or q in (2,3):
            print('unsupported',p,q);return None
        k=(p-1)//q
        g,h=pow(3,k,p),pow(5,k,p)
        d=(-2*pow(18*next(j for j in range(1,q) if pow(g,j,p)==h),-1,q))%q
        cap=max(Counter((pow(x,q,p),pow(1-x,q,p)) for x in range(2,p)).values())
        dirs[d].append(cap);bad+=cap
    mx=bad+len(one_axes)*q+sum(max(0,q-1-min(c)) for c in dirs.values())+int(bool(dirs))
    return mx,len(live),len(dirs),one_axes,bad

Y=25000
for p in range(5,Y+1,2):
    if p not in R and pprime(p): R[p]=row(p)
target={p for p in R if p<=Y and not w2(p)}
closed=closure(initial|target)
assert closure(closed)==closed
assert set(p for p in R if p<=Y)<=(closed|{p for p in R if w2(p)})
P2,T2=peel(closed)
assert (len(closed),len(P2))==(531,113)
def stages(P):
    for q in (19,17):
        Cq=[p for p in P if any(o%q==0 for o in R[p][:2])]
        qtest=split_phase_free(P,q)
        print(q,qtest)
        assert all(o%(q*q) for p in Cq for o in R[p][:2])
        P={p for p in P if p not in Cq}
        yield q*q-qtest[0]
    return P

seq=stages(P2)
left19=next(seq);left17=next(seq)
try: next(seq); raise AssertionError("Unexpected third stage")
except StopIteration as stop: A2=stop.value
assert (left19,left17)==(71,48)
assert set(A)<=A2 and sorted(A2-set(A))==[14851,17551,22051,22751,23167,24571]
b0=mn[0]-sum(Q(1,max(R[p][:2])) for p in A2-set(A))
assert b0>Q(1,10)
loss=prod(Q(q-len(s),q) for _,q,_,s in T2)
mass=b0*Q(left19,19**2)*Q(left17,17**2)*loss
assert mass>0
print("NEW",len(closed),len(P2),len(T2),per(P2),len(A2),b0,mass,float(mass))

