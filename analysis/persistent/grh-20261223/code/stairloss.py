"""Here: python3 -I -B -S code/stairloss.py | cmp - code/receipts/stairloss.txt"""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,permutations
from collections import defaultdict
from pathlib import Path
from math import lcm,gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk

def check(A,H):
    # Pairs (alpha,x), any nonnegative x. Test every vertex of the knapsack.
    def order(seq):
        loss,h=F(0),H
        for a,x in seq:
            y=min(x,h)
            h-=y
            loss+=a*(x-y)
        return loss
    greedy=order(sorted(A,reverse=True))
    assert greedy==min(map(order,permutations(A)))
    t=sorted(set([F(0),F(1)]+[a for (a,x) in A]))
    dual=max(sum(x*min(a,s) for a,x in A)-H*s for s in t)
    step=sum((r-l)*max(0,sum(x for a,x in A if a>l)-H) for l,r in zip(t,t[1:]))
    single=sum(a*max(0,x-H) for a,x in A)
    pair=sum(min(a,b)*min(x,H)*min(y,H)/H for (a,x),(b,y) in combinations(A,2))
    assert greedy==step==dual and single<=dual<=single+pair
    assert (dual==0)==(sum(x for a,x in A if a)<=H)
    return int(greedy>0),int(single<greedy),int(greedy<single+pair)
def main():
    cases=[(F(1,4),F(0)),(F(1,4),F(2)),(F(1,3),F(2,3)),
           (F(1,2),F(3,2)),(F(1),F(1)),(F(1),F(3))]
    t=[0]*4
    for n in range(5):
        for a in combinations_with_replacement(cases,n):
            for h in [F(1,5),F(1),F(4,3),F(5,2),F(6)]:
                t=[i+j for i,j in zip(t,[1,*check(a,h)])]
    print('all, positive, extra, slack',*t)
    bins=defaultdict(list)
    for p in fk.inert_primes(7,100000):
        h,g=fk.periods(p)
        D=lcm(h,g)
        C=(p-1)//(2*D)
        k=D//gcd(h,g)
        assert D%2 and 2*D*C==p-1
        # Synthetic prices and caps on genuine buckets, not far-tail estimates.
        bins[D].append((F(D,D+k),F(C,C+1)))
    t=[0]*4
    for b in bins.values():
        if len(b)>=2:
            for h in [F(1),F(3,2)]:
                t=[i+j for i,j in zip(t,[1,*check(b,h)])]
    print('fibrekit bins, largest, repeated tests',len(bins),max(map(len,bins.values())),*t)
    print('PASS')
if __name__=='__main__':
    main()
