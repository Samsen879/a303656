from collections import defaultdict
from hashlib import sha256
from math import lcm
from catalog import catalogue, peel, sift, factor, order
from anchor import read_base

W13={5,7,11,13,17,23,29,43,67,73,79,97,131}

def digits(H):
    C,T,_=peel(H)
    R=[tuple(map(int,s.split())) for s in open('digits.tsv')]
    R.extend((j,q,e,q-len(U)) for j,q,e,U in reversed(T))
    assert len(R)==446
    B=read_base()
    P=[8*lcm(*(u[0] for u in B.values())),16*lcm(*(u[1] for u in B.values()))]
    I=defaultdict(list)
    for i,(j,q,e,s) in enumerate(R):
        assert s>0
        for v in range(2) if j==2 else [j]:
            assert P[v]%q**e!=0 and (not I[v,q] or I[v,q][-1][0]<e)
            I[v,q].append((e,i))
    return R,I,P

def wings(hi):
    sp=sift(hi)
    for p in range(7,hi+1,2):
        if sp[p] or p in W13:continue
        m=p if p%4==3 else p*p
        fs=factor(p-1,sp)
        a,b=[order(z,p,m,fs) for z in (9,5**18)]
        A,B=[factor(z//p if z%p==0 else z,sp) for z in (a,b)]
        for F,z in ((A,a),(B,b)):
            if z%p==0:F[p]=1
        L=max(A.keys()|B.keys(),default=1)
        if p<L*L:yield p,m,a,b,A,B

def main(H=None):
    if H is None:H,_=catalogue(5_000_000)
    R,I,P=digits(H)
    selected=defaultdict(list)
    h=sha256()
    frozen=full=count=0
    replay=[]
    W=set()
    cutoffs=(29282,1000000,5000000)
    report={}
    def checkpoint(i):
        report[i]=(count, len(W),full,frozen,h.hexdigest())
        print('wing checkpoint',i,*report[i],flush=True)
    for p,m,a,b,A,B in wings(cutoffs[-1]):
        while cutoffs and p>cutoffs[0]:
            checkpoint(cutoffs[0])
            cutoffs=cutoffs[1:]
        count+=1
        assert p not in H and p not in W13
        i=max((i for j,F in enumerate((A,B)) for q,d in F.items()
               for e,i in I[j,q] if e<=d),default=-1)
        if i<0:
            frozen+=1
            if p in (37,47):
                assert (m,a,b)=={37:(1369,333,74),47:(47,23,23)}[p]
                assert P[0]%a==P[1]%b==0
                assert all(pow(z,k,m)==1 and all(pow(z,k//r,m)!=1 for r in F)
                           for z,k,F in ((9,a,A),(5**18,b,B)))
                assert (pow(9,0,m)+pow(5**18,b,m))%m==2
                assert (pow(9,1,m)+pow(5**18,b,m))%m==10
            continue
        j,q,e,s=R[i]
        bnd=q if j==2 else 1
        if (len(selected[i])+1)*bnd>=s:
            full+=1
            continue
        assert all(pow(z,k,m)==1 and all(pow(z,k//r,m)!=1 for r in F)
                   for z,k,F in ((9,a,A),(5**18,b,B)))
        selected[i].append(p)
        replay.append((a,b,i))
        W.add(p)
        h.update(f'{p}\t{m}\t{a}\t{b}\t{i}\n'.encode())
    for i in cutoffs:checkpoint(i)
    # Independently audit all selected rows by actual axis divisibility.
    D=[(j,q**e) for j,q,e,_ in R]
    def reads(a,b,d):
        j,w=d
        return (j!=1 and a%w==0) or (j!=0 and b%w==0)
    for a,b,i in replay:
        assert reads(a,b,D[i])
        assert not any(reads(a,b,d) for d in D[i+1:])
    declines=[(i,s-len(selected[i])*(q if j==2 else 1)) for i,(j,q,e,s) in enumerate(R)]
    assert min(k for _,k in declines)>0
    i=next(i for i,r in enumerate(R) if r==(2,193,1,8079))
    print('q=193 block:',i,'rows',len(selected[i]),'remaining',dict(declines)[i])
    assert 193 in selected[i] and {1931,3089,257,1543,17957}<=W and 47 not in W
    assert report[29282][:4]==(2657,1359,79,1219)
    assert report[1000000][:4]==(66279,19558,4768,41953)
    assert report[5000000]==(295024,53016,34837,207171,
        '99894d3441270b3359e636765f1d7800d2b0b577439eec092110c7d04ec43864')
    print('JOINT PASS:',len(H)+len(W13)+len(W),'rows')
if __name__=='__main__':main()
