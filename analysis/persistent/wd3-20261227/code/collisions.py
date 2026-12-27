#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/collisions.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd,prod,isqrt
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import cyclo_pairs,read,fk

base=Path(__file__).resolve().parent/'receipts'


def limits():
    for v in (F(1,1000),F(1,2000),F(1,10000),F(1,10**6),F(1,10**10)):
        a=F(12,5)*v
        t=F(1,2)+F(71,30)*v
        b=F(1,2)+F(3,4)*v
        c=F(43,20)*v
        assert (c+3*b)/2-2*a==F(3,4)-F(13,5)*v
        assert a-c==v/4 and a+v/10==5*v/2
        assert a-(t-b)==47*v/60 and (1-v)*a>b*v and b+a<1
        assert t-b==F(97,60)*v
        assert t-b-3*v/2==7*v/60 and c-3*v/2==13*v/20
    for A in range(1,31):
        for q in fk.primes_upto(251)[1:]:
            U=(q-1+A-1)//A
            assert 1<=U<=q-1 and (q-1)<=U*A
            assert len({x*(q-1)%q for x in range(1,U+1)})==U
    print('thresholds PASS')


def odd_d():
    # All signed primitive factors, including p not a priori bounded.
    G=defaultdict(list)
    for d,p,e,k,neg in cyclo_pairs(base/'cyclo.csv'):
        if neg and p%4==3:
            G[d].append(p)
    for E,n,peak in zip((2,3,9,31,64,256),(2912,3396,3499,3579,3598,3613),(1,2,2,2,2,2)):
        present=[sum((p-1)//(2*d)<=E for p in ps) for d,ps in G.items()]
        assert sum(present)==n and max(present)==peak<=E
        print('index cutoff, count, max per order',E,n,peak)
    counts=Counter()
    matched=[]
    for d,ps in G.items():
        if len(ps)<2:
            continue
        assert len(ps)==2
        def representative(p):
            x=1
            for t in range(1,d):
                x=x*25%p
                if x==9%p:
                    return t
            raise AssertionError
        i,j=map(representative,ps)
        assert gcd(i*j,d)==1
        g=gcd(i-j,d)
        fac=fk.factorize(d)
        counts['pairs']+=1
        counts['full']+=i==j
        counts['min']+=g%min(fac)==0
        counts['max']+=g%max(fac)==0
        if g>1: matched.append((d,g))
        for q in fac:
            same=(g%q==0)
            # The product divides the same fixed integer iff the directions match.
            N=prod(ps)
            assert ((pow(9,d//q,N)-pow(25,(i%q)*(d//q),N))%N==0)==same
            counts['tests']+=1
            counts['match']+=same
    assert counts=={'pairs':48,'tests':95,'match':8,'min':7,'max':0,'full':0}
    print('d<=100000',sorted(counts.items()),'nontrivial gcds',sorted(matched))
    return {(d,p) for d,ps in G.items() if len(ps)>1 for p in ps}


def admissible(factors,d,p):
    # Evaluate the congruence directly for each small prime of the order.
    assert fk.is_inert(p) and p>5 and p<=4000000000 and fk.periods(p)==(d,d)
    assert pow(5,d,p)==p-1
    result={}
    for q in factors:
        x=pow(9,d//q,p)
        ts=[t for t in range(1,q) if x==pow(25,t*(d//q),p)]
        assert len(ts)==1
        result[q]=ts[0]
    return result


# For the recorded double orders the entire vertex set has size two.
# Verify the survivor count by enumerating all its subsets, independently
# of the C++ sequential peeling procedure.
def maximal(qs,rows,A,R):
    seen=set()
    for k in range(1,len(rows)+1):
        for J in combinations(range(len(rows)),k):
            ok=True
            for q in qs:
                U=(q-2)//A+1
                colors={j:frozenset(r*rows[j][q]%q for r in range(1,U+1)) for j in J}
                assert all(len(c)==U for c in colors.values())
                for j in J:
                    if max(sum(t in colors[i] for i in J if j!=i) for t in colors[j])<R:
                        ok=False
                        break
                if not ok:
                    break
            if ok:
                seen.update(J)
    assert len(rows)-len(seen)<=sum((q-1)*R//((q-2)//A+1) for q in qs)
    return len(seen)


def sample(doubles):
    wanted={r['group']:r for r in read(base/'repetitions.csv')}
    for group,r in wanted.items():
        nd,nm,n3=map(int,(r['orders'],r['multi'],r['threeplus']))
        assert int(r['peak'])<=3 and int(r['pairs'])==nm+2*n3
        assert int(r['primes'])==nd+nm+n3
    G=defaultdict(list)
    for r in read(base/'double.csv'):
        d,p=map(int,r.values())
        assert p not in G[d]
        G[d].append(p)
    assert all(len(ps)==2 for ps in G.values())
    assert {(d,p) for d,ps in G.items() if d<=100000 for p in ps}=={
        (d,p) for d,p in doubles if max(fk.factorize(d))<=251 and
        all(k==1 for k in fk.factorize(d).values())}
    results={'sf251':Counter(),'sf7-251-cap':Counter()}
    hi=[]
    short_count=0
    reciprocal=sum(F(1,d) for d in G)
    weights={min:[F(0),F(0)],max:[F(0),F(0)]}
    for d,ps in G.items():
        fac=fk.factorize(d)
        assert all(e==1 for e in fac.values()) and max(fac)<=251
        rows=[admissible(fac,d,p) for p in ps]
        s,t=rows
        for which,(mass,energy) in weights.items():
            q=which(fac)
            c=Counter(v[q] for v in rows)
            kept=sum(m for m in c.values() if m>=2)
            pairs=(q-1)*sum(m*(m-1) for m in c.values())
            assert kept*kept<=2*pairs
            weights[which]=[mass+F(kept,d),energy+F(pairs,d)]
        # Verify the short relation for each occupied position modulo max(q).
        q=max(fac)
        for slot in {s[q],t[q]}:
            for a in range(1,isqrt(q)+1):
                b=(a*slot+q//2)%q-q//2
                if abs(b)<=isqrt(q):
                    break
            assert 0<abs(b)<=isqrt(q) and (a*slot-b)%q==0
            N=prod(p for p,row in zip(ps,rows) if row[q]==slot)
            x=pow(9,a*(d//q),N)
            y=pow(25,abs(b)*(d//q),N)
            assert (x-y if b>0 else x*y-1)%N==0
            short_count+=1
        match={q for q in fac if s[q]==t[q]}
        if max(fac) in match:
            hi.append((d,ps,max(fac),s[max(fac)]))
        out=Counter(multi=1,pairs=1,qpairs=len(fac),match=len(match),
                    low=int(min(fac) in match),high=int(max(fac) in match))
        for key,A,R in [('e1',251,1),('a31',31,1),('a7',7,1),('a3',3,1),('a3r2',3,2)]:
            n=maximal(fac,rows,A,R)
            out[key]=n
            out[key+'d']=int(n>0)
        results['sf251'].update(out)
        if min(fac)>7 and d>max(fac)**2:
            results['sf7-251-cap'].update(out)
    for group,counts in results.items():
        for k,n in counts.items():
            assert int(wanted[group][k])==n,(group,k)
        print(group,dict(counts))
    assert short_count==686
    print('top prime matches',hi,'short relations',short_count)
    for which,(mass,energy) in weights.items():
        assert mass*mass<=2*reciprocal*energy
        print(which.__name__,'repeated mass',float(mass),'weighted pairs',float(energy))
    assert weights[max][1]==2*(F(138,6404981)+F(150,19263221))


if __name__=='__main__':
    limits()
    sample(odd_d())
    print('PASS')
