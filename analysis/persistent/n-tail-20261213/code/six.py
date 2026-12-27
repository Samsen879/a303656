#!/usr/bin/env python3
"""Here: python3 -I -B -S code/six.py"""
from itertools import product,permutations
from pathlib import Path
from collections import Counter,defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from fractions import Fraction as Q

def check(p,B,H,t,a,st):
    f=len(B)
    iv=[0]+[pow(x,-1,p) for x in range(1,p)]
    S={w for w in B if pow((t-w)%p,H,p)==pow(a,H,p)}
    v=Counter(x*y%p for x,y in product(S,repeat=2))
    energy=sum(k**3 for k in v.values())
    assert energy*f*f>=len(S)**6
    counts=Counter()
    rows=defaultdict(list)
    bucket=defaultdict(list)
    total=0;deg=0
    for d,x,y in product(B,repeat=3):
        X=d*iv[x]%p;Y=d*iv[y]%p
        u=(1+d)%p;ux=(x+X)%p;uy=(y+Y)%p
        D=[w for w in B if all(w*j%p in S for j in (1,d,x,X,y,Y))]
        if len({u,ux,uy})!=3:
            deg+=len(D)
            continue
        total+=len(D)
        R=(u-ux)*iv[(u-uy)%p]%p
        z=x*y*iv[d]%p
        assert len({1,x,y,z})==4
        U=[iv[(1-j)%p] for j in [z,y,x]]
        assert R==(U[0]-U[1])*iv[(U[0]-U[2])%p]%p
        counts[R]+=1
        full=Counter();hits=Counter()
        for w in B:
            m=(t-x*w)*(t-X*w)%p
            if not m:
                assert w not in D;continue
            val=R*(t-y*w)*(t-Y*w)*iv[m]%p
            assert (1-val-(1-R)*(t-w)*(t-d*w)*iv[m])%p==0
            full[val]+=1
            if w in D:
                assert pow(val,H,p)==pow(R,H,p) and pow((1-val)%p,H,p)==pow((1-R)%p,H,p)
                hits[val]+=1
        assert max(full.values())<=2
        P=tuple(tuple(sorted((t*iv[j]%p,t*iv[k]%p))) for j,k in [(1,d),(y,Y),(x,X)])
        idx=(d,x,y)
        bucket[P].append(idx)
        rows[pow(R,H,p),pow(1-R,H,p)].append((idx,P,full,hits,R))
    assert energy==total+deg and deg<=6*f**3
    st['triples']+=sum(counts.values())
    st['hits']+=total
    st['degenerate hits']+=deg
    V=[iv[(1-x)%p] for x in B if x!=1]
    assert counts==Counter((z-y)*iv[(z-x)%p]%p for x,y,z in permutations(V,3))
    for C in rows.values():
        q=Counter()
        for i,(idx,P,full,hits,R) in enumerate(C):
            sim=set()
            for e in (-1,1):
                for r in P[0]:
                    c=t*pow(r,-e,p)%p
                    Q=tuple(tuple(sorted(c*pow(w,e,p)%p for w in W)) for W in P)
                    sim.update(bucket[Q])
            assert idx in sim and len(sim)<=16
            st['max coincidences']=max(st['max coincidences'],len(sim))
            q.update(hits)
            for j in range(i):
                key,V0,G,g,R1=C[j]
                if key in sim:
                    st['same']+=1
                    continue
                n=sum(full[s]*m for s,m in G.items())
                assert n**3<=64**3*f*f
                st['different']+=1
                st['different with equal R']+=R==R1
                st['positive overlaps']+=n>0
        U=sum(q.values())
        W=sum(z*z for z in q.values())
        assert U*U<=len(q)*W
        assert (W-32*U)**3<=64**3*f*f*len(C)**6
        st['classes']+=1
    st['tests']+=1
    return len(S)

def constants():
    for l in range(10,10001):
        I=l*l//2;m=3*l*l//20
        assert I*l*l>4*(I*m+2*m*(m-1))
        assert 100*m>=14*l*l and 2*I*l<=l**3
        assert 8*(l+1)*l**3+12*m<64*m*l*l
    assert Q(8*110,14)+Q(12,100)<64
    assert 5185**2>768*35000
    assert 6+32*11+8*(2+5185)<6**6 and 5*6**12<7**12
    assert Q(119,144)+Q(2,12)==Q(143,144)
    assert Q(25,144)+Q(11,12)*Q(263,132)==2
    assert Q(1,9)+Q(68,36)==2
    assert Q(68,3)-10*(2+Q(6,256))>Q(12,5)
    print('dimension ok')
def main():
    st=Counter()
    for p in fk.inert_primes(5,191):
        h,g=fk.periods(p)
        H,f=max(h,g),min(h,g)
        if not 4<=f<=11:continue
        B={pow(9 if h<=g else 25,j,p) for j in range(f)}
        for c,z in product(fk.CLASSES,(1,2)):
            C,D=3**c[0],5**c[1]
            if h<=g:C,D=D,C
            t=z*pow(D,-1,p)%p;a=C*pow(D,-1,p)%p
            assert check(p,B,H,t,a,st)==len(fk.fibre(p,c,z))
    print('real',st)
    st=Counter()
    for p,f,H in ((101,5,25),(97,6,48),(211,7,42),(257,8,64),(271,9,135),(401,10,80),
                  (991,11,99),(337,12,168),(521,13,130)):
        assert fk.is_prime(p) and (p-1)%H==0
        B={x for x in range(1,p) if pow(x,f,p)==1}
        assert len(B)==f
        for T in (H,p-1):
            for t in (1,2):check(p,B,T,t,1,st)
    print('model',st)
if __name__=='__main__':
    assert __debug__
    constants();main()
