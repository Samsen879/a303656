from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import prod

from crt_gate import row,stripes
from guarded74 import G,B,S,PH0,legal,scorer

MIX={41:((0,1,6),(0,6,7)),118:((1,3,6),(3,6,7))}
STATES={34:(131,),41:(9,128),109:(70,),118:(87,128),130:(42,)}

def columns(n):
    U=legal(PH0,n)
    # Admit x=4 in the adverse test, which enlarges the column set.
    return tuple(D for k in range(1,len(U)+1) for D in combinations(U,k))

def vector(D,ledger):
    score=scorer(ledger,PH0)
    den,cols=G.profiles(PH0,D)
    for f,(loss,i,j) in G.states(PH0).items():
        for t,(delta,H) in enumerate(cols):
            cap=F(max(G.dot(g,f) for g in H),den*3125)
            yield (i,j,t),score(loss,delta,cap)

def literal(ledger,D,ts,pair=None):
    a,b=G.MIX
    domain=sum(1<<(x*b+y) for x,y in product(range(a),range(b)) if x%9 in D)
    den=domain.bit_count()
    bins=stripes(G.MIX,G.SEP)
    masks=row(G.MIX,163,*PH0)
    peak=max((domain&m).bit_count() for m in masks)
    f=(3000,2375,2375,2375,3000)
    assert G.states(PH0)[f]==(2675,10,0)
    U,V=(row(G.MIX,p,*PH0) for p in G.PAIR)
    pairs=({(i|j)&domain for i,j in product(set(U),set(V))} if pair is None
           else {(U[pair[0]]|V[pair[1]])&domain})
    score=scorer(ledger,PH0)
    out=[]
    for t in ts:
        remain=domain&~masks[t]
        num=max(sum(w*(h&remain&k).bit_count() for w,k in zip(f,bins))
                for h in pairs)
        out.append(score(2675,F(peak-(domain&masks[t]).bit_count(),den),
                         F(num,den*3125)))
    return tuple(out)

def dual(A,left,right):
    a,b=A[left]
    c,d=A[right]
    w=F(d-b,a-b-c+d)
    assert 0<w<1
    value=max(w*x+(1-w)*y for x,y in A.values())
    assert value==w*a+(1-w)*b==w*c+(1-w)*d
    return value,w

def residual():
    menus={n:columns(n) for n in STATES}
    assert all(len(D)==31 for D in menus.values())
    V=tuple(sorted(set().union(*map(set,menus.values()))))
    assert len(S)==68
    label=lambda p,x,y:(pow(3,1+2*x,p)+pow(5,18*y,p))%p
    f=tuple(sum(label(11,x,y)!=10 and label(151,x,y)!=0
                for x in range(r,125,5) for y in range(125)) for r in range(5))
    assert f==(3000,2375,2375,2375,3000)
    frozen=G.ledger(PH0,[(None,V)],B.PACK)
    certified={}
    for n,ts in STATES.items():
        C={D:literal(frozen[D],D,ts) for D in menus[n]}
        if n in MIX:
            Ds=MIX[n]
            assert all(set(D)<=set(legal(PH0,n))-{4} for D in Ds)
            assert Counter(x%3 for x in Ds[0])==Counter(x%3 for x in Ds[1])
            A,B0=(dict(vector(D,frozen[D])) for D in Ds)
            assert A.keys()==B0.keys() and len(A)==48411
            for D,R in zip(Ds,(A,B0)):
                assert C[D]==tuple(R[10,0,t] for t in ts)
            value,w=dual(C,*Ds)
            best=min((max(A[s],B0[s]),s) for s in A)
            assert best[0]>0 and max(min(v) for v in C.values())<0
            if n==118:
                assert (min(A.values()),min(B0.values()))==(-1328204545,-4387521508)
                half=min((F(A[s]+B0[s],2),s) for s in A)
                assert half==(F(132436859,2),(10,0,43))
                a,b=C[Ds[0]]
                c,d=C[Ds[1]]
                x=F(d-c,a-b-c+d)
                assert 0<x<1 and min(x*A[s]+(1-x)*B0[s] for s in A)==value
                print('118 half',half,'exact optimal left weight',x,flush=True)
            else:
                assert value==F(-12793585245668507925,11696325847)
            certified[n]=(best[0],Ds)
            print('statewise',n,Ds,best,flush=True)
        else:
            value=max(v[0] for v in C.values())
            w=F(1)
            assert value=={34:-2131906219,109:-2695068689,130:-3409035437}[n]
            pair=(13,31) if n==34 else (22,185)
            bound=max(literal(frozen[D],D,ts,pair)[0] for D in menus[n] if 4 not in D)
            assert bound==value
            P=(133,11,151,163,31,271,251,2251)
            r=(n,10,0,ts[0],*pair,209,0)
            modulus=prod(P)
            N=sum(a*(modulus//p)*pow(modulus//p,-1,p)
                  for a,p in zip(r,P))%modulus
            assert tuple(N%p for p in P)==r
            print('common pair',n,pair,bound,'native target',N,flush=True)
        print('dual',n,ts,w,value,flush=True)
    return certified

if __name__=='__main__':
    residual()
