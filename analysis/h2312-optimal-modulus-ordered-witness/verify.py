from itertools import product
from math import isqrt, prod

H, M = 2312, 11739221923968
P = (7,11,19,23)
assert H == 3**7+5**3
assert M == 128*81*prod(p*p for p in P)

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

S = sorted({a+b for a,b in product(powers(3),powers(5)) if a+b<H})
assert len(S)==37
ALL = (1<<len(S))-1

def bits(F):
    return sum(1<<S.index(h) for h in F)

def val(n,p):
    assert n
    v = 0
    while n%p==0:
        n//=p
        v+=1
    return v

def legal(n,p,e):
    n %= p**e
    if not n:
        return True
    v = val(n,p)
    return (e-v==1 or (n>>v)%4==1) if p==2 else v%2==0

def menu(p,e):
    return {a:sum(1<<i for i,h in enumerate(S) if not legal(a-h,p,e))
            for a in range(p**e) if legal(a-H,p,e)}

def union(A):
    z = 0
    for a in A:
        z |= a
    return z

A,B = menu(2,7),menu(3,4)
R = {p:menu(p,2) for p in P}
heads = {}
for (a,X),(b,Y) in product(A.items(),B.items()):
    D = ALL&~(X|Y)
    heads.setdefault(D,[]).append((a,b))
assert (len(A),len(B),len(heads))==(65,61,367)

ready = {}
for D in heads:
    opts = [set(m&D for m in R[p].values()) for p in P]
    if sum(max(m.bit_count() for m in T) for T in opts)<D.bit_count():
        continue
    winners = [T for T in product(*opts) if union(T)==D]
    if winners:
        ready[D] = winners

D0 = bits((10,82,106,126,152,206,368,706,1354))
blocks = tuple(bits(F) for F in
               [(10,206,1354),(82,126,368),(706,),(106,152)])
assert ready=={D0:[blocks]}
assert heads[D0]==[(82,35),(82,62)]
A0 = {p:tuple(a for a,m in R[p].items() if m&D0==g)
      for p,g in zip(P,blocks)}
assert [len(A0[p]) for p in P]==[5,9,18,21]
assert prod(map(len,A0.values()))==17010
print("head pairs / residuals / feasible heads",
      len(A)*len(B),len(heads),heads[D0])

def join(r,m,a,q):
    return r+m*((a-r)*pow(m,-1,q)%q),m*q

def ceildiv(a,b):
    return -((-a)//b)

def first(r,m,lo):
    return r+m*ceildiv(lo-r,m)

def bounded(b,U,order=(19,23,7,11)):
    h,L = join(82,128,b,81)
    lo,hi = ceildiv(1-h,L),(U-h)//L
    nodes,stats = [(0,1)],[]
    for p in order:
        q = p*p
        T = [((a-h)*pow(L,-1,q))%q for a in A0[p]]
        new = []
        for r,m in nodes:
            for a in T:
                s,w = join(r,m,a,q)
                if first(s,w,lo)<=hi:
                    new.append((s,w))
        stats.append((len(nodes)*len(T),len(new)))
        nodes = new
    assert all(L*m==M for r,m in nodes)
    return h,L,lo,hi,stats,sorted(h+L*first(r,m,lo) for r,m in nodes)

cases = [(35,470365010,1983,21597,(45,16,60,428)),
         (62,354074066,7455,17277,(17,115,212,83))]
for b,n,x,y,a in cases:
    h,L,lo,hi,stats,found = bounded(b,n)
    assert found==[n] and n<M
    assert n==H+x*x+y*y and n%128==82 and n%81==b
    assert tuple(n%(p*p) for p in P)==a
    assert all(r in A0[p] for p,r in zip(P,a))
    assert union([A[82],B[b]]+[R[p][r] for p,r in zip(P,a)])==ALL
    print("head, t bounds, tested/retained, minimum, coordinates",
          h,(lo,hi),stats,n,(x,y))

n,p = 1865856338,263
assert n%128==82 and n%81==35 and 0<n<M
assert tuple(n%(q*q) for q in P)==(38,38,41,336)
assert all(n%(q*q) in A0[q] for q in P)
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert val(n-H,p)==1
print("negative control",n,p,val(n-H,p))

