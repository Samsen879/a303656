from ast import FunctionDef, Module, parse
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise, product
from math import ceil, prod
from pathlib import Path

pre = (7,19,31,11,71)
panel = (43,127,211,631,883)
marks = (43,127,883,211,631)
# The matching choice affects the sparse lower bound. Keep that finite combinatorial input,
# and independently rebuild all survivor sets, intersections, grouped moments and scores.
src = Path("sources/pr-1465/five.py")
owners_body = next(a for a in parse(src.read_text()).body
                   if isinstance(a,FunctionDef) and a.name=="owners")
ns={"combinations":combinations}
exec(compile(Module(body=[owners_body],type_ignores=[]),src.name,"exec"),ns)
owners=ns["owners"]

@cache
def tags(c,d,p,vn):
    a=[pow(3,c+2*u,p) for u in range(315)]
    b=[pow(5,d+18*v,p) for v in range(vn)]
    return tuple(tuple((x+y)%p for y in b) for x in a)

def live(c,d,seed):
    grids=[tags(c,d,p,5) for p in pre]
    ts=[seed%p for p in pre]
    return [(u,v) for u,v in product(range(315),range(5))
            if all(a[u][v]!=t for a,t in zip(grids,ts))]

def phase(seed):
    options=[]
    for c,d in product(range(2),range(18)):
        x=(seed-3**c-5**d)%8
        if x not in (0,1,2,4,5):
            continue
        t=(seed-5**d)%27
        if t%3==0 and t not in (9,18):
            continue
        survivor=live(c,d,seed)
        options.append((-len(survivor),c,d,survivor))
    return min(options)

def proj(t,I):
    return tuple(t[i] for i in I)

def exact_variance(H,marks):
    dims=range(len(marks))
    n=sum(H.values())
    answer=F(0)
    for r in range(len(marks)+1):
        for I in combinations(dims,r):
            hist=Counter()
            for t,w in H.items():
                hist[proj(t,I)]+=w
            factor=prod(F(p*(1 if i in I else p-2),(p-1)**2) for i,p in enumerate(marks))
            answer+=factor*F(sum(x*x for x in hist.values()),n*n)
    return answer-1

def sparse(H,ps,V,ell):
    owner=owners(len(ps))
    n=sum(H.values())
    b=1+V/(1-ell)
    U=prod(F(p,p-1) for p in ps)
    u=U/n
    scale,zero,den=u.numerator*b.denominator,b.numerator*u.denominator,u.denominator*b.denominator
    dims=tuple(range(len(ps)))
    even=tuple(I for r in range(2,len(ps)+1,2) for I in combinations(dims,r))
    assert len(set(owner.values()))==len(owner) and all(set(J)<set(I) for I,J in owner.items())
    def complement(I):
        return tuple(i for i in dims if i not in I)
    @cache
    def intersections(I):
        out=Counter()
        for t,w in H.items():
            out[proj(t,I)]+=w
        return out
    A=[[intersections((i,))[(z,)] for z in range(p)] for i,p in enumerate(ps)]
    marginal=[Counter(a) for a in A]

    @cache
    def sums(I):
        out=Counter({0:1})
        for i in I:
            nxt=Counter()
            for a,b in product(out.items(),marginal[i].items()):
                nxt[a[0]+b[0]] += a[1]*b[1]
            out=nxt
        return tuple(sorted(out.items()))

    @cache
    def moment(mass,I):
        pos=[(max(0,scale*(mass-t)-zero),w) for t,w in sums(I)]
        return sum(w*x*x for x,w in pos),sum(w*x*x*x for x,w in pos)

    total=list(moment(n,dims))
    def replace(mass,old,new,hidden):
        a,b=moment(mass+old,hidden),moment(mass+new,hidden)
        for j in range(2):
            total[j]+=b[j]-a[j]
    for I in even:
        for t,w in intersections(I).items():
            mass=n-sum(A[i][z] for i,z in zip(I,t))
            replace(mass,0,w,complement(I))
    for I,J in owner.items():
        positions=tuple(I.index(j) for j in J)
        for t,w in intersections(I).items():
            h=intersections(J)[proj(t,positions)]
            assert w<=h
            mass=n-sum(A[i][z] for i,z in zip(I,t))
            replace(mass,h,h-w,complement(I))
    z2,z3=(F(t,prod(ps)*den**r) for t,r in zip(total,(2,3)))
    return (1-ell/b)*z2/(ell*b*b)+z3/(b**3*U)

def upper_score(gap,V,ell,k):
    m=F(k,1575)/prod(F(p-1,p) for p in pre)
    K5=F(15007470831624601,14371504259765625)/prod(
        1+F(p-(7-j),p*p*(6-j)) for j,p in enumerate(panel))
    c,d,e=(F(a,10**24) for a in (
        271772074279126736580,759407019371064967,291803558458345998))
    alpha,beta=e/(1-e),(c-d)/(1-e)
    b=1+V/(1-ell)
    J=K5*(1+V/(ell*b)-gap)/m
    U=F(7,4)*m
    x=(U-m)/(U*J-1)
    w=(U-m)/(U-x)
    f=lambda y:1-1/(1+alpha+beta/y)
    return ceil((w*f(x)+(1-w)*f(U))*10**20)

for d in range(1,9):
    for bits in product((0,1),repeat=d):
        chosen=[i for i,b in enumerate(bits) if b]
        edges=sum(bits[i] and bits[j] and not any(bits[i+1:j])
                  for i,j in combinations(range(d),2))
        assert edges==len(list(pairwise(chosen)))==max(0,sum(bits)-1)
        assert 1-sum(bits)+edges==int(not chosen)

cases=((566731091,11,(0,5),2334244403,2336877449,61176304),
       (511407899,35,(0,3),2470820420,2473689351,66212761),
       (657836027,35,(0,9),2470817933,2473687093,66218046))
for seed,sl,expected,c4,c5,gain in cases:
    neg,c,d,sites=phase(seed)
    assert seed%216==sl and (c,d)==expected
    grids=[tags(c,d,p,35) for p in marks]
    H=Counter(tuple(g[u][v+5*j] for g in grids) for u,v in sites for j in range(7))
    n=sum(H.values())
    peaks=[max(Counter(z for row in g for z in row).values()) for g in grids]
    ell=(1-sum(min(F(1,7),F(h,n)) for h in peaks))/prod(F(p-1,p) for p in marks)
    V=F(85488999,10**12) if seed==566731091 else exact_variance(H,marks)
    q4=[]
    for I in combinations(range(5),4):
        H4=Counter()
        for t,w in H.items():
            H4[proj(t,I)]+=w
        q4.append(sparse(H4,proj(marks,I),V,ell))
    q5=sparse(H,marks,V,ell)
    assert q5>max(q4)
    assert (max(q4)*10**15//1,q5*10**15//1,
            upper_score(max(q4),V,ell,-neg)-upper_score(q5,V,ell,-neg))==(c4,c5,gain)
    print(seed,sl,(c,d),-neg,c4,c5,gain,flush=True)
    if seed==566731091:
        target=(1,32,704,9,334)
        edges=singleton=survivors=0
        for row,w in H.items():
            hits=[i for i in range(5) if row[i]==target[i]]
            singleton+=len(hits)*w
            edges+=sum(w for i,j in pairwise(hits))
            survivors+=w*(not hits)
        assert (n,singleton,edges,survivors)==(9387,388,42,9041)
        assert n-singleton+edges==survivors
        print("Adjacent hits reproduce 9387-388+42=9041",flush=True)
