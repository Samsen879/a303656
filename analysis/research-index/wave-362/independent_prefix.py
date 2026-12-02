"""Direct original-label checks and signed availability at selected prefix moduli."""
from bisect import bisect_right
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from sys import path

ROOT=Path(__file__).resolve().parent
path.insert(0,str(ROOT/'sources/2854'))
from frozen_input import frozen_score
from pair_input import kernel_numerator
import prefix_arithmetic as published

H=2**32
MODULI=(1,9,16,25,4093)
TAGS=sorted({(3**i+5**j)%120 for i in range(1,5) for j in range(1,3)})
GROUPS=tuple((TAGS.index((3**(i or 4)+5**(j or 2))%120),(3**i+5**j)%120)
             for i in range(5) for j in range(3))

def group(c,d):
    return 3*(0 if c==0 else 1+(c-1)%4)+(0 if d==0 else 1+(d-1)%2)

def powers(base,U):
    vals=[1]
    while vals[-1]*base<=U: vals.append(vals[-1]*base)
    return vals

def axes(U):
    return powers(3,U),powers(5,U)

def availability(L,U,s):
    return max(0,U-max(L,s-1))

def duplicates(A,B,U):
    # Every positive equality gap on the 5-axis forces exactly one initial
    # 3-exponent from its 3-adic valuation, then a 3-power by table lookup.
    lookup={a:i for i,a in enumerate(A)}
    result=[]
    for k in range(1,len(B)):
        q=B[k]-1
        c=0
        while q%3==0:
            c+=1
            q//=3
        for d in range(len(B)-k):
            j=lookup.get(1+q*B[d])
            if j is not None and c+j<len(A) and c<len(A) and A[c]+B[d+k]<=U:
                s=A[c]+B[d+k]
                assert s==A[c+j]+B[d] and j>0
                result.append((c,d+k,c+j,d,s))
    return result

