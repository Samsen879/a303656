from math import isqrt, prod
from itertools import product

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def powers(b,H):
    out=[1]
    while out[-1]*b<H:
        out.append(out[-1]*b)
    return out

def lower(H):
    return sorted({x+y for x,y in product(powers(3,H),powers(5,H))
                   if x+y<H})

def legal(r,p,e):
    r%=p**e
    if not r:
        return True
    v=0
    while r%p==0:
        r//=p
        v+=1
    return (e-v==1 or r%4==1) if p==2 else v%2==0

def mask(S,p,e,a):
    return sum(1<<i for i,h in enumerate(S) if not legal(a-h,p,e))

def catalogue(H,S,p,cap):
    best={}
    for e in range(2,cap.bit_length(),1 if p==2 else 2):
        q=p**e
        if q>cap:
            break
        if p==2:
            A={(h+3*(q//4))%q for h in S}
        else:
            m=q//p
            digits={h%m:set() for h in S}
            for h in S+[H]:
                j,r=divmod(h%q,m)
                if r in digits:
                    digits[r].add(j)
            A=set()
            for r,D in digits.items():
                A.update(r+m*j for j in D)
                j=next((j for j in range(p) if j not in D),None)
                if j is not None:
                    A.add(r+m*j)
        for a in sorted(A):
            if legal(a-H,p,e):
                t=mask(S,p,e,a)
                if t:
                    best.setdefault(t,(q,a))
    return [(s,q,a) for s,(q,a) in best.items()
            if all(t==s or t&s!=s or c>q
                   for t,(c,_) in best.items())]

def quota(data,cap,C,D):
    u,v=C.bit_count(),D.bit_count()
    width=(u+1)*(v+1)
    F=[1]+[cap+1]*(width-1)
    for options in data:
        score={}
        for s,q,a in options:
            x,y=(s&C).bit_count(),(s&D).bit_count()
            if q<=cap and (x or y):
                score[x,y]=min(score.get((x,y),cap+1),q)
        if not score:
            continue
        G=F.copy()
        bound=cap//min(score.values())
        for pos,n in enumerate(F):
            if n>bound:
                continue
            i,j=divmod(pos,v+1)
            for (x,y),q in score.items():
                pos1=min(u,i+x)*(v+1)+min(v,j+y)
                G[pos1]=min(G[pos1],n*q)
        F=G
    return F[-1],width

def certify(H,M,hints):
    cap=M-1
    S=lower(H)
    full=(1<<len(S))-1
    C=sum(1<<S.index(h) for h in hints)
    primes=[p for p in range(3,isqrt(cap)+1,4) if prime(p)]
    dyad=catalogue(H,S,2,cap)+[(0,1,0)]
    data=[catalogue(H,S,p,cap) for p in primes]
    hard=[]
    peak=0
    for s,q,a in dyad:
        R=full^s
        b=cap//q
        val,w=quota(data,b,0,R)
        peak=max(peak,w)
        if val<=b:
            hard.append((q,a,val))
            val,w=quota(data,b,R&C,R&~C)
            peak=max(peak,w)
        assert val>b
    return len(S),len(dyad),sorted(hard),peak

def witness(H,n,x,y,rows,M):
    assert n>H and n==H+x*x+y*y
    assert len({p for p,e,a in rows})==len(rows)
    assert prod(p**e for p,e,a in rows)==M
    S=lower(H)
    v=0
    for p,e,a in rows:
        assert prime(p) and (p==2 or p%4==3)
        assert n%p**e==a and legal(a-H,p,e)
        v|=mask(S,p,e,a)
    assert v==(1<<len(S))-1

cases=(
    (248,508032,(),371714,171,585,[(2,7,2),(3,4,5),(7,2,0)]),
    (268,3415104,(6,126,128,134,244),544880,54,736,
     [(2,6,48),(3,2,2),(7,2,0),(11,2,17)]),
)
for H,M,C,n,x,y,rows in cases:
    witness(H,n,x,y,rows,M)
    result=certify(H,M,C)
    if H==248:
        assert result==(20,42,[],21)
    else:
        hard=[(4,1,480249),(16,0,3969),(32,0,3969),(32,16,3969),
              (64,16,3969),(64,48,441),(128,0,3969),(128,96,441),
              (256,224,441)]
        assert result==(21,44,hard,45)
    labels=[(i,j,3**i+5**j) for i,j in product(range(6),range(4))
            if 3**i+5**j<H]
    assert len(labels)==len(lower(H))+1
    assert [(i,j) for i,j,h in labels if h==28]==[(1,2),(3,0)]
    print(H,M,n,result)
