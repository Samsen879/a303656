"""Exact rank-run sharing across head signatures; Python 3.10+ stdlib."""
from bisect import bisect_left
from collections import defaultdict
from itertools import product
from math import factorial, gcd, isqrt, prod


def need(ok):
    if not ok:
        raise ValueError("invalid chart, rank certificate, or result")


def divide(a,b):
    need(b>0 and a%b==0)
    return a//b


def height(K,S,lo,hi):
    def cap(h):
        T=2*h-K
        if T<2*S:
            return []
        z=isqrt(T*T-4*S*S)
        a,b=1+isqrt((T-z+1)//2-1),min(S,isqrt((T+z)//2))
        return [(a,b)] if a<=b else []
    outer,inner=cap(hi),cap(lo-1)
    if not outer or not inner:
        return outer
    a,b=outer[0]
    l,r=inner[0]
    return [(x,y) for x,y in ((a,l-1),(r+1,b)) if x<=y]


def cheapest(stock,entries):
    need(type(stock) is int and stock>0)
    vals={}
    for v,cost in entries:
        need(type(v) is int and type(cost) is int and v>0 and stock%v==0 and cost>=0)
        vals[v]=min(vals.get(v,cost),cost)
    return vals


def ranks(points,values,proof=None):
    """Consecutive endpoint runs, each with one common lower-bound rank."""
    if proof is None:
        proof=[]
        for j,x in enumerate(points,1):
            k=bisect_left(values,x)
            if proof and proof[-1][1]==k:
                proof[-1]=(j,k)
            else:
                proof.append((j,k))
    out={}
    i,prev=0,-1
    for j,k in proof:
        need(type(j) is int and type(k) is int and i<j<=len(points) and prev<k<=len(values))
        need((k==0 or values[k-1]<points[i]) and
             (k==len(values) or points[j-1]<=values[k]))
        out.update((x,k) for x in points[i:j])
        i,prev=j,k
    need(i==len(points))
    return out,proof


def share(A,minus,S,TL,left,TR,right,lo,hi,M,heads,budget,proof=None):
    """Menus are (exact positive divisor, cost) pairs of the named stocks."""
    need(all(type(x) is int for x in (A,S,TL,TR,lo,hi,M,budget)) and
         min(A,S,TL,TR,M)>0 and S%(TL*TR)==0 and 0<=lo<=hi and budget>=0)
    need(all(type(h) is int and 0<=h<M for h in heads))
    m=2*M
    heads={2*h for h in heads}
    L=cheapest(TL,left)
    R=cheapest(TR,right)
    rows=[]
    for a,c in sorted(cheapest(A,minus).items()):
        K=a*a+divide(A,a)**2
        if c<=budget and K+2*S<=2*hi:
            rows.append((a,c,K,height(K,S,lo,hi)))
    values=defaultdict(list)
    for v,c in sorted(R.items()):
        values[c].append(v)
    joint={}
    for c,vs in values.items():
        bag=defaultdict(list)
        for i,v in enumerate(vs):
            bag[(v*v%m,divide(TR,v)**2%m)].append(i)
        joint[c]=bag

    if proof is not None:
        need(type(proof) is list)
    ledger,hits=[],{}
    naively=0
    for x,c0 in sorted(L.items()):
        X,Y=x*x%m,divide(S,x*TR)**2%m
        for c1,vs in sorted(values.items()):
            windows=[]
            for a,c,K,slabs in rows:
                if c+c0+c1>budget:
                    continue
                for l,h in slabs:
                    low,high=(l+x-1)//x,1+h//x
                    if low<high:
                        windows.append((a,c,K,low,high))
            if not windows:
                continue
            points=sorted({t for row in windows for t in row[-2:]})
            run=None
            if proof is not None:
                need(len(ledger)<len(proof))
                px,pc,run=proof[len(ledger)]
                need((px,pc)==(x,c1) and type(run) is list)
            Rk,run=ranks(points,vs,run)
            ledger.append((x,c1,run))
            naively+=2*len(windows)
            colored=defaultdict(list)
            for (u,v),indices in joint[c1].items():
                colored[(X*u+Y*v)%m].extend(indices)
            for inds in colored.values():
                inds.sort()
            for a,c,K,l,h in windows:
                i,j=Rk[l],Rk[h]
                for color,inds in colored.items():
                    if (K+color)%m not in heads:
                        continue
                    for k in inds[bisect_left(inds,i):bisect_left(inds,j)]:
                        d=x*vs[k]
                        z=K+d*d+divide(S,d)**2
                        need(z%2==0 and lo<=z//2<=hi and z%m in heads)
                        key=(a,d,z//2)
                        cost=c+c0+c1
                        hits[key]=min(hits.get(key,cost),cost)
    need(proof is None or len(proof)==len(ledger))
    return hits,ledger,(naively,sum(len(r) for _,_,r in ledger))


def family(k):
    """k pairs of coprime close factors with a fixed orientation."""
    L=factorial(2*k)
    q=[1+(4*k+i)*L for i in range(1,2*k+1)]
    need(all(gcd(x,y)==1 for i,x in enumerate(q) for y in q[:i]))
    pairs=list(zip(q[2::2],q[3::2]))
    def menu(ps,core=1):
        return [(core*prod(z),0) for z in product(*ps)]
    A=prod(q)
    rows=menu(pairs,q[0])
    heads={a*a+divide(A,a)**2 for a,_ in rows}
    need(len(heads)==len(rows))
    B=2*A-1
    cut=len(pairs)//2
    lp,rp=pairs[:cut],pairs[cut:]
    TL=q[0]*prod(prod(p) for p in lp)
    TR=prod(prod(p) for p in rp)
    return (A,rows,A,TL,menu(lp,q[0]),TR,menu(rp),B+1,
            isqrt(2*B*B+25),3*A,heads,0)


def brute(c):
    A,minus,S,TL,left,TR,right,lo,hi,M,heads,budget=c
    got={}
    for (a,i),(x,j),(v,k) in product(minus,left,right):
        d=x*v
        z=a*a+(A//a)**2+d*d+(S//d)**2
        if i+j+k<=budget and z%2==0 and lo<=z//2<=hi and z//2%M in heads:
            key=(a,d,z//2)
            got[key]=min(got.get(key,i+j+k),i+j+k)
    return got


def replay():
    c=family(9)
    hits,p,counts=share(*c)
    need(share(*c,p)[0]==hits==brute(c))
    need(counts==(8192,32) and len(p)==16 and
         all([rank for _,rank in r]==[0,16] for _,_,r in p))
    need(len(hits)==256 and {a for a,d,U in hits if a==d}=={a for a,_ in c[1]})
    need(len({U%c[-3] for a,d,U in hits})==256)
    KE=sorted((a*a+(c[0]//a)**2,a) for a,_ in c[1])
    need((KE[0][1],KE[1][1],(KE[0][0]+KE[1][0])//2) not in hits)
    print("family",len(c[1]),"distinct signatures;",len(hits),"physical hits;",counts,
          "separate endpoint brackets versus shared runs")

    A,S,B=10100,96,10500
    b=(A,[(100,0)],S,32,[(32,0)],3,[(1,0),(3,0)],B+1,
       isqrt(2*B*B+25),8,{1},0)
    h,p2,_=share(*b)
    need(share(*b,p2)[0]==h==brute(b)=={(100,32,10617):0})
    need(share(*b[:-2],{5},0)[0]=={(100,96,14709):0})
    print("nonunit: d=32 and 96, same residue 0 mod 16, exact U=10617 and 14709")
    x,cost,r=p[0]
    for bad in (p[:-1],[(x,cost,[(r[0][0],1),r[1]])]+p[1:]):
        try:
            share(*c,bad)
        except ValueError:
            pass
        else:
            raise ValueError("accepted dropped or false rank run")
    print("rank mutations rejected")


if __name__=="__main__":
    replay()
