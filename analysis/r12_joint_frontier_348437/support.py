from collections import Counter,defaultdict
from hashlib import sha256
from math import lcm,prod
import sys
from catalog import peel,verify_trace,sift,factor

Y=5_000_000
W13={5,7,11,13,17,23,29,43,67,73,79,97,131}
P0=14313820977786159949514260155877218653109836317364232438000000
Q0=1590424553087351105501584461764135405901092924151581382000000

def digest(S,R):
    return sha256(''.join(f'{p}\t{R[p][1]}\t{R[p][2]}\n' for p in sorted(S)).encode()).hexdigest()

def support():
    R={p:(m,a,b,q,e) for p,m,a,b,q,e in (
        map(int,s.split()) for s in open('catalogue.tsv'))}
    assert len(R)==348511
    s=sift(Y)
    H={p:(m,a,b,factor(a,s),factor(b,s))
        for p,(m,a,b,q,e) in R.items() if p>=q*q}
    assert len(H)==53474 and all(H[p][0]==p and p%4==3 for p in H)
    assert digest(H,R)=='8e00fd00756d7922f438c46678125ee463a466b6a85080458601c612cde4a6ac'
    C,T,_=peel(H)
    verify_trace(H,C,T)
    assert len(C)==23793 and digest(C,R)=='7911b950a40d170406f4969daac4eb55edcbc4e8df4564f6581b2981883794b6'
    A=set(C)
    D=[]
    for j,q,e,z in reversed([tuple(map(int,s.split())) for s in open('digits.tsv')]):
        axes=(0,1) if j==2 else (j,)
        assert all(max(H[p][3+k].get(q,0) for p in A)==e for k in axes)
        U={p for p in A if any(H[p][3+k].get(q,0)==e for k in axes)}
        D.append((j,q,e,U,z))
        A-=U
    assert len(A)==9812 and digest(A,R)=='76513661c9dcd24a2665b0aa2130ed9597fd7d8cb2e44e04656d3c84ab6fd668'
    low=[]
    for q,size in [(109,444),(113,469),(107,464),(103,453)]:
        U={p for p in A if any(a%q==0 for a in R[p][1:3])}
        assert len(U)==size and all(R[p][1]%(q*q)!=0 and R[p][2]%(q*q)!=0 for p in U)
        low.append((2,q,1,U,None))
        A-=U
    assert len(A)==7982 and digest(A,R)=='f555dd7b511d6584030dd227a7d626f1dc4f7be2f3a59be79cc796d8bf087a67'
    P,Q=(lcm(128,*(R[p][j] for p in A)) for j in (1,2))
    assert P==P0==9*Q==9*Q0 and Q==Q0
    assert all(P%R[p][1]==Q%R[p][2]==0 for p in W13)
    J=set().union(*(S for j,q,e,S in T if q==311))
    tmp={p for p in H if R[p][3]==311}
    assert len(J)==310 and sorted(J-tmp)==[194687,591523,985871]
    assert sorted(tmp-J)==[2792159,3314639,4926863]
    order=list(reversed(D+low))+[(2,311,1,J,None)]
    W=defaultdict(set)
    for p,(_,a,b,q,e) in R.items():
        if p not in H and p not in W13:
            W[q].add(p)
    assert all(R[p][4]==1 for q,U in W.items() for p in U)
    newq={q for j,q,e,U,z in order if j==2 and e==1}
    assert newq=={q for q in W if 101<q<=317}
    stable,fresh=0,0
    stage=[]
    live=A|W13
    M,N=P,Q
    for j,q,e,U,z in order:
        axes=(0,1) if j==2 else (j,)
        assert all((M,N)[k]%(q**e) for k in axes)
        B=W[q] if q in newq and j==2 and e==1 else set()
        assert all(any(R[p][1+k]%(q**e)==0 for k in axes) for p in B)
        assert not live&(U|B)
        if B and z is not None and z-q*len(B)>0:
            stable+=len(B)
            stage.append((q,'simple',len(U),len(B),z-q*len(B)))
        elif B:
            fresh+=len(B)
            stage.append((q,'redo',len(U),len(B),z))
        live|=U|B
        M=lcm(M,*(R[p][1] for p in U|B))
        N=lcm(N,*(R[p][2] for p in U|B))
        if q in (103,107,109,113):
            assert (M,N)==tuple(a*q for a in (P,Q))
            P,Q=M,N
    J_count=0
    for j,q,e,U in reversed(T):
        if q==311:continue
        assert (M,N)[j]%q**e and not set(U)&live and len(U)<q
        M=lcm(M,*(R[p][1] for p in U))
        N=lcm(N,*(R[p][2] for p in U))
        live.update(U)
        J_count+=1
    assert J_count==402
    glow=set().union(*(U for q,U in W.items() if 101<q<=317))
    assert live==set(H)|W13|glow and len(glow)==444
    # Project to low max-index rows and rebuild all high indices afresh.
    live={p for p in live if R[p][3]<=317}
    M,N=(lcm(v,*(R[p][j] for p in live)) for j,v in ((1,P0),(2,Q0)))
    ready=defaultdict(set)
    F=set(H)|W13|set().union(*(U for q,U in W.items() if 101<q<=2213))
    assert len(F)==66260 and max(R[p][3] for p in H)==2213
    assert all(R[p][3]>317 for p in F-live)
    for p in F-live:
        _,a,b,q,e=R[p]
        k=q**e;i=0 if a%k==0 else 1
        ready[q,e,1-i].add(p)
    depth=[]
    for (q,e,j),U in sorted(ready.items()):
        i=1-j
        assert (M,N)[i]%q**e and len(U)<q
        M=lcm(M,*(R[p][1] for p in U))
        N=lcm(N,*(R[p][2] for p in U))
        live|=U
        depth.append((q-len(U),q,e,i,len(U)))
    assert live==F and len(depth)==336 and min(depth)==(1,337,1,0,336)
    def h(q):
        e=1
        while 2*q**(e+1)<=Y:e+=1
        return e
    B={p for p in F if R[p][3]<=101 or R[p][4]<h(R[p][3])}
    assert len(B)==58496 and len((F-B)&H.keys())==2246
    M,N=(lcm(v,*(R[p][j] for p in B)) for j,v in ((1,P0),(2,Q0)))
    for q in {r[3] for r in R.values() if 101<r[3]<=2213}:
        if q%2:assert M%q**h(q) and N%q**h(q)
    U=set(H)|W13|{p for p,(_,a,b,q,e) in R.items() if q>101 and q%2 and p<2*q**(e+1)}
    rem=sorted(R.keys()-U)
    assert len(U)==348431 and len(U-H.keys()-W13)==294944
    assert len(rem)==80 and max(rem)==9091 and all(P0%R[p][1]==Q0%R[p][2]==0 for p in rem)
    primeprod=prod(p for p in R if p<=101)*6
    assert lcm(*(R[p][1] for p in rem))==90*primeprod
    assert lcm(*(R[p][2] for p in rem))==5*primeprod
    # Native frozen boundary and released old high-digit countercontrol.
    p=5062103
    assert all(p%d for d in range(2,2250)) and p<2*139**3
    t=2531051
    for z in (9,5**18):
        assert pow(z,t,p)==1 and all(pow(z,t//r,p)!=1 for r in (131,139))
    assert R[347779][1:3]==(173889,19321) and R[22271][1:3]==(11135,11135)
    for j in (1,2):
        assert lcm(R[347779][j],R[22271][j])%t==0
    x,y=P0,lcm(Q0,t)
    assert (pow(9,x,p)+pow(5**18,y,p))%p==969766
    assert R[37][:3]==(1369,333,74) and P0%333==Q0%74==0

    return R,W,order,stage,rem,stable,fresh

if __name__=='__main__':
    R,W,order,stage,rem,stable,fresh=support()
    if sys.argv[1:]==['--emit']:
        for j,q,e,U,z in order:
            B=W[q] if j==2 and e==1 else set()
            if not B or z is not None and z-q*len(B)>0:continue
            for p in sorted(U|B):
                m,a,b,_,_=R[p]
                if m==p and a%q==b%q==0:print(q,p,a,b)
    else:
        print('native counts PASS; gap:',rem)
        print('simple, exact:',stable,fresh)
        print(stage)
