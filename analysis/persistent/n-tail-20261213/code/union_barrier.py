#!/usr/bin/env python3
"""Here: python3 -I -B code/union_barrier.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt,lcm,prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac


def root_down(x):
    a,b=x.numerator,x.denominator
    if isqrt(a)**2==a and isqrt(b)**2==b:return F(isqrt(a),isqrt(b))
    return F(isqrt((a<<128)//b),2**64)


def bound(r,B,s,mass):
    if not s:return
    assert r>=1 and B>=0
    u=min(root_down(B/(r*s)),F(1,2))
    assert mass>=s*(1-u)**r


def panel(l,c):
    primes=[7,19,43,127,883] if l==7 else [7,11,19,31]
    D=9*l
    den=D**2
    # a1,a2,a_l,b1,b2,b_l
    digits=[(a%3,(a//3)%3,a%l,b%3,(b//3)%3,b%l)
            for a,b in product(range(D),repeat=2)]
    mask=[0]*len(digits)
    supp=[]
    tail=0
    unseen=set(range(den))
    cap=F(1)
    for i,p in enumerate(primes):
        h,g=fk.periods(p)
        assert D%h==D%g==0
        needs=0
        for j,d in enumerate((3,9,l)):
            if h%d==0:needs+=1<<j
            if g%d==0:needs+=1<<(j+3)
        supp.append(needs)
        vals=[(pow(3,c[0]+2*(a%h),p)+pow(5,c[1]+2*(b%g),p))%p
              for a,b in product(range(D),repeat=2)]
        if c==(0,0): assert 0 not in vals
        if h%9==0:
            assert unseen
            freq=Counter(vals[u] for u in unseen)
            z=min(freq,key=lambda v:(-freq[v],v))
            tail+=1<<i
            cap*=F(p-2,p-1) if c==(0,0) else F(p-1,p)
            unseen={u for u in unseen if vals[u]!=z}
            assert len(unseen)<=den*cap
        elif p==7 and c==(1,0):
            z=0
        else:
            freq=Counter(vals)
            z=min(freq,key=lambda v:(-freq[v],v))
        for j,v in enumerate(vals):
            if v==z:mask[j]+=1<<i
    assert tail and F(len(unseen),den)<=cap
    return digits,mask,supp,tail,F(len(unseen),den)


def tree(pan,mode,c):
    digits,mask,supp,tail,mass=pan
    W,H,T,A,S,Q=map(F,[0]*6)
    R=0
    orders=set()
    choices=set()
    merge=set()
    def go(rows,seen,w,count,order):
        nonlocal R,W,H,T,A,S,Q
        if seen==63:
            assert len(rows)==1
            orders.add(order)
            W+=w
            if not mask[rows[0]]&tail:S+=w
            R=max(R,count)
            return
        # All first digits before either second digit.
        pending=[j for j in range(6) if j not in (1,4) and not (seen>>j)&1]
        if not pending:pending=[j for j in (1,4) if not (seen>>j)&1]
        key=sum((j+7)*(digits[rows[0]][j]+1) for j in range(6) if (seen>>j)&1)
        z=(mode+key)%len(pending)
        k=1+((mode*3+key)//7)%len(pending)
        select=(pending[z:]+pending[:z])[:k]
        delta=[F(1,9),F(1,4),F(1,2),F(3,8)][(key+mode)%4]
        choices.add(delta)
        merge.add(tuple(select))
        new=seen+sum(1<<j for j in select)
        done=sum(1<<i for i,m in enumerate(supp) if m&~seen and not m&~new)
        groups=defaultdict(list)
        for a in rows:
            groups[tuple(digits[a][j] for j in select)].append(a)
        assert len({len(v) for v in groups.values()})==1
        bad=[]
        for v in groups.values():
            assert all(mask[a]&done==mask[v[0]]&done for a in v)
            bad.append(bool(mask[v[0]]&done))
        n=len(groups)
        alpha=F(sum(bad),n)
        beta=max(F(0),alpha-delta)/(1-delta)
        price=alpha**2/(4*delta*(1-delta))
        assert beta<=price
        H+=w*price
        if done&tail:
            assert not done&1
            T+=w*price
            Q+=w*beta
        if done&1:
            if c==(1,0):assert alpha>=F(1,3)
            A+=w*price
        for b,row in zip(bad,groups.values()):
            ratio=beta/alpha if b else (1-beta)/(1-alpha)
            assert 0<=ratio<=1/(1-min(delta,alpha))
            go(row,new,w*ratio/n,count+bool(done),order+(tuple(select),))
    go(list(range(len(digits))),0,F(1),0,())
    assert W==1 and T+A<=H and 1-S<=Q<=T and S<=1
    if c==(1,0):assert A>=F(1,9)
    bound(R,H,S,mass)
    return len(orders),len(choices),len(merge),S,H


def main():
    p=10619071
    assert p>10**7 and fk.is_inert(p)
    assert all(p%v for v in range(2,isqrt(p)+1))
    h,g=fk.periods(p)
    assert (h,g)==(4597,13791) and fac(g)=={3:1,4597:1}
    assert pow(3,h,p)==p-1 and pow(5,g,p)==1
    assert (3*pow(9,(h-1)//2,p)+1)%p==0
    assert F(11,239)<F(1,20)
    assert F(11,239*122880)<F(1,1500)**2
    assert F(11,239)*(F(1500,1499))**2<F(43,200)**2
    # Sharp homogeneous product tests with exact square roots.
    prodtests=0
    for r in [1,2,3,9,32]:
        for q in [3,5,8,17]:
            for a in range(1,q//2+1):
                u=F(a,q)
                B=r*u*u
                mass=(1-u)**r
                assert mass==(1-root_down(B/r))**r
                bound(r,B,F(1),mass)
                prodtests+=1
    data=[]
    for l,c in product((5,7),product((0,1),repeat=2)):
        pan=panel(l,c)
        for mode in range(8):
            data.append(tree(pan,mode,c))
    assert max(x[0] for x in data)>1 and max(x[1] for x in data)>1
    assert all(v[3]>0 for v in data)
    print('anchor',p,h,g,'products',prodtests,'trees',len(data),
          'max orders,deltas,batches',*[max(v[i] for v in data) for i in range(3)])
    print('all exact checks PASS')


if __name__=='__main__':
    assert __debug__
    main()
