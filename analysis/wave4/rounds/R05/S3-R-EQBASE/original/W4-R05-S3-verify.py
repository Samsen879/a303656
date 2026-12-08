#!/usr/bin/env python3
"""R05 S3 independent certificate checker. Python >=3.10, standard library.
Put W4-R05-S3-certificates.json next to this file. Optional:
  python3 -I W4-R05-S3-verify.py --fibrekit /path/to/the/attached/fibrekit.py
"""
import argparse
import hashlib
import importlib.util
import json
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt, lcm, prod
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O: the checker uses assertions.")
DATA = json.loads(Path(__file__).with_name("W4-R05-S3-certificates.json").read_text())
PRED = {int(p): tuple(fs) for p, fs in DATA["p_minus_one"].items()}
CLASSES = tuple(product((0, 1), repeat=2))
U = tuple(t for t in range(315) if gcd(t, 315) == 1)
HEAD = (7, 11, 19, 31, 43, 71, 127, 211, 379, 631, 883)
DIRS = tuple(map(tuple, DATA["directions"]))
PAIR = (106, 211)
RHO = Fraction(18520384233458209196040393208082700333997829589361407979406006857115294860370327,
               54561396022607687392173807887210096745278574311753001518406753441168752640000000)
A = Fraction(6874875274731840188590607842634597918346407283563171416247840059494119681267,
             1075101399460249997875345968220888605818297030773458157998162629382635520000000)

def trial(n):
    out = []
    q = 2
    while q*q <= n:
        while n % q == 0:
            out.append(q)
            n //= q
        q += 1
    if n > 1:
        out.append(n)
    return tuple(out)

