from math import isqrt, prod
from itertools import product, combinations

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def powers(b,H):
    a=[1]
    while a[-1]*b<H:
        a.append(a[-1]*b)
    return a

def legal(r,p,e):
    r%=p**e
    if not r:
        return True
    v=0
    while r%p==0:
        r//=p
        v+=1
    return (e-v==1 or r%4==1) if p==2 else v%2==0

def read(H,S,p,q,a):
    e,n=0,q
    while n%p==0:
        n//=p
        e+=1
    assert n==1 and e>=2 and 0<=a<q and legal(a-H,p,e)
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
                s=read(H,S,p,q,a)
                if s:
                    best.setdefault(s,(q,a))
    return sorted(((s,q,a) for s,(q,a) in best.items()
                   if all(t==s or t&s!=s or c>q
                          for t,(c,b) in best.items())),
                  key=lambda z:(z[1],z[2],z[0]))

def fixture(H,M):
    labels=[x+y for x,y in product(powers(3,H),powers(5,H)) if x+y<H]
    S=sorted(set(labels))
    assert len(labels)==len(S)+1 and labels.count(28)==2
    cap=M-1
    dyads=catalogue(H,S,2,cap)+[(0,1,0)]
    data=[(p,catalogue(H,S,p,cap))
          for p in range(3,isqrt(cap)+1,4) if prime(p)]
    return S,cap,dyads,data

def quota(data,cap,R,C):
    D=R^C
    u,v=C.bit_count(),D.bit_count()
    width=(u+1)*(v+1)
    T=[None]*width
    T[0]=(1,())
    for p,options in data:
        score={}
        for s,q,a in options:
            x,y=(s&C).bit_count(),(s&D).bit_count()
            if q<=cap and (x or y):
                score.setdefault((x,y),(q,a))
        if not score:
            continue
        U=T.copy()
        for pos,entry in enumerate(T):
            if entry is None:
                continue
            n,rows=entry
            i,j=divmod(pos,v+1)
            for (x,y),(q,a) in score.items():
                k=min(u,i+x)*(v+1)+min(v,j+y)
                z=n*q
                if z<=cap and (U[k] is None or z<U[k][0]):
                    U[k]=z,rows+((p,q,a),)
        T=U
    return T[-1],width

def evidence(H,S,cap,q,a,rows):
    full=(1<<len(S))-1
    R=full if q==1 else full^read(H,S,2,q,a)
    assert len({p for p,z,b in rows})==len(rows)
    masks=[]
    for p,z,b in rows:
        assert p%4==3 and prime(p)
        masks.append(read(H,S,p,z,b))
    assert q*prod(z for p,z,b in rows)<=cap
    d={1<<i:(sum(bool(m>>i&1) for m in masks)-1) if R>>i&1 else 0
       for i in range(len(S))}
    return d,sum(d.values())

def choose(H,S,cap,dyads,data,k):
    bits=[1<<i for i in range(len(S))]
    candidates=[c for j in range(k+1) for c in combinations(bits,j)]
    full=sum(bits)
    hard=[]
    portfolio=[]
    peak=trials=queries=0

    def cut(q,a,fake):
        rows=fake[1]
        d,D=evidence(H,S,cap,q,a,rows)
        out=[C for C in candidates if not 0<=sum(d[b] for b in C)<=D]
        if len(out)<len(candidates):
            portfolio.append((q,a,rows,len(candidates)-len(out)))
        return out

    for s,q,a in dyads:
        R=full^s
        fake,w=quota(data,cap//q,R,0)
        peak=max(peak,w)
        if fake is not None:
            hard.append((R,q,a))
            candidates=cut(q,a,fake)
    while candidates:
        trials+=1
        C=sum(candidates[0])
        for R,q,a in hard:
            fake,w=quota(data,cap//q,R,C&R)
            peak=max(peak,w)
            queries+=1
            if fake is not None:
                out=cut(q,a,fake)
                assert len(out)<len(candidates)
                candidates=out
                break
        else:
            return C,(len(dyads),len(hard),peak,trials,queries),portfolio
    return None,(len(dyads),len(hard),peak,trials,queries),portfolio

def verify(S,cap,dyads,data,C):
    full=(1<<len(S))-1
    for s,q,a in dyads:
        R=full^s
        v,_=quota(data,cap//q,R,0)
        if v is not None:
            assert quota(data,cap//q,R,R&C)[0] is None

def witness(H,S,n,x,y,rows,M):
    assert H+x*x+y*y==n
    assert len({p for p,q,a in rows})==len(rows)
    assert prod(q for p,q,a in rows)==M
    covered=0
    for p,q,a in rows:
        assert (p==2 or p%4==3) and prime(p) and n%q==a
        covered |= read(H,S,p,q,a)
    assert covered==(1<<len(S))-1

cases=(
    (730,2032128,2,[6,126],870890,128,924,
     [(2,512,490),(3,81,59),(7,49,13)],(62,5,42,2,6),6),
    (268,3415104,5,[6,126,128,134,244],544880,54,736,
     [(2,64,48),(3,9,2),(7,49,0),(11,121,17)],
     (44,9,45,11,27),12),
)
for H,M,k,expected,n,x,y,rows,stats,np in cases:
    S,cap,dyads,data=fixture(H,M)
    witness(H,S,n,x,y,rows,M)
    C,found,P=choose(H,S,cap,dyads,data,k)
    R=sum(1<<S.index(h) for h in expected)
    assert (C,found,len(P))==(R,stats,np)
    verify(S,cap,dyads,data,C)
    print(H,len(S),M,n,"focus",expected,"stats",found,"trades",len(P))
    if H==730:
        bad=[
            (32,26,((3,9,2),(7,49,1),(11,121,18)),23),
            (128,90,((3,81,20),(7,49,12)),4),
            (256,130,((3,81,20),(7,49,11)),2),
        ]
        Z,stats1,portfolio=choose(H,S,cap,dyads,data,1)
        assert Z is None and portfolio==bad
        C=[()]+[(1<<i,) for i in range(len(S))]
        for q,a,rows,killed in bad:
            d,D=evidence(H,S,cap,q,a,rows)
            V=[F for F in C if not 0<=sum(d[b] for b in F)<=D]
            assert len(C)-len(V)==killed
            C=V
        assert not C
        print("Singleton obstruction",[(q,a,k) for q,a,r,k in bad])
