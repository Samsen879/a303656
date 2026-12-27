#!/usr/bin/env python3
"""Here: python3 -I -B -S code/delay.py"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
from pathlib import Path
from resource import setrlimit,RLIMIT_AS
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from union_barrier import panel

def constants():
    assert F(2**16,96)-F(56*2**16,10**6)-F(8,96)-20>512
    assert 2*56*256<2**15 and F(2**17,2**19)==F(1,4)
    assert 1020+10**5+200<2**17
    assert F(1,3)-F(60,1000)>F(1,6)
    assert F(8,35)>F(1,5)
    for n in (0,1,332397,10**12):
        w=n+2
        assert (512*w)//8>n+3+100
    # Harmonic elementary upper sieve bound, no prime theorem.
    for r in (3,5):
        for q in (7,11,97,9973):
            A=2*r**8*q
            for z in (1,2,20,100,250):
                H=sum(F(1,i) for i in range(1,z+1))
                h=sum(F(1,i) for i in range(1,z+1) if gcd(i,A)==1)
                assert h>=H*F((r-1)*(q-1),2*r*q)>H/5
    # A subset of the square sieve sum.
    assert sum((F(1,q*(q-1)) for q in fk.primes_upto(5000) if q>=7),F(0))<F(3,50)
    print("endpoints and harmonic filters OK")

def windows():
    Y,X=10**7,2*10**7
    for r in (3,5):
        s=15//r
        for k in (2,3,4,6):
            d=r**k
            m0=next(i for i in range(1,30,2) if i%r==1 and 2*d*i%s==1)
            a=1+2*d*m0
            assert gcd(60*d,a)==1 and a%s==2
            count=[0]*6
            harm=0
            for p in range(a+60*d*((Y-a)//(60*d)+1),X+1,60*d):
                if not fk.is_inert(p):continue
                m=(p-1)//(2*d)
                assert p>Y and gcd(m,30)==1
                count[0]+=1
                A=pow(3,(p-1)//r,p)==1
                B=pow(5,(p-1)//r,p)==1
                count[1]+=A
                count[2]+=B
                if A or B:continue
                count[3]+=1
                if any(v>=2 for v in fk.factorize(m).values()):continue
                count[4]+=1
                h,g=fk.periods(p)
                assert h%d==g%d==0 and d*m%lcm(h,g)==0
                if h==g:count[5]+=1
                harm+=10**18//p
            print("window",r,k,m0,count,harm)

def exact(c,mode):
    # Current panel uses true r^2 on both axes for 19, 883.
    digits,hit,supp,_,_=panel(7,c)
    V=2|16
    qslots=(2,5)
    mark=(1<<1)|(1<<4)
    size=len(hit)
    assert all(m&mark==mark for j,m in enumerate(supp) if V>>j&1)
    Z=[(z&V).bit_count() for z in hit]
    cond={}
    def omit(k,e):
        return digits[k][:e]+digits[k][e+1:]
    for e in qslots:
        chosen=[j for j,m in enumerate(supp) if V>>j&1 and m>>e&1]
        rho=defaultdict(int)
        for k,x in enumerate(hit):
            rho[omit(k,e)]+=sum(x>>j&1 for j in chosen)
        assert max(rho.values())<=1 and chosen==[4]
        cond[e]=[F(rho[omit(k,e)],7) for k in range(size)]
    prefix=[None]*size
    bd=F(0)
    batches=set()
    def rec(indices,seen,ratio):
        nonlocal bd
        a=indices[0]
        key=mode+sum((j+3)*(digits[a][j]+1) for j in range(6) if seen>>j&1)
        if not seen:
            picked=[0,3] if mode%2 else [0]
        else:
            available=[j for j in range(6) if not (seen>>j&1)
                       and (j not in (1,4) or seen>>(j-1)&1)]
            i=key%len(available)
            how=1+(key//3)%min(2,len(available))
            picked=(available[i:]+available[:i])[:how]
        nxt=seen+sum(1<<j for j in picked)
        done=sum(1<<j for j,m in enumerate(supp) if m&~seen and not m&~nxt)
        groups=defaultdict(list)
        for i in indices:groups[tuple(digits[i][j] for j in picked)].append(i)
        bad=[]
        for group in groups.values():
            val=hit[group[0]]&done
            assert all(hit[i]&done==val for i in group)
            bad.append(bool(val))
        frac=F(sum(bad),len(groups))
        delta=[F(1,4),F(1,5),F(1,2)][key%3]
        beta=max(F(0),frac-delta)/(1-delta)
        if nxt&mark==mark:
            late=tuple(e for e in qslots if not (nxt>>e&1))
            batches.add(late)
            bd+=ratio*beta*len(indices)/size
            for i in indices:
                assert prefix[i] is None and ratio<=8
                prefix[i]=(ratio,late,not (hit[i]&done&V),beta)
                if not (hit[i]&done&V):
                    assert Z[i]<=sum(hit[i]>>4&1 for e in late)
            return
        assert not done&V
        for group,b in zip(groups.values(),bad):
            h=beta/frac if b else (1-beta)/(1-frac)
            rec(group,nxt,h*ratio)
    rec(list(range(size)),0,F(1))
    assert sum(v[0] for v in prefix)==size
    assert sum(v[0]*v[3] for v in prefix)==bd*size
    tests=0
    for m in range(3):
        left=right=hits=gap=F(0)
        for i,(f,b,u,val) in enumerate(prefix):
            if len(b)>m:continue
            gap+=f*(1-val)
            if not u:continue
            hits+=f
            left+=f*sum(hit[i]>>4&1 for e in b)
            right+=f*sum(cond[e][i] for e in b)
        assert gap<=2*hits and left==right
        for e in qslots:
            seen={}
            for i,(f,b,u,v) in enumerate(prefix):
                x=f*int(u and len(b)<=m and e in b)
                a=omit(i,e)
                assert seen.setdefault(a,x)==x
                tests+=1
        # Non-asymptotic version with small parameters and rational costs.
        for M in (F(1,17),F(2),F(3)):
            t=F(7)*M/(4*max(1,m))
            delta=sum(max(F(0),x-t/7) for e in qslots for x in cond[e])
            lo=sum(x<M/2 for x in Z)
            assert hits<=8*(2*lo+4*delta/M)
    return tests,len(batches),int(bd>0)

def main():
    setrlimit(RLIMIT_AS,(128<<20,128<<20))
    constants()
    windows()
    result=[exact(c,i) for c in product((0,1),repeat=2) for i in range(8)]
    print("trees",len(result),"measurability rows",sum(x[0] for x in result),
          "max late masks",max(x[1] for x in result),"positive beta",sum(x[2] for x in result))
if __name__=='__main__':
    assert __debug__
    main()
