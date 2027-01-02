"""Here: python3 -I -B -S code/nearsplit.py | cmp - code/receipts/nearsplit.txt"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from complement import loglo,loghi,ehi

def constants():
    s=128
    assert 12+loghi(15)+F(s,4)+loghi(4)+s<2*s
    assert 2*13*1024*2<2**16
    assert loghi(128)<s/4
    assert 2**16*2<=512**2
    assert 1024//8>loghi(512*4096)
    assert F(8,3)+F(5,2)+5<12
    assert loghi(6)+F(1,2)*loghi(s)-2*s*loglo(4)<-2*s
    assert loghi(12)+loghi(s)+F(4,256)<F(3,2)*s
    assert 3*192+1<600
    assert 16*ehi(F(9,4))<160
    assert F(3,2)+F(1,s)+F(16*13,1024)<2
    assert loghi(600*160)<F(3,4)*s
    L=1024**2
    assert L//8>loghi(512*16*L)
    assert loghi(4)+1+2*L<16*L
    assert 64*ehi(-F(s,4))+ehi(-F(3*s,2))<1
    print("common support, shifted trace, kernel loss, count ratios PASS")

def profiles():
    nt=changes=coinc=0
    for n in [9,15,45,105,225]:
        div=[d for d in range(1,n+1) if n%d==0]
        triples=list(product(div,repeat=3))
        indices={a:i for i,a in enumerate(triples)}
        pre=[]
        for a,b,c in triples:
            m=lcm(a,b,c)
            assert n%m==0 and m%b==m%c==0
            pre.append((m,b,c))
        for p in fk.primes_upto(1200):
            if 30*n%p==0:continue
            M=(p-1)//2
            for x,y in ((9,25),(pow(9,n,p),pow(25,n//3,p))):
                h,g=fk.order(x,p),fk.order(y,p)
                if (x,y)==(9,25):
                    assert (h,g)==fk.periods(p)
                    old=(gcd(n,M),gcd(n,M//h),gcd(n,M//g))
                z=(gcd(n,M),gcd(n,M//h),gcd(n,M//g))
                changes+=int(p%4==3 and z!=old)
                bits=[]
                for m,b,c in pre:
                    split=M%m==0 and pow(x,(p-1)//b,p)==1 and pow(y,(p-1)//c,p)==1
                    with_i=split and p%4==1
                    bits.append(int(split)-int(with_i))
                    nt+=1
                # Invert divisibility on one prime and one coordinate each time.
                for r in fk.factorize(n):
                    for j in range(3):
                        for i,t in enumerate(triples):
                            u=list(t)
                            u[j]*=r
                            a=indices.get(tuple(u))
                            if a is not None:
                                assert a>i
                                bits[i]-=bits[a]
                assert all(val==int(t==z and p%4==3) for val,t in zip(bits,triples))
                coinc+=1
    assert changes>0
    print("field subtractions",nt,"profile inversions",coinc,"changed",changes,"PASS")

def transport(A,B):
    P=[j for j in range(len(A)) if A[j]!=B[j]]
    W=[100+j for j in range(len(A))]
    positive,negative=defaultdict(dict),defaultdict(dict)
    for i in P:
        for dy,m in [(-1,1),(0,2),(1,1)]:
            positive[B[i],i+dy][i]=W[i]*m
            negative[A[i],i+dy][i]=W[i]*m
    loss=F(0)
    edges=defaultdict(F)
    for key,u in positive.items():
        v=negative[key]
        a,b=sum(u.values()),sum(v.values())
        loss+=F(max(a-b,0),4)
        for i,z in u.items():
            for j,t in v.items():
                assert abs(i-j)<=2 and B[i]==A[j] and B[i]!=B[j] and i!=j
                edges[i,j]+=F(z*t,4*max(a,b))
    assert loss+sum(edges.values())==sum(W[i] for i in P)
    # No left index sends over 1 after rescaling, nor does a right
    # index receive over 1. Independently enumerate matched subsets.
    Fij={k:t*F(100,102*W[k[0]]) for k,t in edges.items()}
    for i in P:
        assert sum(t for (a,b),t in Fij.items() if a==i)<=1
        assert sum(t for (a,b),t in Fij.items() if b==i)<=1
    used={0}
    for i in P:
        used|={x|1<<j for x in used for j in P if (i,j) in Fij and not x>>j&1}
    card=max(x.bit_count() for x in used)
    assert card>=sum(Fij.values())>=F(100,102)*(len(P)-loss/100)
    return len(edges),card

def toy():
    n=e=m=0
    for j in (4,6):
        for a in product(range(3),repeat=j):
            b=tuple((x+1)%3 for x in a)
            for c in (a[1:]+a[:1],b,tuple(reversed(a))):
                s,r=transport(a,c)
                n+=1;e+=s;m+=r
    print("discrete transport tests",n,"edges",e,"matched",m,"PASS")
if __name__=='__main__':constants();profiles();toy()
