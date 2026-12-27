#!/usr/bin/env python3
"""Here: python3 -I -B -S code/mobius.py"""
from math import gcd
from itertools import product
from pathlib import Path
from collections import defaultdict,Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from rms_window import lift,log,exp
from fractions import Fraction as Q

def check(p,B,H,trials,st):
    f=len(B)
    assert (p-1)%H==0 and H>=f>=3
    assert len({pow(x,f,p) for x in B})==1 and 1 in B
    inv=[0]+[pow(x,-1,p) for x in range(1,p)]
    record=defaultdict(list)
    for t in (f,H):
        for x in range(2,p):record[t,pow(x,t,p),pow(1-x,t,p)].append(x)
        if H==f:break
    def key(t,x):return t,pow(x,t,p),pow(1-x,t,p)
    def deg(t,x):return len(record[key(t,x)])
    n=Counter()
    groups=defaultdict(list)
    for x,y in product(B,repeat=2):
        if x==1 or y==1 or x==y:continue
        r=(1-x)*inv[(1-y)%p]%p
        w=r*y*inv[x]%p
        assert w!=r and key(f,w)==key(f,r)
        n[r]+=1
        groups[key(H,r)].append((x,y,r,w))
    assert sum(n.values())==(f-1)*(f-2)
    assert all(n[r]+1==deg(f,r) for r in range(2,p))
    M=sum(v**2 for v in n.values())
    assert M==sum(len(V)*(len(V)-1)**2 for K,V in record.items() if K[0]==f)
    if p>=f*f:
        assert lift(125*f*f)*(1+2*log(f))>M
        st["p>=f^2"]+=1
    st["ratio tests"]+=p-2
    bucket={}
    for t,a in trials:
        S={w for w in B if (t-w)%p!=0 and pow(t-w,H,p)==pow(a,H,p)}
        total=0
        for c,G in groups.items():
            hits=Counter()
            seen=[]
            for x,y,r,R in G:
                end=frozenset([r,R])
                assert 2==len(end)
                assert (x-1)*inv[(y-1)%p]%p==r
                assert (1-r)*inv[(1-R)%p]%p==x
                assert x*R*inv[r]%p==y
                w0={w for w in S if x*w%p in S and y*w%p in S}
                z={r*(t-y*w)*inv[(t-x*w)%p]%p for w in w0}
                assert len(z)==len(w0) and all(key(H,s)==c for s in z)
                if z:
                    assert sum(end==e for e,_ in seen)<=1
                    for e,P in seen:
                        if e==end:
                            st['same ends']+=1
                        else:
                            u=len(z&P)
                            assert u**3<=16**3*f*f
                            st['intersection']+=1
                            st['positive']+=u>0
                    seen.append((end,z))
                hits.update(z)
            size=len(record[c]);m=len(G)
            U=sum(hits.values());total+=U
            sq=sum(i*i for i in hits.values())
            assert U**2<=size*sq
            assert (sq-2*U)**3<=16**3*f*f*m**6
            assert U<=size*m
            st['classes']+=1
            st['rich']+=U>m
        E=len(S)
        assert total==E*(E-1)*(E-2)
        st['triples']+=total
        st['tests']+=1
        st['nonempty']+=total>0
        bucket[t,a]=E
    return bucket
def genuine():
    st=Counter()
    for p in fk.inert_primes(5,181):
        h,g=fk.periods(p)
        H,f=max(h,g),min(h,g)
        if not 3<=f<=22:continue
        Y=25 if h>=g else 9
        B={pow(Y,i,p) for i in range(f)}
        tr={}
        for c,z in product(fk.CLASSES,(1,2,3)):
            C,D=3**c[0],5**c[1]
            if Y==9:C,D=D,C
            t=z*pow(D,-1,p)%p;a=C*pow(D,-1,p)%p
            tr[t,a]=len(fk.fibre(p,c,z))
        assert tr==check(p,B,H,tr,st)
    print('real',st)
def models():
    st=Counter()
    for p in (163,251,331,421,631,661,991,1051,1201,1471,1871,2011,2341,3001):
        assert fk.is_prime(p)
        for f in divisors(p-1):
            if not (4<=f<=28 and f*f<=p):continue
            B={x for x in range(1,p) if pow(x,f,p)==1}
            for H in {f,(p-1)//2,min((d for d in divisors(p-1) if d>=f*f),default=p-1)}:
                tr=[(1,1),(2,1),(3,5)]
                check(p,B,H,tr,st)
    for p,f,H in ((65537,64,4096),(12289,96,2048),(18433,72,9216)):
        assert fk.is_prime(p)
        B={x for x in range(1,p) if pow(x,f,p)==1}
        check(p,B,H,[(2,1)],st)
    print('model',st)
def ends():
    # Large f independent of any actual order.
    assert 125*1536*16<=1800**2
    assert 1+1536+1800<15**3
    assert Q(41,21)*Q(7,9)+Q(13,27)==2
    assert log(2)*(256/(exp('19.2')*exp('19.2'))+1/lift('.85'))<1
    assert 256*(256+2)<exp(16)
    assert 5-6/256>2 and 6-3-6/256>2
    assert Q(8*7-1,9)>6
    assert 126*(1+256)*2**100<2**256
    for b in range(4,2000):
        I=b*b;m=I//3
        assert 4*m>=I and m*I+m*(m-1)<I**2 and I<b**3
    assert 4**2*(768*125)<(1250-6)**2
    assert Q(7,3)*Q(29,15)>Q(13,3)
    assert Q(3,2)*Q(29,15)>Q(17,6)
    assert Q(5,2)*Q(29,15)==Q(29,6)
    assert 2*5+12+6*3+1250<11**3
    assert Q(1,3)*(Q(2,2)+Q(11,6))==Q(17,18)
    print('endpoint ok')
if __name__=='__main__':
    assert __debug__
    ends();genuine();models()
