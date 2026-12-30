"""TMPDIR="$PWD/.work" python3 -I -B -S code/commonrect.py | cmp - code/receipts/commonrect.txt"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

cp = run_path(str(Path(__file__).with_name("commonpair.py")))
Label, line, fk = cp["Label"], cp["line"], cp["fk"]
divisors, factors, exp_bounds = cp["divisors"], cp["factors"], cp["exp_bounds"]


def constants():
    a = 8190
    H = 5700
    assert exp_bounds('.69')[1] < 2 < exp_bounds('.694')[0]
    assert exp_bounds(1)[0]**9 > H > a*F('.694') > a*F('.69') > 5600
    assert F("2.72")**4*3 < 6**3 and 2*6*2+1 <= 27
    assert 2**20 > 27*3**8 and F(".01")*a > 5
    for x, d, k in [(1+H, '.002', 1), (8*H*9**2, '.004', 2),
                    (2**220*H*9**4, '.04', 4), (2**203*H*9**2, '.03', 2)]:
        assert x < 2**int(F(d)*a)
        assert F(1+k,5600) < F(d)
    assert 10*a < F('.00001')*2**a
    assert F('1.92')-4*F('.694')/5600 > F('1.91')
    assert 3*F('.7498') > 2 and F('.7498')/6 > F('.1249')
    assert 2**189*80*16 < 2**200
    assert F('.17') == F('.20')-F('.03')
    assert F('-.08') == F('-.17')+F('.04')+F('.05')
    assert 2*80*144*16 < 2**(int(a*F('.076'))-590)
    assert 256*16*2 < 2**int(a*F('.006'))
    assert F('.69')/4 - H/F(2**a) > F(1,7)
    assert 560*(H+1) < 1024*H
    assert 5*16*32*4 <= 2**16
    assert F(10,a)+5*F('.005') < F('.027') and F(1,a)<F('.003')
    assert F('-.3')+F('.2')+F('.027')+F('.003') == F('-.07')
    assert F('.05')-F('.20')-F('.07') == F('-.22')
    assert 80*2**30*5 < 2**(int((a-1)*F('.218'))-1600)
    assert sum(F(1,2**j) for j in (189,590,1600,72)) < F(1,2**71)
    assert sum(F(1,2**j) for j in (64,64,75,63,70,100,70,100,71)) < F(1,2**60)
    assert 2*1500-2500 == 500 and 9*2250-8*2500 == 250
    assert 3*1500-2500 == 2000 and 1500-1250 == 250
    assert F('1.90')-F('.60') == F('1.30')
    print("constants, pattern, dyadic budget, (5212) OK")


def small_table():
    # Genuine orders. No remote cutoffs in this local test.
    groups = defaultdict(list)
    checks = Counter()
    ps = fk.inert_primes(7, 2*4000*59+1)
    for p in ps:
        M = (p-1)//2
        h,g = fk.periods(p)
        D = lcm(h,g)
        if D >= 4000 or M//D > 59:
            continue
        q,a = max(factors(D))
        if q>97 or a!=1 or sum(b for _,b in factors(D))>5:
            continue
        label = Label(p)
        assert label.q==q and label.D==D and label.Q==q
        groups[D].append(label)
        checks['labels']+=1
        checks['prime_indices']+=int(fk.is_prime(label.C))
    for D,block in groups.items():
        q,r=block[0].q,block[0].r
        checks['orders']+=1
        checks['pairs']+=len(block)*(len(block)-1)//2
        checks['repeated_low']+=int(any(b>1 for _,b in factors(r)))
        top={p.p:line(p,q) for p in block}
        low={p.p:line(p,r) for p in block}
        for d in divisors(r):
            rows=defaultdict(list)
            for p in block:
                proj=frozenset((x%d,y%d) for x,y in low[p.p])
                assert proj==line(p,d)
                rows[proj].append(p)
            for row in rows.values():
                eta=defaultdict(set)
                for p in row:
                    eta[low[p.p]].add(top[p.p])
                m=sum(F(1+(q-1)*len(lines),q) for lines in eta.values())
                check=sum(F(len(frozenset().union(*lines)),q) for lines in eta.values())
                assert m==check<=len({(low[p.p],top[p.p]) for p in row})<=len(row)
                checks["rows"]+=1
                checks["strict_union"]+=m<len(row)
                if len(row)>1:
                    original=[line(p,D) for p in row]
                    assert len(set(original))==len({(low[p.p],top[p.p]) for p in row})
                    checks["multiple"]+=1
    print("true D<4000 C<=59 q<=97 a=1 Omega<=5",dict(sorted(checks.items())))


def certify_order(D, C, q, s):
    p=2*D*C+1
    assert D==3*s*q and 3<s<q
    for t in (s,q):
        assert all(t%l for l in range(2,isqrt(t)+1))
    assert C in (1,3,5)
    for l in {2,3,s,q,C}-{1}:
        assert any(pow(a,p-1,p)==1 and pow(a,(p-1)//l,p)!=1 for a in range(2,257))
    assert fk.is_inert(p) and fk.top_prime(p)==q
    h,g=fk.periods(p)
    assert lcm(h,g)==D
    for a,o in ((9,h),(25,g)):
        assert pow(a,o,p)==1
        assert all(pow(a,o//t,p)!=1 for t in (3,s,q) if o%t==0)
    assert pow(3,(p-1)//2,p)==p-1   # parity 10 active
    return p,h,g


def joint(D, s, p, t):
    # Number of elements in the common kernel with second coordinate 1.
    # Both first axes project onto full order s.
    assert D%s==0
    a,b=pow(9,D//s,p),pow(9,D//s,t)
    c,d=pow(25,D//s,p),pow(25,D//s,t)
    assert a!=1 and b!=1
    u=v=1
    count=0
    for _ in range(s):
        count+=int(u==c and v==d)
        u,v=u*a%p,v*b%t
    assert u==v==1 and count in (0,1)
    return count


def rectangles():
    for q,ss,Cs in [(3533,(3187,3449),(1,3)),(3000289,(1928093,2269103),(3,5))]:
        ranks=set()
        for s in ss:
            D=3*s*q
            i=((D**4).bit_length()-1)//3
            z=[certify_order(D,C,q,s) for C in Cs]
            p,t=z[0][0],z[1][0]
            ratios=tuple((D//h,D//g) for _,h,g in z)
            shared=tuple(joint(D,l,p,t) for l in (3,s,q))
            assert shared==(1,0,0)
            ranks.add((i,ratios,shared))
            print("rectangle",q,D,Cs,p,t,"i",i,"axis ratios",ratios,"shared",shared)
        assert len(ranks)==1


def graph():
    # All 3 by 4 binary matrices. The chosen toy thresholds are unrelated
    # to j >= 2^8192. A row is eligible at size >= 2, two fixed columns
    # need two (or three) rows, and all eligible rows share one cell.
    shapes=counts=late=empty=rigid=0
    keys=tuple(permutations(range(4),2))
    for threshold in (2,3):
        for mask in range(1<<12):
            A={k for k in range(12) if mask>>k&1}
            bill=defaultdict(set)
            first={}
            step=0
            while A:
                rows=[{k%4 for k in A if k//4==row} for row in range(3)]
                drop={4*r+c for r,R in enumerate(rows) if len(R)<2 for c in R}
                for a,b in keys:
                    hits={r for r,R in enumerate(rows) if a in R and b in R}
                    if not hits or len(hits)>=threshold:continue
                    if (a,b) in first:
                        assert hits<=first[a,b]
                    else:
                        first[a,b]=hits
                    bill[a,b].update(hits)
                    drop.update(4*r+a for r in hits)
                    counts+=1
                if not drop:
                    assert all(sum({u,v}<=R for R in rows)>=threshold for R in rows
                               for u in R for v in R if u!=v)
                    rigid+=1
                    break
                assert drop<=A
                A-=drop
                step+=1
                assert step<=12
            empty+=not A
            late+=step>=2
            for key,hits in bill.items():
                assert len(hits)<=len(first[key])<threshold
            shapes+=1
    assert empty+rigid==shapes and late and rigid
    # Segmented versions including a later external deletion: each
    # first trigger pays all future triggers at the same record and segment.
    cases=0
    for order in permutations(range(5)):
        for n in (1,2,3,4):
            for ticks in (1,6,7,8,13,15,17):
                R=F(ticks,3)
                charged=set()
                for i in range(6):
                    U=set(order[i:])
                    for b in range(n):
                        H={d for d in U if n*d//5==b}
                        if len(H)<R/n:
                            charged.update(H)
                assert len(charged)<R or not charged
                cases+=1
    print("binary arrays",shapes,"empty",empty,"nonempty",rigid,
          "at least two deletion rounds",late,"ordered triggers",counts,
          "binned tests",cases)


if __name__=="__main__":
    constants()
    small_table()
    rectangles()
    graph()
