"""Here: python3 -I -B -S code/prune.py"""
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import permutations
from fractions import Fraction as F
from math import ceil,gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lowkernel import inflation
from moments import fac,fk
from allowance import rational_mask

@lru_cache(None)
def ds(n):
    return tuple(k for k in range(1,n+1) if n%k==0)

def one(zero):
    # The ratios used for this small exact test are actual finite row sums.
    q=11
    r=[45,45,45,15,15,9]
    a=[1,1,1,1,1,2]
    D=[q**x*y for x,y in zip(a,r)]
    price=[inflation(y)/d for y,d in zip(r,D)]
    tail=[d//y for d,y in zip(D,r)]
    R=max(sum(inflation(lcm(x,y))/lcm(x,y) for x in set(r))*y/inflation(y) for y in set(r))
    def g(e):return e/inflation(e)
    @lru_cache(None)
    def coeff(e):
        if not zero:return g(e)
        v=g(e)-sum(coeff(f) for f in ds(e) if f<e)
        assert v>0
        return v
    J=max(sum(map(coeff,ds(x)))/g(x) for x in set(r+[gcd(x,y) for x in r for y in r]))
    assert not zero or J==1
    rows=range(6)
    coords=[ds(x) for x in r]
    tags=[{e:([1,16,46,4,19,10][i]%e if zero else 0) for e in coords[i]} for i in rows]
    b=[{e:(F(1) if zero else F(5+i+e%4,7)) for e in coords[i]} for i in rows]
    channels=[{e:[j for j in rows if tags[j].get(e)==tags[i][e]] for e in coords[i]} for i in rows]
    tau=[R*t*(t+1)/h for t,h in zip(a,tail)]
    count=Counter()
    for sample in ([F(7,10),F(6,5),F(4),F(2),F(7,4),F(1,20)],
                   [F(1,1000),F(11,5),F(1,3),F(8),F(19,10),F(2)]):
        w=[tau[i]*sample[i] for i in rows]
        @lru_cache(None)
        def read(i,mask):
            high=set();val=F(0)
            for e in coords[i]:
                other=tuple(j for j in channels[i][e] if mask>>j&1)
                m=b[i][e]*sum(b[j][e] for j in other if D[i]==D[j])
                if m>sample[i]:
                    val+=coeff(e)*b[i][e]*sum(price[j]*b[j][e] for j in other)
                    high.add(e)
            return val<=w[i],frozenset(high)
        @lru_cache(None)
        def check(cuts):
            B=defaultdict(F);A=defaultdict(F);ck=defaultdict(F)
            fee=0
            for i,high in cuts:
                fee+=price[i]*w[i]
                for e in coords[i]:
                    x=b[i][e];label=e,tags[i][e]
                    if e in high:A[label]+=x*price[i]
                    else:B[label]+=x*price[i];ck[e,D[i],tags[i][e]]+=x
            s=sum(coeff(e)*v*v for (e,t),v in A.items())
            t=sum(coeff(e)*v*v for (e,u),v in B.items())
            assert s<=2*fee and t<=2*J*fee
            assert sum(coeff(e)*(A[e,u]+B[e,u])**2 for e,u in set(A).union(B))<=4*(J+1)*fee
            for d in set(D):
                for e in ds(r[D.index(d)]):
                    lim=2*sum(sample[i] for i,H in cuts if D[i]==d)
                    assert sum(x*x for (f,k,u),x in ck.items() if f==e and d==k)<=lim
            count['checked prefixes']+=1
            count['both']+=bool(s*t)
        terminal=set()
        for order in permutations(rows):
            mask=63
            cuts=set()
            while True:
                for i in order:
                    if mask>>i&1:
                        good,high=read(i,mask)
                        if good:
                            cuts.add((i,high));mask^=1<<i
                            count['high to low']+=bool(read(i,63)[1]-high)
                            count['later']+=not read(i,63)[0]
                            check(frozenset(cuts))
                            break
                else:break
            terminal.add(mask)
            count['orders']+=1
        assert len(terminal)==1
        print('zero' if zero else 'nonzero','left',terminal.pop())
    print('totals',sorted(count.items()))
    assert count['both'] and count['high to low']

def arithmetic():
    L=262
    s,e=rational_mask(L)
    assert s<F('.004191') and e<F('.000000263')
    assert F('2.96')**2*L/(F('.693')*(F('.693')*L-F('.367')))<F('4.3')**2
    assert 5*F(1,2**131)+F(2*L+10,2**L)<F(1,2**110)
    assert 22*F(3,2)**6<2**22
    assert F(1,(2**L-1)**2)<F(1,2**520)
    c=F(1,4)+F(1,2**200)
    assert (F(1,2)-c)*(1-s)-c-e-F(1,2**110)>-F('.001049')
    b=F('.201')
    rho=(1+3*b-F(1,2**L))/2
    g=rho*(F(7,12)-s/4)+F('.0988')/3-2*b-e-F(1,2**110)
    assert g>F('.09763')
    print('joint index exponent lower x1e12',int(g*10**12))

if __name__=='__main__':
    arithmetic()
    one(True);one(False)