def hist(L,U,r,A,B):
    base,one,terminal=([[0]*r for _ in range(15)] for _ in range(3))
    counts,totals,low,low_totals,avail=([0]*15 for _ in range(5))
    lost,edge=[],[]
    W=U-L
    ar,br=([a%r for a in xs] for xs in (A,B))
    awal,bwal=([H*a//W for a in xs] for xs in (A,B))
    TH=L+1+(W//2**14 if L==0 else 0)
    for c,a in enumerate(A):
        length=bisect_right(B,U-a)
        remaining=bisect_right(B,L-a)
        first=bisect_right(B,TH-a)
        lost+= [(c,d) for d in range(length,len(B))]
        for d in range(length):
            g=group(c,d)
            z=(ar[c]+br[d])%r
            s=a+B[d]
            counts[g]+=1
            totals[g]+=s
            if d<remaining:
                low[g]+=1
                low_totals[g]+=s
            avail[g]+=availability(L,U,s)
            base[g][z]+=1
            one[g][z]+=awal[c]+bwal[d] if not L else H*max(0,s-L-1)//W
            if d>=first:
                edge.append((c,d,s,g,z))
                terminal[g][z]+=1
    return base,one,terminal,counts,totals,low,low_totals,avail,lost,edge

def vp(r,p):
    n=0
    while r%p==0:
        r//=p
        n+=1
    return n

def weights(r):
    b,j,k=(vp(r,p) for p in (2,3,5))
    assert b==0 or b>=4
    assert j!=1 and k!=1
    return ((min(b,4),min(j,2),min(k,2)),F(3,8*r) if b else F(1,16*r))

def pair_kernel(r,gi,gj):
    typ,w=weights(r)
    x,s=GROUPS[gi]
    y,t=GROUPS[gj]
    return w*F(kernel_numerator(*typ,8,s,t),720)

def components(L,U,r,HIST,score,repeats):
    # Sum all ordered group pairs directly, without triangular packing.
    base,one,term,counts,_,_,_,avail,_,edges=HIST
    W=U-L
    N=sum(counts)
    C=M=E=plus=minus=tp=tm=mass=F()
    for g,k in product(range(15),repeat=2):
        a=pair_kernel(r,g,k)
        sg=score[GROUPS[g][0]][GROUPS[k][0]]
        b=sum(x*y for x,y in zip(base[g],base[k]))*a
        q=sum(x*y for x,y in zip(term[g],term[k]))*a
        C+=b*sg
        mass+=b*abs(sg)
        M+=sum(x*y for x,y in zip(one[g],base[k]))*a*sg/H
        plus+=b*max(sg,0)
        minus+=b*max(-sg,0)
        tp+=q*max(sg,0)
        tm+=q*max(-sg,0)
        if g==k: E+=F(avail[g],W)*a*sg
    for c,d,cp,dp,s in repeats:
        g,k=group(c,d),group(cp,dp)
        E+=2*F(availability(L,U,s),W)*pair_kernel(r,g,k)*score[GROUPS[g][0]][GROUPS[k][0]]
    center=C-2*M-E
    e=F(1,H) if L else F(2,H)+F(1,W)
    eta=F(0) if L else F(1,2**14)
    return tuple(x/N**2 for x in (center-2*e*mass-eta*minus-tm,center+2*e*mass+eta*plus+tp,C,center,E))

def original_check(L,U,score,repeats):
    g=published.Grid(L,U)
    A,B=axes(U)
    assert (A,B)==(g.a,g.b)
    assert GROUPS==published.GROUPS
    for r in MODULI:
        result=hist(L,U,r,A,B)
        base,one,terminal,counts,sums,lo,ls,avail,lost,edge=result
        assert (base,one,terminal)==published.histograms(g,r)
        assert (counts,sums,lo,ls)==(g.full_count,g.full_sum,g.low_count,g.low_sum)
        assert lost==[(c,d) for c,d,_ in g.deleted]
        assert [(c,d) for c,d,_,_,_ in edge]==[(c,d) for c,d,_,_,ok in g.edge if ok]
        if r in (1,25):
            lo,hi,C,ctr,E=components(L,U,r,result,score,repeats)
            assert lo<=ctr<=hi
            if L:
                actual_R=F(0)
                for (_,_,s,i,x),(_,_,t,j,y) in product(edge,repeat=2):
                    if x==y:
                        factor=min(s-L-1,t-L-1)
                        assert factor>0
                        actual_R+=F(factor,U-L)*pair_kernel(r,i,j)*score[GROUPS[i][0]][GROUPS[j][0]]
                actual_R/=sum(counts)**2
                uncertainty=2*F(1,H)*sum(
                    abs(score[GROUPS[i][0]][GROUPS[j][0]])*pair_kernel(r,i,j)*
                    sum(x*y for x,y in zip(base[i],base[j])) for i,j in product(range(15),repeat=2))/sum(counts)**2
                assert lo<=ctr-uncertainty+actual_R<=ctr+uncertainty+actual_R<=hi
    total=sum(counts)
    assert sum(avail)==sum((U+1)*n-s-(L+1)*m+t for n,s,m,t in zip(counts,sums,lo,ls))
    print(f'PASS #2854 original cut W=2^2048+{bool(L):d}: N={total}, deleted={len(lost)}, edge={len(edge)}; direct all-label histograms at {MODULI}')
    if L:
        assert [(c,d) for c,d,_,_,_ in edge]==[(1290,882),(1291,882),(1292,881),(1292,882)]
    assert (total,len(lost),len(edge))==((1141719,0,4) if L else (1141715,4,16931))

def small_check(L,U,score):
    A,B=axes(U)
    labels=[(c,d,a+b,group(c,d)) for c,a in enumerate(A) for d,b in enumerate(B) if a+b<=U]
    repeats=duplicates(A,B,U)
    for r in (1,9,16,25):
        result=hist(L,U,r,A,B)
        assert tuple(result[:3])==published.histograms(published.Grid(L,U),r)
        for S in (score,tuple(tuple(-1 for j in range(8)) for i in range(8))):
            lo,hi,_,_,equal=components(L,U,r,result,S,repeats)
            orig=F(0)
            eq=F(0)
            for (_,_,s,i),(_,_,t,j) in product(labels,repeat=2):
                if (s-t)%r:
                    continue
                w=pair_kernel(r,i,j)*S[GROUPS[i][0]][GROUPS[j][0]]*availability(L,U,max(s,t))
                if s==t: eq+=w
                else: orig+=w
            scale=(U-L)*len(labels)**2
            assert lo<=orig/scale<=hi and equal==eq/scale
    assert kernel_numerator(0,0,0,8,6,8)==18
    assert kernel_numerator(0,0,0,8,86,8)==0
    print(f'PASS #2854 ({L},{U}] direct ordered pair contraction, both signs, phase-transient and artificial equal correction')

def main():
    _,_,score=frozen_score()
    z=2**2048
    A,B=axes(2*z+1)
    repeats=duplicates(A,B,2*z+1)
    assert repeats==[(1,2,3,0,28)]
    small_check(0,75,score)
    small_check(75,150,score)
    for L,U in ((0,z),(z,2*z+1)):
        original_check(L,U,score,repeats)
    print('PASS #2854 only selected original-scale moduli replayed; full 4096 prefix receipt is pinned')

if __name__=='__main__':
    assert __debug__
    main()