@cache
def prime(p):
    if p <= 10000:
        return p >= 2 and all(p % q for q in range(2, isqrt(p)+1))
    fs = PRED[p]
    assert prod(fs) == p-1 and all(prime(q) for q in fs)
    for q in set(fs):
        assert any(pow(a, p-1, p) == 1 and gcd(pow(a, (p-1)//q, p)-1, p) == 1
                   for a in range(2, 256))
    return True

def factors_of_predecessor(p):
    return PRED[p] if p in PRED else trial(p-1)

@cache
def order(g, p):
    h = p-1
    for q in sorted(set(factors_of_predecessor(p))):
        while h % q == 0 and pow(g, h//q, p) == 1:
            h //= q
    assert pow(g, h, p) == 1
    assert all(pow(g, h//q, p) != 1 for q in set(factors_of_predecessor(p)) if h % q == 0)
    return h

def support():
    roots = DATA["support_factorizations"]
    for n, fs in zip((3**35-1, 3**315+1, 5**315-1, 5**63+1), roots, strict=True):
        assert prod(fs) == n and all(prime(p) for p in fs)
    ps = sorted({p for fs in roots for p in fs if p > 3 and p % 4 == 3})
    assert len(ps) == 35
    return tuple(ps)

S = support()

@cache
def sign(p, c):
    return pow(3, c[0]*((p-1)//2), p), pow(5, c[1]*((p-1)//2), p)

def value(p, c, x, y):
    a, b = sign(p, c)
    return (a*pow(9,x,p) + b*pow(25,y,p)) % p

@cache
def ray_orders(p, d):
    m, n = order(9, p), order(25, p)
    return m//gcd(m,d[0]), n//gcd(n,d[1])

@cache
def geometry(d):
    heads, tails = [], {}
    for p in S:
        a,b = ray_orders(p,d)
        assert 315%a == 0 or 315%b == 0
        h = lcm(a,b)
        r = h//gcd(h,315)
        if r == 1:
            heads.append(p)
            continue
        qs = frozenset(q for q in factors_of_predecessor(p) if r%q == 0)
        D = r
        for q in qs:
            if 315%q:
                D = D//q*(q-1)
        tails[p] = (r, qs, D)
    return tuple(heads), tails

HEADS, TAIL = geometry((3,1))
assert HEADS == HEAD
P = tuple(TAIL)
B = {p:TAIL[p][1] for p in P}
WIDTH = {p:TAIL[p][2] for p in P}
MULT = Counter(q for coords in B.values() for q in coords)

GROUPS = {3:[271,70755931], 5:[1051,24151,755551,28546729429051],
              11:[34651,23792163643711], 13:[547,1171],
              17:[169831,2161279,2664097031,17982707297185911173328698426234220871],
              19:[11971,519499], 31:[19531], 37:[23311,30516557898331], 41:[5167],
              59:[387631], 61:[3369031], 181:[7603], 1093:[1692416503]}

def first_width(q):
    return q if 315%q == 0 else q-1

def digit_modulus(q):
    n=q
    while 315%n == 0:
        n*=q
    return n

@cache
def Z(I):
    if not I:
        return Fraction(1)
    p, *rest = I
    others = tuple(q for q in rest if B[q].isdisjoint(B[p]))
    return Z(tuple(rest)) - Z(others)/WIDTH[p]

def check_tail():
    assert len(P) == 24
    assert all(m <= first_width(q) for q,m in MULT.items())
    mass = sum(Fraction(1,WIDTH[p]) for p in P)
    assert mass < Fraction(24,25)
    elementary=[(271,), (1051,24151), (547,1171), (5167,), (7603,), (11971,), (19531,), (23311,), (34651,)]
    supports=[set.union(set(),*(set(B[p]) for p in group)) for group in elementary]
    assert all(s.isdisjoint(t) for i,s in enumerate(supports) for t in supports[:i])
    Q=prod(1-sum(Fraction(1,WIDTH[p]) for p in group) for group in elementary)
    rest=sorted(WIDTH[p] for p in P if all(p not in group for group in elementary))
    assert Q==Fraction(232883833,684288000) and len(rest)==13
    assert all(a>=b for a,b in zip(rest,[576]+[3780]*3+[15720]*9))
    assert Q-Fraction(1,576)-Fraction(3,3780)-Fraction(9,15720)>Fraction(1,3)
    assert Z(P) == RHO and RHO > Fraction(1,3)
    groups = GROUPS
    assert sorted(p for ps in groups.values() for p in ps) == sorted(P)
    for q, ps in groups.items():
        assert len(ps) < first_width(q) and all(q in B[p] for p in ps)
    forcing = (271,1051,34651,547,11971,19531,23311,5167,7603,2161279,387631,3369031,1692416503)
    assert all(B[p].isdisjoint(B[q]) for i,p in enumerate(forcing) for q in forcing[:i])
    K = 315*prod(min(B[p]) for p in forcing)
    assert K == 315*prod(groups) == 7307490017137950364725
    print("support and lift:",len(S),len(HEAD),len(P),"sum =",mass,"K =",K)
    print("one-phase minimum =",RHO)

def head_events(c, direction, ps):
    E={}
    for p in ps:
        labels={}
        for i,t in enumerate(U):
            z=value(p,c,t*direction[0],t*direction[1])
            labels[z]=labels.get(z,0) | (1<<i)
        E[p]=labels
    return E

def head_search(E, k, collect=False):
    """Decide <=k, or return ALL distinct final masks of size <=k.
    collect=True includes an explicit empty choice at every prime (z=0).
    """
    if k<0:
        return set(),0
    found,seen=set(),set()
    def visit(W,ps):
        key=W,ps
        if key in seen:return
        seen.add(key)
        if not ps:
            if W.bit_count()<=k:found.add(W)
            return
        options=[]
        for p in ps:
            masks={m&W for m in E[p].values()}
            if collect or masks=={0}:masks.add(0)
            else:masks.discard(0)
            sizes={m:m.bit_count() for m in masks}
            options.append((max(sizes.values()),-len(masks),p,sizes))
        lower=W.bit_count()-sum(item[0] for item in options)
        # If a pair cannot realize its two maxima disjointly, subtract one
        # from the capacity of that pair. All charged pairs are disjoint.
        if k-5<=lower<=k:
            maxima={p:[m for m,v in sizes.items() if v==mx] for mx,_,p,sizes in options}
            while maxima and lower<=k:
                p=min(maxima,key=lambda q:len(maxima[q]))
                a=maxima.pop(p)
                q=next((q for q,b in maxima.items() if all(x&y for x in a for y in b)),None)
                if q is not None:
                    lower+=1
                    del maxima[q]
        if lower>k:return
        _,_,p,sizes=max(options)
        rest=tuple(q for q in ps if q!=p)
        for m in sizes:
            visit(W^m,rest)
    visit((1<<len(U))-1,tuple(E))
    return found,len(seen)

def mask_survivors(E, labels):
    w=(1<<len(U))-1
    for p,z in labels.items():
        w &= ~E[p].get(z,0)
    return tuple(t for i,t in enumerate(U) if w>>i&1)

def assign_digits(tails):
    # Each tail chooses one coordinate; leave at least one digit free in each.
    slots={p:[(q,i) for q in sorted(qs) for i in range(min(len(tails),first_width(q)-1))]
           for p,(_,qs,_) in tails.items()}
    owners={}
    def augment(p,seen):
        for s in slots[p]:
            if s in seen:continue
            seen.add(s)
            if s not in owners or augment(owners[s],seen):
                owners[s]=p
                return True
        return False
    assert all(augment(p,set()) for p in tails)
    assert Counter(owners.values())==Counter({p:1 for p in tails})
    assert all(q in tails[p][1] for (q,i),p in owners.items())
    return owners

def zero_directions():
    fs={int(n):ls for n,ls in DATA["direction_zero_factors"].items()}
    assert len(DIRS)==33 and len(set(DIRS))==33
    for r,s in DIRS:
        x=3**max(r,0)*5**max(-s,0)
        y=3**max(-r,0)*5**max(s,0)
        for n in (abs(x-y),x+y):
            if n==1:continue
            row=fs[n]
            assert prod(row)==n and all(prime(p) for p in row)
            assert all(sign(p,(1,1))==(1,1) for p in row if p>3 and p%4==3)
    assert value(23,(0,1),33,11)==0 and gcd(11,315)==1 and 23 not in S

def all_directions():
    cert=iter(DATA["direction_head_tests"])
    grid=[];nodes=0
    for d in DIRS:
        H,T=geometry(d)
        assign_digits(T)
        line=[]
        for c in CLASSES:
            k,wit=next(cert)
            E=head_events(c,d,H)
            labels=dict(wit)
            assert len(labels)==len(wit) and set(labels)<=set(H)
            assert all(0<=z<p for p,z in wit)
            assert len(mask_survivors(E,labels))==k
            found,n=head_search(E,k-1)
            assert not found
            nodes+=n
            line.append(k)
        grid.append(tuple(line))
    assert next(cert,None) is None
    assert sum(v>0 for row in grid for v in row)==65
    assert sum(min(row)>0 for row in grid)==13 and sum(max(row)==0 for row in grid)==13
    assert grid[DIRS.index((3,1))]==(2,2,4,3)
    print("direction minima:",grid)
    print("positives 65/132; distinct lower-search nodes =",nodes)

def collisions():
    rows=((211,35,68,113,(121,79),(113,87),200),(271,135,61,502,(187,238),(10,144),154),
          (1171,585,92,197,(549,625),(978,196),3),(1171,585,122,203,(202,350),(547,5),552))
    for p,h,a,b,x,y,z in rows:
        assert lcm(*ray_orders(p,(3,1)))==h and gcd(h,a)==gcd(h,b)==1
        assert (pow(729,a,p),pow(25,a,p))==x and (pow(729,b,p),pow(25,b,p))==y
        assert x!=y and sum(x)%p==sum(y)%p==z!=0
    assert all(any((b-a)%gcd(d,h)==0 for p,h,a,b,x,y,z in rows) for d in range(1,315))
    assert all((b-a)%gcd(315,h)!=0 for p,h,a,b,x,y,z in rows)
    for j,d in enumerate((45,91,35,189)):
        assert all(((b-a)%gcd(d,h)==0)==(i==j) for i,(p,h,a,b,x,y,z) in enumerate(rows))
    extras=((127,1,8,119,(3,)),(1171,92,197,3,(9,13)),(5167,25,247,3829,(9,41)),
            (7603,2816,3359,3053,(7,)),(11971,731,941,1921,(9,19)),
            (23311,1087,3817,16189,(9,37)),(24151,1018,3916,6663,(5,)))
    for p,t,u,z,clause in extras:
        h=lcm(*ray_orders(p,(3,1)))
        assert gcd(t,h)==gcd(u,h)==1 and (u-t)%h
        assert value(p,(0,0),3*t,t)==value(p,(0,0),3*u,u)==z
        blockers=[]
        for q in set(factors_of_predecessor(p)):
            if h%q:continue
            power=q
            while (u-t)%power==0:power*=q
            if h%power==0:blockers.append(power)
        assert sorted(blockers)==list(clause)
    assert 105*13*19*37*41==39343395
    assert gcd(122,4095)==gcd(3713,4095)==1 and 122%63==3713%63 and 3713%585==203
    freeze={1}
    for p in S:
        starts={lcm(k,h) for k in freeze for h in ray_orders(p,(3,1))}
        freeze={k for k in starts if not any(d<k and k%d==0 for d in starts)}
    other=5178269407010521329632236819884068894163704331238379333609205
    assert freeze=={315,other} and other%315
    for d,p,c,t,u,z in [(455,19,(0,0),5,7,16),(2457,11971,(1,0),82,649,386)]:
        h=lcm(*ray_orders(p,(3,1)))
        assert gcd(t,h)==gcd(u,h)==1 and (u-t)%gcd(h,d)==0 and (u-t)%h!=0
        assert value(p,c,3*t,t)==value(p,c,3*u,u)==z
    labels=dict(zip(HEAD,(5,9,5,9,21,60,89,97,105,369,729),strict=True))
    expected_hits=(
        [(1,),(),(),(8,),(),(),(),(),(),(),()],
        [(2,),(4,),(1,),(13,),(1,19),(2,6),(4,),(27,),(31,),(16,104),(52,)])
    for j,p in enumerate(HEAD):
        h=lcm(*ray_orders(p,(3,1)))
        for s in (1,2):
            assert tuple(t for t in range(h) if gcd(t,h)==1 and value(p,(0,0),3*t,s*t)==labels[p])==expected_hits[s-1][j]
    for s in (1,2):
        assert all(ray_orders(p,(3,1))==ray_orders(p,(3,s)) for p in HEAD)
        hits=Counter(sum(value(p,(0,0),3*t,s*t)==z for p,z in labels.items()) for t in U)
        assert hits==(Counter({0:54,1:90}) if s==1 else Counter({1:79,2:56,3:9}))
        if s==2:
            assert all(any([q for q,z in labels.items() if value(q,(0,0),3*t,2*t)==z]==[p] for t in U) for p in HEAD)
        print("fixed table slope",s,sorted(hits.items()))

@cache
def phase_values(p,c,v):
    h=lcm(*ray_orders(p,(3,1)))
    assert p<=1_000_000
    return {value(p,c,3*t,t) for t in range(v,lcm(315,h),315) if gcd(t,h)==1}

def optimum_with_exclusions(ex):
    """For each p in ex, forbid activation in at least one of the two phases."""
    ex=tuple(ex)
    best=None
    for i in range(1<<(len(ex)-1)):  # symmetry under phase interchange
        missing={p for j,p in enumerate(ex) if i>>j&1}
        left=tuple(p for p in P if p not in missing)
        right=tuple(p for p in P if p not in set(ex)-missing)
        score=Z(left)+Z(right)
        if best is None or score<best:best=score
    return best

def long_data(p,c):
    a,b=sign(p,c)
    if 315%order(729,p):
        return 729,25,a,b
    return 25,729,b,a

def signature(p,c,v,z):
    g,short,coef,frozen=long_data(p,c)
    h=order(g,p);d=gcd(h,315)
    x=(z-frozen*pow(short,v,p))*coef%p  # coef is its own inverse
    if x==0 or pow(x,h//d,p)!=pow(g,(h//d)*(v%d),p):return None
    if any(pow(x,h//q,p)==1 for q in set(factors_of_predecessor(p)) if h%q==0):return None
    out={}
    for q in B[p]:
        if MULT[q]==1:continue
        n=digit_modulus(q)
        assert h%n==0
        root=pow(g,h//n,p);y=pow(x,h//n,p)
        out[q]=next(i for i in range(n) if pow(root,i,p)==y)
    return out

def check_two_phase():
    assert len(U)==144 and 3*RHO>144*A and Fraction(1,157)<A<Fraction(1,156)
    six={(1,106),(1,211),(58,163),(58,268),(106,211),(163,268)}
    for idx,c in enumerate(CLASSES[:2]):
        E=head_events(c,(3,1),HEAD)
        masks,n=head_search(E,2,collect=True)
        assert {tuple(v for i,v in enumerate(U) if w>>i&1) for w in masks}==six
        small=(271,34651,1171)
        for v,w in six-{PAIR}:
            assert all(phase_values(p,c,v).isdisjoint(phase_values(p,c,w)) for p in small)
        assert optimum_with_exclusions(small)>144*A
        excl=[p for p in P if p<=1_000_000 and phase_values(p,c,106).isdisjoint(phase_values(p,c,211))]
        for p in P:
            if p<=1_000_000:continue
            g,short,_,_=long_data(p,c)
            if pow(short,105,p)==1 and 105%gcd(315,order(g,p)):
                excl.append(p)
        assert len(excl)==9 and optimum_with_exclusions(excl)==144*A
        tab={int(p):z for p,z in DATA["two_phase_upper_tables"][idx].items()}
        assert set(tab)==set(S) and all(0<z<p for p,z in tab.items())
        assert mask_survivors(E,{p:tab[p] for p in HEAD})==PAIR
        total=Fraction(0)
        for v in PAIR:
            boxes={p:b for p in P if (b:=signature(p,c,v,tab[p])) is not None}
            for p, bp in boxes.items():
                for q,bq in boxes.items():
                    if p<q and B[p]&B[q]:
                        assert any(bp[j]!=bq[j] for j in B[p]&B[q])
            total+=Z(tuple(p for p in P if p in boxes))
        assert total==sum(direct_measure(c,v,tab) for v in PAIR)
        assert total==144*A
        print("exact global two-phase optimum",c,A,"head enumeration nodes",n)
    example=dict(zip(HEAD,(3,7,13,27,35,44,95,200,32,385,680),strict=True))
    E=head_events((0,0),(3,1),HEAD)
    assert mask_survivors(E,example)==(58,268)
    assert [sorted(phase_values(271,(0,0),v)) for v in (58,268)]==[[87,184,190],[117,133,211]]
    assert all(phase_values(1051,(0,0),v)=={114,163,492,599,867} for v in (58,268))

B10=Fraction(5400160565466914114253065276170518407016257802867437543792176286556978822751291,
             359391039248140713575472795090982762516402150287127441387957221822195302400000000)
C11=Fraction(1424876550189994347187109116055656973953796863246179604163493386440188431754508559,
             136185244472428787730865824486476401476215321482135491789943256589157206589440000000)
TRIPLE=(62,197,272)
QUADS=((29,134,209,314),(29,104,209,239))
LARGE_LABELS=(5291672781685909325859454413420812982,17214426203399959042620439502391134065)

def check_pairing():
    p=max(P)
    for j,(W,z,i,k,e) in enumerate(zip(QUADS,LARGE_LABELS,(3,0),(0,2),
                                       (75+315*44240347796,-75+315*21563890700),strict=True)):
        u=pow(729,e,p);s=pow(25,W[i],p);t=pow(25,W[k],p)
        assert (t+(t-s)*pow(u-1,-1,p))%p==z
        assert all(signature(p,(1,0),v,z) is not None for v in W)
        assert tuple(v for v in QUADS[1-j] if signature(p,(1,0),v,z) is not None)==(29,209)

def fast_phase(p,c,v):
    """One short-term value, no iteration over a complete prime field."""
    g,short,a,b=long_data(p,c);h=order(g,p)
    x=a*pow(g,v,p)%p;step=pow(g,315,p);y=b*pow(short,v,p)%p
    out=set()
    for j in range(h//gcd(315,h)):
        if gcd(v+315*j,h)==1:out.add((x+y)%p)
        x=x*step%p
    return out

@cache
def projected_masks(p,c):
    assert p<=169831
    h=lcm(*ray_orders(p,(3,1)));d=gcd(h,315)
    classes={}
    for i,v in enumerate(U):
        classes[v%d]=classes.get(v%d,0)|(1<<i)
    out={}
    for a,mask in classes.items():
        for z in fast_phase(p,c,a):out[z]=out.get(z,0)|mask
    return tuple(set(out.values()))

def maximal(ms):
    return tuple(m for m in ms if not any(m!=n and m&n==m for n in ms))

def local_masks(p,c,W):
    if p<=1_000_000 or p==2161279:
        raw={}
        for i,v in enumerate(W):
            for z in fast_phase(p,c,v):raw[z]=raw.get(z,0)|(1<<i)
        return maximal(set(raw.values()))
    g,short,_,_=long_data(p,c);d=gcd(315,order(g,p));h=order(short,p)
    bad=[(1<<i)|(1<<j) for i in range(len(W)) for j in range(i)
         if (W[i]-W[j])%h==0 and (W[i]-W[j])%d]
    return maximal({m for m in range(1,1<<len(W)) if all(m&b!=b for b in bad)})

def relaxed_optimum(c,W,goal,missing_prime=None):
    """Return the best relaxed sum <= goal, or None if every sum exceeds it."""
    k=len(W);full=(1<<k)-1
    rows=[(p,tuple(full^(1<<i) for i in range(k)) if p==missing_prime else local_masks(p,c,W)) for p in P]
    constraints=sorted(((p,ms) for p,ms in rows if full not in ms),key=lambda pair:WIDTH[pair[0]])
    best=None;nodes=0
    def search(j,sets):
        nonlocal best,nodes
        nodes+=1
        base=sum(Z(a) for a in sets)
        if base>goal or (best is not None and base>=best):return
        if j==len(constraints):
            best=base
            return
        lower=base
        for p,ms in constraints[j:]:
            costs=[Z(tuple(q for q in s if q!=p))-Z(s) for s in sets]
            lower+=min(sum(costs[i] for i in range(k) if not (m>>i&1)) for m in ms)
        if lower>goal or (best is not None and lower>=best):return
        p,ms=constraints[j]
        for m in ms:
            search(j+1,[s if m>>i&1 else tuple(q for q in s if q!=p) for i,s in enumerate(sets)])
    search(0,[P]*k)
    return best,nodes

def direct_measure(c,v,tab):
    """Inclusion-exclusion with compatible CRT digits on connected components."""
    atoms={}
    widths={}
    for p,z in tab.items():
        if p not in TAIL:continue
        g,short,A,B0=long_data(p,c);h=order(g,p);d=gcd(h,315)
        x=(z-B0*pow(short,v,p))*A%p
        if pow(x,h,p)!=1 or any(pow(x,h//q,p)==1 for q in set(factors_of_predecessor(p)) if h%q==0):continue
        if pow(x,h//d,p)!=pow(g,v*(h//d),p):continue
        atoms[p]={};widths[p]={}
        for q in B[p]:
            extra=1
            while TAIL[p][0]%(extra*q)==0:extra*=q
            widths[p][q]=first_width(q)*(extra//q)
            if MULT[q]==1:continue
            modulus=digit_modulus(q)*(extra//q)
            root=pow(g,h//modulus,p);target=pow(x,h//modulus,p)
            idx=next(i for i in range(modulus) if pow(root,i,p)==target)
            atoms[p][q]=(modulus,idx)
    left=set(atoms);total=Fraction(1)
    while left:
        component={left.pop()}
        while True:
            touching={p for p in left if any(B[p]&B[q] for q in component)}
            if not touching:break
            component.update(touching)
            left.difference_update(touching)
        ps=sorted(component)
        assert len(ps)<=12
        result=Fraction(0)
        for mask in range(1<<len(ps)):
            selected=[p for i,p in enumerate(ps) if mask>>i&1]
            digits={};joint_widths={};consistent=True
            for p in selected:
                for q,width in widths[p].items():
                    joint_widths[q]=max(width,joint_widths.get(q,1))
                for q,(modulus,a) in atoms[p].items():
                    if q in digits:
                        n,b=digits[q]
                        if (a-b)%min(n,modulus):consistent=False
                        if n>=modulus:continue
                    digits[q]=(modulus,a)
            if consistent:
                result+=Fraction((-1)**len(selected),prod(joint_widths.values()))
        total*=result
    return total

def more_controls():
    c=(0,0);v=1
    same={p:value(p,c,3*v,v) for p in (547,1171)}
    different=same.copy()
    different[1171]=value(1171,c,3*316,316)
    assert direct_measure(c,v,same)==Fraction(11,12)
    assert direct_measure(c,v,different)==Fraction(5,6)==Z((547,1171))
    E=head_events((0,0),(3,2),HEAD)
    counts=[]
    for p in HEAD:
        found,n=head_search({q:m for q,m in E.items() if q!=p},0)
        assert not found
        counts.append(n)
    print("eleven deletion tests on second slope =",counts,"shared-digit controls",same,different)

def audit_measure(c,W,tab):
    E=head_events(c,(3,1),HEAD)
    assert set(tab)==set(S) and all(0<z<p for p,z in tab.items())
    assert mask_survivors(E,{p:tab[p] for p in HEAD})==W
    total=0
    for v in W:
        boxes={p:s for p in P if (s:=signature(p,c,v,tab[p])) is not None}
        for p,s in boxes.items():
            for q,t in boxes.items():
                if p<q and B[p]&B[q]:
                    assert any(s[a]!=t[a] for a in B[p]&B[q])
        total+=Z(tuple(p for p in P if p in boxes))
    assert total==sum(direct_measure(c,v,tab) for v in W)
    return total/144

def higher_classes():
    small=(271,1051,34651,547,1171,11971,19531,23311,5167,7603,24151,169831)
    gap=Fraction(3040670561242175462782916562476156324066888234090269617941,
                 29059963747279786446688867147789306260887905480301103385977815040000000)
    cases=(((1,0),5,B10,QUADS,False),((1,1),3,C11,(TRIPLE,),False),((1,0),5,B10+gap,QUADS,True))
    for c,k,goal,shapes,restricted in cases:
        E=head_events(c,(3,1),HEAD)
        boosts={p:Z(tuple(q for q in P if q!=p))-RHO for p in P}
        m271=maximal(set(projected_masks(271,c)))
        assert len(m271)==20
        for m in m271:
            outside={p:{z:b&~m for z,b in vs.items()} for p,vs in E.items()}
            # The |m| artificially immutable bits force one additional survivor.
            assert not head_search(outside,m.bit_count())[0]
        assert (k+1)*RHO+boosts[271]>144*goal
        ws,hnodes=head_search(E,k,True)
        sizes=Counter(w.bit_count() for w in ws)
        possible={w:w.bit_count()*RHO for w in ws}
        for p in small:
            masks=projected_masks(p,c)
            for w in list(possible):
                misses=w.bit_count()-max((w&m).bit_count() for m in masks)
                possible[w]+=misses*boosts[p]
                if possible[w]>144*goal:del possible[w]
        seen=set();nodes=0
        for m in possible:
            W=tuple(v for i,v in enumerate(U) if m>>i&1)
            opt,n=relaxed_optimum(c,W,144*goal,23792163643711 if restricted and W in QUADS else None)
            nodes+=n
            if opt is not None:
                assert opt==144*goal
                seen.add(W)
        assert seen==set(shapes)
        print("global lower",c,goal,"head sizes/counts",dict(sorted(sizes.items())),
              "head nodes",hnodes,"after marginal filter",len(possible),"mask nodes",nodes)
    for i,(c,W) in enumerate([((1,0),QUADS[0]),((1,0),QUADS[1]),((1,1),TRIPLE)]):
        tab={int(p):z for p,z in DATA["upper_tables_higher_classes"][i].items()}
        u=audit_measure(c,W,tab);g=C11 if c==(1,1) else B10
        if c==(1,1):
            assert u==g
        else:
            assert 0<u-g<Fraction(1,9*10**12)
            assert u-g==gap
        print("real full table",c,W,"gap =",u-g,"upper =",u)
    check_pairing()

def crt(a,m,b,n):
    d=gcd(m,n)
    assert (a-b)%d==0
    new_mod=m//d*n
    k=((b-a)//d)*pow(m//d,-1,n//d)%(n//d)
    return (a+k*m)%new_mod,new_mod

def unit_witness(c,targets):
    """Input primes are assumed inert. Every nonzero label must be in S."""
    assert all(0<=z<p and (z==0 or p in S) and p>3 and p%4==3 for p,z in targets.items())
    v=next(t for t in U if all(value(p,c,3*t,t)!=targets[p] for p in HEAD if p in targets))
    a,k=v,315
    for q,assigned in GROUPS.items():
        n=digit_modulus(q)
        forbidden=set()
        for p in assigned:
            if p not in targets or targets[p]==0:continue
            g,short,A,B0=long_data(p,c)
            h=order(g,p)
            x=(targets[p]-B0*pow(short,v,p))*A%p
            shifted=pow(x,h//n,p)
            root=pow(g,h//n,p)
            forbidden.update(i for i in range(n) if pow(root,i,p)==shifted)
        b=next(i for i in range(n) if gcd(i,n)==1 and (v-i)%gcd(315,n)==0 and i not in forbidden)
        a,k=crt(a,k,b,n)
    assert k==7307490017137950364725 and gcd(a,k)==1
    L=lcm(315, *((p-1)//2 for p in targets.keys() | set(S)))
    free=L
    while (d:=gcd(free,k))>1:
        free//=d
    t,_=crt(a,k,1,free)
    assert gcd(t,L)==1 and t%315==v
    for p,z in targets.items():
        h=(p-1)//2
        u=(3*t-c[0]*((h+1)//2))%h
        w=(t-c[1]*((h+1)//2))%h
        assert (3**c[0]*pow(9,u,p)+5**c[1]*pow(25,w,p))%p!=z
    return v,a,t

def check_witnesses():
    extra=(23,47,59,67,79,83,103,107,131,139)
    assert all(prime(p) and p not in S for p in extra)
    for c,(_,tab,_) in zip(CLASSES,DATA["panel"],strict=True):
        cases=[{},dict.fromkeys(extra,0),{int(p):z for p,z in tab.items()}|dict.fromkeys(extra,0)]
        cases.append({p:value(p,c,3,1) for p in S}|dict.fromkeys(extra,0))
        for labels in cases:
            unit_witness(c,labels)
    table={int(p):z for p,z in DATA["two_phase_upper_tables"][0].items()}|dict.fromkeys(extra,0)
    v,a,t=unit_witness((0,0),table)
    print("constructive witness on first extremal table + ten zeros: v =",v,"a =",a,"t =",t)

def bits(mask):
    while mask:
        bit=mask&-mask
        yield bit.bit_length()-1
        mask^=bit

POINTS=tuple((r*t,s*t) for r,s in DIRS for j in range(8) for t in (2**j,-2**j))
ALL=(1<<len(POINTS))-1

def panel_events(c):
    E={}
    for p in S:
        es={}
        for i,(x,y) in enumerate(POINTS):
            z=value(p,c,x,y)
            assert z!=0
            es[z]=es.get(z,0)|(1<<i)
        E[p]=es
    return E

def verify_tree(W,es,node,K):
    if isinstance(node,list):
        p,z,yes,no=node
        assert p in es and z in es[p]
        keep=es.copy()
        masks=keep.pop(p)
        n=verify_tree(W&~masks[z],keep,yes,K)
        other=es.copy()
        other[p]={v:m for v,m in es[p].items() if v!=z}
        return 1+n+verify_tree(W,other,no,K)
    if node=="count":
        lower=W.bit_count()-sum(max(((W&m).bit_count() for m in vs.values()),default=0) for vs in es.values())
        assert lower>=K
    else:
        weights={}
        for key,indices in node["weights"].items():
            j=int(key)
            assert 0<j<=1000
            for i in indices:
                assert 0<=i<len(POINTS) and W>>i&1 and i not in weights
                weights[i]=j
        def weight(m):
            return sum(weights.get(i,0) for i in bits(m&W))
        lower=sum(weights.values())-sum(max((weight(m) for m in vs.values()),default=0) for vs in es.values())
        assert lower>1000*(K-1)
    return 1

def can_cover(W,es):
    initial={p:{m&W for m in es[p].values() if (m&W).bit_count()>=2} for p in es}
    nodes=0
    def visit(w,ps,free):
        nonlocal nodes
        nodes+=1
        if w.bit_count()<=free+len(ps):return True
        options=[]
        for p in ps:
            multi=sorted((m.bit_count(),m) for m in {a&w for a in initial[p]} if m.bit_count()>=2)
            if multi:options.append((multi[-1][0],-len(multi),p,multi))
        if w.bit_count()>free+len(ps)+sum(cap-1 for cap,_,_,_ in options):return False
        _,_,p,multi=max(options)
        rest=tuple(q for q in ps if q!=p)
        return any(visit(w^m,rest,free) for n,m in reversed(multi)) or visit(w,rest,free+1)
    return visit(W,tuple(es),0),nodes

def check_panels():
    assert len(POINTS)==len(set(POINTS))==528
    keep_dir=(4,7,9,21,26,27,29)
    dropped=(65,117,157,348,444,447,474,475,476,477)
    W102=sum(1<<i for i in range(528) if i//16 in keep_dir and i not in dropped)
    assert W102.bit_count()==102
    for c,(K,wit,tree),expected in zip(CLASSES,DATA["panel"],(117,175,169,116),strict=True):
        es=panel_events(c);w=ALL
        labels={int(p):z for p,z in wit.items()}
        assert set(labels)==set(S) and all(0<z<p for p,z in labels.items())
        for p,z in labels.items():w&=~es[p].get(z,0)
        assert w.bit_count()==K==expected
        n=verify_tree(ALL,es,tree,K)
        result,n102=can_cover(W102,es)
        assert not result
        print("panel",c,"minimum",K,"tree nodes",n,"102-point noncoverage nodes",n102)

def small_box_check():
    catalog=[
      [(211,200,((3,1),(3,5))), (631,385,((1,2),(1,5)))],
      [(211,200,((3,1),(3,5))), (379,154,((2,3),(2,5))), (883,710,((2,1),(8,5)))],
      [(211,200,((3,1),(3,5))), (631,385,((1,2),(1,5)))],
      [(211,200,((3,1),(3,5))), (379,154,((2,3),(2,5)))],
      [(211,185,((3,1),(4,5)))],
      [(211,185,((3,1),(4,5))), (631,486,((2,2),(3,1)))],
      [(211,185,((3,1),(4,5)))],
      [(211,185,((3,1),(4,5))), (631,486,((2,2),(3,1))), (883,173,((2,1),(8,5)))],
    ]
    for j,c in enumerate(CLASSES):
        E=head_events(c,(3,1),HEAD)
        assert len({value(7,c,3*t,t) for t in U})==2
        for s in (1,2):
            assert len({value(7,c,3*t,t) for t in U if t%3==s})==1
            for p,d in [(19,9),(11,5),(31,5),(43,7),(127,7)]:
                assert all(len({U[i]%d for i in bits(m) if U[i]%3==s})<=1 for m in E[p].values())
            exceptional=[]
            for p in (71,211,631,379,883):
                d=9 if p in (379,883) else 5
                assert lcm(d,7,3)%lcm(*ray_orders(p,(3,1)))==0
                for z,m in E[p].items():
                    pairs={(U[i]%d,U[i]%7) for i in bits(m) if U[i]%3==s}
                    if len(pairs)>1:exceptional.append((p,z,tuple(sorted(pairs))))
            assert sorted(exceptional)==sorted(catalog[2*j+s-1])
        k,tab=DATA["direction_head_tests"][4*DIRS.index((3,1))+j]
        assert k==(2,2,4,3)[j] and len(mask_survivors(E,dict(tab)))==k
        print("16-point proof witness",c,[dict(tab)[p] for p in HEAD],mask_survivors(E,dict(tab)))

def five_direction_lower():
    # Let g_i be the number of points still uncovered on direction i after
    # a fixed partial table. Every unused prime may cover an arbitrary point.
    group0=[i for i,(a,b) in enumerate(DIRS) if a%3==0]
    group1=[i for i,(a,b) in enumerate(DIRS) if b%3==0]
    group2=[i for i,(a,b) in enumerate(DIRS) if (a%3)*(b%3)!=0]
    groups=[group0,group1,group2]
    assert sorted(group0+group1+group2)==list(range(33))
    inputs={c:panel_events(c) for c in CLASSES}
    rows=[]
    for ci,d in DATA["five_direction_tables"]:
        c=CLASSES[ci];tab={int(p):z for p,z in d.items()}
        assert set(tab)<=set(S) and all(0<z<p for p,z in tab.items())
        w=ALL
        for p,z in tab.items():w&=~inputs[c][p].get(z,0)
        rows.append((tuple(((w>>(16*i))&65535).bit_count() for i in range(33)),35-len(tab)))
    nodes=leaves=0
    def verify(gs,ct,node):
        nonlocal nodes,leaves
        nodes+=1
        if "mix" in node:
            leaves+=1
            sums=[0]*33;cap=total=0
            for a,weight in node["mix"]:
                assert type(weight)==int and weight>0 and 0<=a<len(rows)
                v,b=rows[a]
                for i in range(33):sums[i]+=weight*v[i]
                cap+=weight*b;total+=weight
            max_sum=sum(sum(sorted((sums[i] for i in g),reverse=True)[:k]) for g,k in zip(gs,ct,strict=True))
            assert max_sum-cap<total
            return
        i=node["split"];left=node["left"];rest=[t for t in gs[i] if t not in left]
        assert len(set(left))==len(left) and set(left)<set(gs[i]) and left
        ns=gs[:i]+[left,rest]+gs[i+1:]
        n=ct[i]
        options=range(max(0,n-len(rest)),min(n,len(left))+1)
        assert {str(k) for k in options}==set(node["children"])
        for k in options:
            verify(ns,ct[:i]+[k,n-k]+ct[i+1:],node["children"][str(k)])
    trees=DATA["five_direction_tree"]
    all_counts={(a,b,5-a-b) for a in range(6) for b in range(6-a)}
    assert {tuple(ct) for ct,_ in trees}==all_counts
    for ct,t in trees:verify(groups,ct,t)
    print("five-direction impossibility:",len(rows),"partial tables,",nodes,"nodes,",leaves,"integer leaves")

def inclusion_minimal_102():
    E=panel_events((0,0))
    W=sum(1<<i for i in range(528) if i//16 in (4,7,9,21,26,27,29)
          and i not in (65,117,157,348,444,447,474,475,476,477))
    found=0
    for c,d in DATA["critical_102"]:
        assert tuple(c)==(0,0)
        Ds={int(p):z for p,z in d.items()}
        assert set(Ds)<=set(S) and all(0<z<p for p,z in Ds.items())
        w=W
        for p,z in Ds.items():w&=~E[p].get(z,0)
        assert w.bit_count()==35-len(Ds)+1
        found|=w
    assert found==W
    print("individual deletions: 102/102 covered after deletion in class 00;",
          len(DATA["critical_102"]),"partial tables")

def cylinders():

    b={p:B[p]&GROUPS.keys() for p in P}
    w={p:prod(first_width(q) for q in b[p]) for p in P}
    @cache
    def z(I):
        if not I:return Fraction(1)
        p,*I=I
        return z(tuple(I))-z(tuple(j for j in I if b[p].isdisjoint(b[j])))/w[p]
    assert z(P)==Fraction(65562573189599,1870420377600000)
    print('minimum safe cylinder fraction',z(P))
    sizes={}
    for p in P:
        a=TAIL[p][0];widths=[]
        for q in B[p]:
            e=1
            while a%(e*q)==0:e*=q
            widths.append(e*first_width(q)//q)
        sizes[p]=lcm(*widths)
    capacity=0
    for width in sorted(WIDTH.values(),reverse=True):
        capacity+=1+capacity//(width-1)
    assert capacity==55
    assert min(sizes.values())==3
    for n in (86,87):
        es={p:{j:sum(1<<i for i in range(j,n,a)) for j in range(min(a,n))} for p,a in sizes.items()}
        cover,nodes=can_cover((1<<n)-1,es)
        assert cover==(n==86)
        print('diagonal prefix',n,'coverable',cover,'nodes',nodes)

    n=58
    for width in (3,36,5,12,11,10,18,40,30):
        n-=(n+width-1)//width
    assert n==15
    short_digits={13:11,19:17,31:28,37:28,41:34}
    shortened={}
    for p,(extra,qs,_) in TAIL.items():
        widths=[short_digits.get(q,first_width(q))*(q if extra%(q*q)==0 else 1) for q in qs]
        assert all(extra%(q**3)!=0 for q in qs)
        shortened[p]=lcm(*widths)
    for n in (73,74):
        es={p:{j:sum(1<<i for i in range(j,n,a)) for j in range(min(a,n))} for p,a in shortened.items()}
        cover,nodes=can_cover((1<<n)-1,es)
        assert cover==(n==73)
        print("shortened digit prefix",n,"coverable",cover,"nodes",nodes)

def finite_layers():
    for c,k,expected in zip(CLASSES,(2,2,4,3),((5,8,20),(5,8,20),(10,16,40),(7,13,30)),strict=True):
        E=head_events(c,(3,1),HEAD)
        ws,h=head_search(E,k,True)
        masks=[projected_masks(p,c) for p in (271,1051)]
        best=[1000]*3
        for W in ws:
            m,n=(maximal({a&W for a in options}) for options in masks)
            best[0]=min(best[0],3*k-max(a.bit_count() for a in m))
            best[1]=min(best[1],5*k-max(b.bit_count() for b in n))
            best[2]=min(best[2],min(15*k-5*a.bit_count()-3*b.bit_count()+(a&b).bit_count() for a in m for b in n))
        assert tuple(best)==expected and all(a*(k+1)>=b for a,b in zip((2,4,8),expected))
        print('fixed 271/1051 layers',c,len(ws),best)
def count_heads(c,W,expected):
    E=head_events(c,(3,1),HEAD)
    live=sum(1<<U.index(v) for v in W)
    sizes={}
    for p,ms in E.items():
        sizes[p]=Counter(m for m in ms.values() if not m&live)
        sizes[p][0]=p-len(ms)
        sizes[p]+=Counter() # remove zero counts
    D=tuple(HEAD)
    fixed_goals=((1<<144)-1)^live
    nodes=0
    @cache
    def count(w,ps):
        nonlocal nodes
        nodes+=1
        if not w:return prod(sum(sizes[p].values()) for p in ps)
        if not ps:return 0
        opts=[]
        total=0;union=0
        for p in ps:
            ds=Counter()
            for m,n in sizes[p].items():
                hit=m&w
                ds[hit]+=n
                union|=hit
            mx=max(x.bit_count() for x in ds)
            total+=mx
            opts.append((mx,-len(ds),p,ds))
        if total<w.bit_count() or union!=w:return 0
        mx,_,p,ds=max(opts)
        other=tuple(q for q in ps if q!=p)
        return sum(n*count(w^m,other) for m,n in ds.items() if m.bit_count()+total-mx>=w.bit_count())
    assert count(fixed_goals,D)==expected
    print('head dictionary multiplicity',c,W,expected,'nodes',nodes)

def reconstruction_labels():
    for case,(c,W,p,seed,first3,a,b,z) in enumerate([
        ((1,1),TRIPLE,23792163643711,1,(1,0,2),1995,4416,12192223762579),
        ((1,0),QUADS[0],1692416503,1,(0,1,2),1869,6820,1125204276),
        ((1,0),QUADS[1],1692416503,1,(1,2,0),1681,4111,1680125434),
        ((1,0),QUADS[0],23792163643711,3,(1,2,0),3295,8882,14405396970711),
        ((1,0),QUADS[1],23792163643711,1,(0,2,3),4115,13030,13696847985780),
        ((1,1),TRIPLE,max(P),7,(2,1,0),9715,12405,10350083304604246084659619113977672322)]):
        g,s,A,B=long_data(p,c);T=pow(g,315*seed,p)
        i,j,k=first3
        S=[B*pow(s,v,p)%p for v in W]
        n=(S[j]-S[i])*(pow(T,b,p)-1)%p
        d=(S[k]-S[i])*(pow(T,a,p)-1)%p
        assert (n*S[k]-d*S[j])*pow(n-d,-1,p)%p==z

def all_cylinder_moduli():
    forced={next(iter(B[p])) for p in P if len(B[p])==1}
    assert forced=={3,5,11,13,19,31,37,41,181}
    remaining={p:B[p] for p in P if B[p].isdisjoint(forced)}
    assert remaining=={387631:{59,73},2161279:{17,1009},3369031:{61,263},
                       1692416503:{1093,12289},2664097031:{17,521,4297}}
    assert {q for q in MULT if MULT[q]>=first_width(q)}=={3}
    assert MULT[3]==3 and B[28546729429051]>={3,5}
    minimal={315*prod(forced)*a*b*c*d
             for a,b,c,d in product((59,73),(61,263),(1093,12289),(17,1009*521,1009*4297))}
    assert len(minimal)==24 and min(minimal)==7307490017137950364725
    assert all(k%m for k in minimal for m in minimal if k!=m)
    for k in minimal:
        used={q for q in MULT if (k//315)%q==0}
        assignment={p:(5 if p==28546729429051 else min(used&B[p])) for p in P}
        assert all(q in used&B[p] for p,q in assignment.items())
        assert all(cnt<first_width(q) for q,cnt in Counter(assignment.values()).items())
    print("minimal safe-cylinder moduli by divisibility:",len(minimal),"least",min(minimal))

def large_label_count():
    p=max(P);c=(1,1);W=TRIPLE
    tab={int(q):z for q,z in DATA["upper_tables_higher_classes"][2].items()}
    h=order(729,p);d=gcd(315,h);index=(p-1)//(h//d)
    assert index==1890 and len({pow(25,v,p) for v in W})==3
    means=[];norms=[]
    for v in W:
        forbidden={q:{0} for q in B[p]}
        for b in P:
            if b==p:continue
            shared=B[b]&B[p]
            assert len(shared)<=1
            if not shared:continue
            coords=signature(b,c,v,tab[b])
            if coords is not None:
                for q in shared:forbidden[q].add(coords[q])
        means.append(Fraction(1,index)*prod(Fraction(q-len(xs),q) for q,xs in forbidden.items()))
        norms.append(prod(1+len(xs) for xs in forbidden.values()))
    assert norms==[192,180,240]
    lo=(p-3)*prod(means)-(2*isqrt(p)+4)*prod(norms)
    n=876522689986617670160488439
    assert n<lo<n+1
    print("compatible largest-prime labels, character-sum lower bound",n)

def endpoint_criterion():
    """At the 10 endpoint the sole unsettled test is on p0 itself."""
    p0=23792163643711
    c=(1,0)
    neighbours={23311,169831,34651,30516557898331}
    assert {p for p in P if p!=p0 and B[p]&B[p0]}==neighbours
    labels37=(5262956928906,14232603128720,5572342457803,21146140123425,11616137225360)
    for case,W in enumerate(QUADS):
        answers=[]
        # Any nonmaximal phase mask is strictly worse in the surrogate:
        # adding one active event decreases Z by a positive amount.
        full=(1<<len(W))-1
        constraints=[(p,local_masks(p,c,W)) for p in P]
        rows=sorted(((p,ms) for p,ms in constraints if full not in ms),key=lambda v:WIDTH[v[0]])
        def visit(j,sets,masks):
            value0=sum(Z(s) for s in sets)
            if value0>144*B10:return
            if j==len(rows):
                assert value0==144*B10
                answers.append(dict(masks))
                return
            low=value0
            for p,ms in rows[j:]:
                costs=[Z(tuple(q for q in s if q!=p))-Z(s) for s in sets]
                low+=min(sum(x for i,x in enumerate(costs) if not m>>i&1) for m in ms)
            if low>144*B10:return
            p,ms=rows[j]
            for m in ms:
                visit(j+1,[s if m>>i&1 else tuple(q for q in s if q!=p) for i,s in enumerate(sets)],masks+[(p,m)])
        visit(0,[P]*len(W),[])
        assert len(answers)==(1,2)[case]
        assert all(d.get(23311,full)==5 and d.get(169831,full)==d.get(p0,full)==full for d in answers)
        fixed={int(q):z for q,z in DATA["upper_tables_higher_classes"][case].items()}
        raw={}
        for q,mask in [(23311,5),(169831,15)]:
            candidates=fast_phase(q,c,W[0])
            right=[z for z in candidates if sum((signature(q,c,v,z) is not None)<<i for i,v in enumerate(W))==mask]
            assert right==[fixed[q]]
            raw[q]=[signature(q,c,v,right[0]) for v in W]
        forbidden=[{sig[37] for sig in (raw[q][i] for q in raw) if sig is not None} for i in range(4)]
        assert forbidden==([{34,31},{3},{17,31},{3}] if not case else [{34,33},{26},{17,33},{26}])
        signs11=[[signature(34651,c,v,z) for v in W] for z in (3015,29373)]
        assert [[(None if a is None else a[11]) for a in row] for row in signs11]==[[7,None,None,None],[3,None,None,None]]
        ds=[[signature(30516557898331,c,v,z)[37] for v in W] for z in labels37]
        assert all(len({row[i] for row in ds})==5 and all(row[i] not in forbidden[i] for row in ds) for i in range(4))
        assert all(B[p].isdisjoint(B[34651]) for p in P if p not in (34651,p0))
        assert {p for p in P if p!=30516557898331 and B[p]&B[30516557898331]}=={23311,169831,p0}
        full_score=sum(Z(tuple(p for p in P if p==p0 or signature(p,c,v,fixed[p]) is not None)) for v in W)
        assert full_score==144*B10
        print("one-prime endpoint reduction",W,"optimal mask patterns",len(answers),"rigid mod-37 exclusions",forbidden)

def quantifier_checks():
    assert [tuple(value(7,c,3*t,t) for c in CLASSES) for t in (1,2)]==[(5,4,3,2),(3,6,1,4)]
    counts=Counter((315%order(9,p)==0,315%order(25,p)==0) for p in S)
    assert counts=={(True,True):10,(True,False):11,(False,True):14}
    assert (order(9,379),order(25,379))==(189,21)
    assert ray_orders(379,(3,1))==(63,21)
    assert ray_orders(7,(1,1))==ray_orders(7,(1,2))==(3,3)
    assert [value(7,(0,0),t,t) for t in (1,2)]==[6,6]
    assert [value(7,(0,0),t,2*t) for t in (1,2)]==[4,1]
    L=lcm(315,*(h for p in S for h in ray_orders(p,(3,1))))
    all_tabs=DATA["two_phase_upper_tables"]+DATA["upper_tables_higher_classes"]
    cases=((0,0),(0,1),(1,0),(1,0),(1,1))
    first=[]
    for c,raw,expected in zip(cases,all_tabs,(1366,1366,314,554,512),strict=True):
        tab={int(p):z for p,z in raw.items()}
        t=next(n for n in range(1,expected+1) if gcd(n,L)==1 and all(value(p,c,3*n,n)!=z for p,z in tab.items()))
        assert t==expected
        first.append(t)
    print("first positive unit avoiders of the five independent tables",first)


def unchanged_masks_test():
    rows=(
        ((0,0),PAIR,DATA["two_phase_upper_tables"][0],396,211,12,A,
         Fraction(1613611443054150055603832138604078126130908100392586011737537411,
                  4563519162075909115884906984983940257611382655798125317324800000000)),
        ((0,1),PAIR,DATA["two_phase_upper_tables"][1],515,211,12,A,
         Fraction(1613611443054150055603832138604078126130908100392586011737537411,
                  4563519162075909115884906984983940257611382655798125317324800000000)),
        ((1,1),TRIPLE,DATA["upper_tables_higher_classes"][2],395,272,2,C11,
         Fraction(18464006334235518122342189414894589258378548355494234484467233,
                  48064843026493950178880386068696592991045812694170069893120000000))
    )
    for c,W,raw,z,phase,digit,goal,gap in rows:
        table={int(p):v for p,v in raw.items()}
        old=[signature(547,c,v,table[547]) is not None for v in W]
        table[547]=z
        assert old==[signature(547,c,v,z) is not None for v in W]
        assert signature(547,c,phase,z)[13]==signature(1171,c,phase,table[1171])[13]==digit
        val=sum(direct_measure(c,v,table) for v in W)/144
        base=sum(Z(tuple(p for p in P if signature(p,c,v,table[p]) is not None)) for v in W)/144
        assert base==goal and val==goal+gap and gap>0
        print("same global masks but larger actual measure",c,"gap",gap)


def check_reference(path):
    spec=importlib.util.spec_from_file_location("frozen_fibrekit",path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()=="ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674"
    points=0;fibres=0
    for p in S:
        if p>883:continue
        m,n=mod.periods(p)
        assert (m,n)==(order(9,p),order(25,p))
        for c in CLASSES:
            original=[set() for z in range(p)]
            for u in range(m):
                for v in range(n):
                    x=u+c[0]*((m+1)//2);y=v+c[1]*((n+1)//2)
                    original[value(p,c,x,y)].add((u,v))
            for z,g in enumerate(original):
                assert g==set(mod.fibre(p,c,z))
                fibres+=1;points+=len(g)
    assert (points,fibres)==(108212,12924)
    assert set(mod.fibre(7,(0,1),0))=={((1+2*v)%3,v) for v in range(3)}
    G=set(mod.fibre(19,(0,0),2))
    assert G=={(0,0),(2,8),(5,5),(7,2),(8,4)}
    projection={(x%3,y%3) for x,y in G}
    block={(x,y) for x,y in G if x%3==y%3==2}
    assert len(projection)==4 and len(block)==2
    print("native reference:",points,"points,",fibres,"fibres; 19 full/projection/block = 5/4/2")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fibrekit")
    parser.add_argument("--core",action="store_true",help="check support, lift, stride, fixed slopes and the 16-point lower proof")
    args=parser.parse_args()
    check_tail()
    collisions()
    small_box_check()
    if args.fibrekit:check_reference(args.fibrekit)
    if not args.core:
        zero_directions()
        all_directions()
        check_two_phase()
        higher_classes()
        endpoint_criterion()
        reconstruction_labels()
        check_panels()
        check_witnesses()
        quantifier_checks()
        unchanged_masks_test()
        more_controls()
        five_direction_lower()
        inclusion_minimal_102()
        cylinders()
        all_cylinder_moduli()
        large_label_count()
        finite_layers()
        for c,sets,k in zip(CLASSES,((PAIR,),(PAIR,),QUADS,(TRIPLE,)),(24,24,48,8),strict=True):
            for W in sets:count_heads(c,W,k)
    print("PASS")
