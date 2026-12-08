#!/usr/bin/env python3
"""Small exact controls for W4-R05-S5. Python 3.10+, standard library.

python3 -S R05-REF-DESCENT-verify.py
python3 -S R05-REF-DESCENT-verify.py --reference '/path/to/fibrekit.py'

Optional full frozen-reference modes:
  --three-reference
  --phase-reference
  --literal 00     (also 01, 10, 11)
  --rows-reference 00 --row-anchor 0    (also other parities and anchor 26)

The abstract matching tests are marked separately from native prime tests.
The fixed integer assigned to a prime is retained across every row of an instance.
"""
import argparse
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import ceil, gcd, isqrt, lcm, prod
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location

PARITIES = tuple(product((0, 1), repeat=2))
# (prime, order of 9, order of 25, row-zero exponent for the displayed instance)
TEN = ((11,5,5,0), (71,35,5,1), (7,3,3,0), (19,9,9,1),
       (5167,369,9,4), (163,81,27,7), (271,15,27,16),
       (1171,117,45,7), (169831,9435,45,43), (487,243,27,25))
EIGHTEEN = ((7,3,3,0), (11,5,5,3), (19,9,9,7), (31,15,3,2),
            (43,21,21,7), (71,35,5,1), (127,63,21,4), (211,105,35,22),
            (379,189,21,19), (631,315,35,15), (883,63,63,31),
            (1171,117,45,34), (5167,369,9,1), (7603,3801,21,16),
            (19531,3255,7,6), (23311,11655,315,274),
            (34651,693,315,314), (169831,9435,45,20))


@lru_cache(None)
def load_reference(path):
    spec = spec_from_file_location("frozen_fibrekit",path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@lru_cache(None)
def powers(base, p):
    values = [1]
    x = base % p
    while x != 1:
        values.append(x)
        x = x * base % p
    return tuple(values)


def orders(p):
    return len(powers(9, p)), len(powers(25, p))


def value(p, c, a, b):
    return (3**c[0] * pow(9, a, p) + 5**c[1] * pow(25, b, p)) % p


def row_targets(panel):
    return {p: value(p, (0,0), 0, r) for p, h, k, r in panel}


def row(panel, targets, a, c=(0,0)):
    length = lcm(*(k for p, h, k, r in panel))
    return {b for b in range(length)
            if all(value(p, c, a, b) != targets[p] for p, h, k, r in panel)}


def certify_orders_and_controls(ref_path):
    candidates = {p:(h,k) for p,h,k,r in (*TEN, *EIGHTEEN)}
    candidates.update({103:(17,51), 151:(25,75), 439:(73,219),
                       499:(83,249), 331:(165,165), 31051:(5175,27)})
    for p, expected in candidates.items():
        assert p > 3 and p % 4 == 3
        assert all(p % i for i in range(2, isqrt(p)+1))
        assert orders(p) == expected
    if ref_path:
        fk = load_reference(ref_path)
        assert fk.CLASSES == PARITIES
        for p, expected in candidates.items():
            assert fk.is_inert(p) and fk.periods(p) == expected
        count = 0
        for p, c in product((7,11,19,31,43), PARITIES):
            h, k = orders(p)
            labels = [set() for i in range(p)]
            for a,b in product(range(h),range(k)):
                labels[value(p,c,a,b)].add((a,b))
            assert [len(s) for s in labels] == fk.fibre_counts(p,c)
            for z,s in enumerate(labels):
                assert s == set(fk.fibre(p,c,z))
                count += 1
        assert count == 444
        print("fibrekit comparison:", count, "whole native fibres")
    zero7 = {(a,b) for a,b in product(range(3), repeat=2)
             if value(7,(0,1),a,b)==0}
    assert zero7 == {(a,b) for a,b in product(range(3), repeat=2)
                     if (a-1-2*b)%3==0}
    pts = {(a,b) for a,b in product(range(9), repeat=2)
           if value(19,(0,0),a,b)==2}
    q = (len(pts),len({(a%3,b%3) for a,b in pts}),
         len(pts & set(product((0,7,8),(0,4,2)))),
         sum(a%3==b%3==2 for a,b in pts))
    assert q == (5,4,3,2)
    assert [orders(p) for p in (7,19,163)] == [(3,3),(9,9),(81,27)]
    # Fixed prime-to-3 cell on the real p=31 torus, and distinct outputs on p=19 lifts.
    pts31 = {(a,b) for a,b in product(range(15),range(3)) if value(31,(0,0),a,b)==2}
    assert pts31 == {(0,0),(6,1),(8,2)}
    zero_phases=[[(r,j) for r,j in product(range(5),range(3))
                  if value(31,(1,0),cofactor+6*r,j)==0] for cofactor in range(3)]
    assert zero_phases==[[(2,1)],[(1,0)],[(0,2)]]
    projected = {(a%3,b) for a,b in pts31}
    assert {value(7,(0,0),a,b) for a,b in projected} == {2,5,6}
    assert all(len({value(19,(0,0),a+3*j,b) for j in range(3)})==3 for a,b in projected)
    def residual(q,y,beta):
        return (y-pow(3,6,q*q)-pow(5,beta,q*q))%(q*q)
    assert [(residual(7,9,b),residual(43,49,b)) for b in (15,918,267)]==[(23,1634),(7,704),(23,0)]
    assert (267-15)%21==0 and (6*6+6*6)%49==23
    assert 75809%49==6 and 75809%(43**2)==0
    assert {(a,b) for a,b in product(powers(9,11),repeat=2) if (a+b)%11==2}=={(1,1),(4,9),(9,4)}
    print("native controls:", len(candidates),"orders; p7 zero line;",q)


def crt_pair(a, n, b, m):
    g = gcd(n,m)
    if (b-a)%g:
        return None
    reduced = m//g
    t = 0 if reduced==1 else (b-a)//g * pow(n//g,-1,reduced) % reduced
    return (a+n*t)%lcm(n,m), lcm(n,m)


def check_row_identities():
    # A small abstract donor table. A record is (digit, modulus, residue).
    # Two base classes for digit zero and a capacity test with overlaps.
    M = 3
    possible = [(0,1,0),(1,5,1),(1,7,3),(2,25,1),(2,5,1),(0,7,3)]
    comparisons = 0
    for length in range(len(possible)+1):
        for table in combinations(possible,length):
            period = lcm(*(q for r,q,a in table))
            buckets = [[(a,q) for r,q,a in table if r==s] for s in range(M)]
            cylinders = []
            for choices in product(*buckets):
                solved = (0,1)
                for a,q in choices:
                    solved = crt_pair(*solved,a,q)
                    if solved is None:
                        break
                if solved is not None:
                    cylinders.append(solved)
            for x in range(period):
                direct = {r for r,q,a in table if (x-a)%q==0} == set(range(M))
                assert direct == any((x-a)%q==0 for a,q in cylinders)
            for A in (1,5,7,25):
                total = lcm(period,A)
                for x0 in range(A):
                    base = range(x0,total,A)
                    masses = [Q(sum((x-a)%q==0 for x in base),len(base)) for a,q in cylinders]
                    assert masses == [Q(gcd(q,A),q) if (a-x0)%gcd(q,A)==0 else Q()
                                      for a,q in cylinders]
                    if sum(masses)<1:
                        assert any(all((x-a)%q for a,q in cylinders) for x in base)
                    comparisons += 1
    # A local identity permits selection of a distinguished order factor.
    # It is 3 here; it is not the maximum order prime of this four-prime family.
    # Use the actual base 25 for the active axis b and fix a=0 and c=00.
    entries = [(103,1,0),(151,2,0),(439,0,0),(499,0,425)]
    labels = {}
    for p,r,s in entries:
        h,k = orders(p)
        assert k%3==0 and k%9 and h%3
        b,period = crt_pair(r,3,s,k//3)
        assert period==k
        labels[p] = value(p,(0,0),0,b)
    all_m = prod(orders(p)[1]//3 for p,r,s in entries)
    pairs = []
    for x in (0,425,1799450):
        witnesses = []
        for r in range(3):
            b,period = crt_pair(x,all_m,r,3)
            hits = tuple(p for p,z in labels.items() if value(p,(0,0),0,b)==z)
            witnesses.append(hits)
        pairs.append(witnesses)
    assert pairs == [[(439,),(103,),(151,)],[(499,),(103,),(151,)],[(439,499),(103,),(151,)]]
    # A completely covered lower lift fibre with no single covering transversal,
    # in a pure CRT table (no claim of native realization).
    table = [(1,1,0),(2,1,0)] + [(0,5,s) for s in range(5)]
    all_x = set(range(5))
    assert all({r for r,q,a in table if x%q==a}==set(range(3)) for x in all_x)
    assert all(any({r for r,q,a in sub if x%q==a}!=set(range(3)) for x in all_x)
               for sub in combinations(table,3))
    print("row CRT:",comparisons,"lower-class tests; fixed native labels",labels,"witnesses",pairs)


def check_matchings():
    # Abstract partial injections C3 -> {0,1,2}, with two fixed suppliers 3,4
    # in a C5 digit set. Compare direct coverage with capacity and gcd collision.
    maps = [v for v in product((-1,0,1,2),repeat=3)
            if len([a for a in v if a>=0]) == len({a for a in v if a>=0})]
    total = first = all_phases = 0
    for rows in product(maps,repeat=3):
        direct = [set(v[j] for v in rows)=={0,1,2} for j in range(3)]
        surjective = all(-1 not in v for v in rows)
        disjoint = all(not any(a==b and a>=0 for a,b in zip(v,w))
                       for v,w in combinations(rows,2))
        assert all(direct) == (surjective and disjoint)
        total += 1
        first += direct[0]
        all_phases += all(direct)
    assert (len(maps),total,first,all_phases)==(34,39304,2058,12)
    # Vary periods including non-coprime and unequal ones; intersections are tested
    # in the global phase, then by gcd in the separate local coordinates.
    comparisons = 0
    for d1,d2 in product((1,3,5,9,15),repeat=2):
        for a,b in product(range(d1),range(d2)):
            brute = any(j%d1==a and j%d2==b for j in range(lcm(d1,d2)))
            assert brute == ((a-b)%gcd(d1,d2)==0)
            comparisons += 1
    # Four movers in a 3-cycle in a 5-digit abstract table. Equal-image conclusion
    # for the minimal three-mover case cannot be used for four movers.
    movers = ((0,1,2,3,4),(1,2,3,0,4),(2,3,0,1,4))
    assert all(set(w)==set(range(5)) for w in movers)
    images = [frozenset(col) for col in zip(*movers)]
    assert len(set(images[:4]))==4 and all(len(s)==3 for s in images[:4])
    # All three-phase permutations of four moving digits, with phase zero fixed.
    steps = list(permutations(range(4)))
    completions = []
    for second in steps:
        if any(a==b for a,b in zip(steps[0],second)):
            continue
        count = 0
        for third in steps:
            columns = list(zip(steps[0],second,third))
            if not all(len(set(col))==3 for col in columns):
                continue
            missing = [next(iter(set(range(4))-set(col))) for col in columns]
            assert set(missing)==set(range(4))
            count += 1
        completions.append(count)
    assert sorted(completions)==[2]*6+[4]*3
    print("abstract lifts:",total,"tables;",first,"first-phase passes;",
          all_phases,"full passes;", comparisons,"gcd comparisons")


def subgroup_control():
    p,M = 31051,23
    roots = tuple(pow(9,225*r,p) for r in range(M))
    assert len(set(roots))==M and all(pow(t,M,p)==1 for t in roots)
    v3 = sorted({v for v in powers(25,p) if v!=1 and pow(v,3,p)==1})
    assert v3 == [3087,27963]
    vals = [prod((pow((1+v)*t-v,M,p)-1)%p for t in roots if t!=1)%p for v in v3]
    assert vals == [8943,8943]
    assert all((3*sum(t*t for t in tri)-sum(tri)**2)%p for tri in combinations(roots,3))
    families = {}
    for S in combinations(range(M),3):
        if S in families:
            continue
        orb = {tuple(sorted((a*r+b)%M for r in S)) for a in range(1,M) for b in range(M)}
        vals_at_roots = []
        for g in roots[1:]:
            xs = [pow(g,r,p) for r in S]
            vals_at_roots.append(3*sum(x*x for x in xs)-sum(xs)**2)
        fingerprint = prod(vals_at_roots)%p
        for t in orb:
            families[t]=(S,len(orb),fingerprint)
    assert len(families)==1771
    orbits = sorted(set(families.values()))
    assert [(n,f) for s,n,f in orbits]==[(253,6560),(506,10846),(506,26911),(506,1798)]
    # Native lift sets; x traverses 225*r, all in the same active coset.
    for lo in ((19,151),(19,151,271)):
        A,B = (lcm(*(orders(q)[axis] for q in lo)) for axis in range(2))
        assert all(value(q,(0,0),0,0)!=10 for q in lo)
        d = 27//gcd(27,B)
        phase = [[r for r in range(M) if value(p,(0,0),225*r,B*j)==2] for j in range(d)]
        assert (A,B,phase) == ((225,225,[[0],[],[]]) if len(lo)==2 else (225,675,[[0]]))
    # F_S in Z[C_M], with the boundary S=C_M as a zero control.
    checked = 0
    for n in (3,5,7,11,13):
        for k in range(2,n+1):
            for S in combinations(range(n),k):
                coeff = [0]*n
                for r in S:
                    coeff[2*r%n]+=k
                    for s in S:
                        coeff[(r+s)%n]-=1
                assert sum(coeff)==0
                assert (len(set(coeff))==1) == (k==n)
                checked+=1
    print("resultants:",vals,orbits,";",checked,"small group-ring tests")


def lower_panels():
    nine = TEN[:-1]
    targets = row_targets(TEN)
    for data,want in [(nine,28),(TEN,27)]:
        kept = row(data,targets,0)
        assert len(kept)==want
        assert {b for b in kept if b%3!=2} == ({79} if len(data)==9 else set())
        if len(data)==10:
            assert {r:sum(b%9==r for b in kept) for r in (2,5,8)}=={2:9,5:9,8:9}
    alt = dict(targets)
    alt.update({1171:value(1171,(0,0),0,2),169831:value(169831,(0,0),0,38)})
    assert len(row(nine,alt,0))==24
    moduli = (1,3,5,9,15,27,45,135)
    for panel,wanted in ((nine,(1,2,3,4,4,10,10,24)), (TEN,(1,1,3,3,3,9,7,21))):
        profiles = []
        for vector in (targets,alt):
            survivors = row(panel,vector,0)
            profiles.append(tuple(len({b%m for b in survivors}) for m in moduli))
        assert tuple(map(min,zip(*profiles)))==wanted
        if panel==TEN:
            assert profiles[1]==wanted
    print("native minimum row-gate profiles: nine 1/2/3/4/4/10/10/24,",
          "ten 1/1/3/3/3/9/7/21 (mod 1/3/5/9/15/27/45/135)")
    J=23181795
    B9,B10 = (lcm(*(h for p,h,k,r in data)) for data in (nine,TEN))
    assert (B9,B10)==(950453595,2851360785) and J*123==B10
    assert [h//gcd(h,J) for p,h,k,r in TEN]==[1,1,1,1,41,1,1,1,1,3]
    bad = [j for j in range(123) if len({b%3 for b in row(TEN,targets,J*j)})<=1]
    assert bad==[0]
    assert [sum((Q(gcd(k,D),k) for p,h,k,r in nine if D%k),Q()) for D in (1,5)]==[Q(29,27),Q(23,27)]
    labels = row_targets(EIGHTEEN)
    assert row(EIGHTEEN,labels,0)==set()
    labels[23311]=10
    assert row(EIGHTEEN,labels,0)=={274} and row(EIGHTEEN,labels,1)=={b for b in range(315) if b%9}
    for c in PARITIES:
        for a0,b0 in ((0,0),(1,17),(-2,-3)):
            translated = {p:(3**c[0]*pow(9,a0,p)+5**c[1]*pow(25,b0-274,p)*(z-1))%p
                          for p,z in labels.items()}
            assert row(EIGHTEEN,translated,a0,c)=={b0%315}
    A,B = (lcm(*(e[i] for e in EIGHTEEN)) for i in (1,2))
    tail = sum((Q(1,max(h,k)) for p,h,k,r in EIGHTEEN if p not in {7,11,19,43}),Q())
    conservative = (1-Q(569,1323))*Q(22,25)-tail
    assert (A,B)==(19554315445665,315)
    assert tail==Q(3098101241374,A) and conservative==Q(26090215879394,76044560066475)>Q(1,3)
    assert (ceil(B*conservative),ceil(A*conservative))==(109,6708912654702)
    print("panels: nine 28/24; ten 27, bad j",bad,"; eighteen 0/1/280; sigma",conservative)


def exact_shapes():
    # Enumerate only the equality cases. Choices of the two first digits,
    # the ordered mod-9 branches and the ordered singletons exhaust them.
    arrangements = set()
    for digit7 in range(3):
        for other in set(range(3))-{digit7}:
            for x19,x5167,remaining in permutations(range(other,9,3)):
                for x163,x271,x487 in permutations(range(remaining,27,9)):
                    arrangements.add((digit7,x19,x5167,x163,x271,x487))
    assert len(arrangements)==216
    pure = [e for e in TEN if e[2] in (3,9,27)]
    assert [e[0] for e in pure]==[7,19,5167,163,271,487]
    labels = row_targets(TEN)
    # A prescribed b modulo h5 fixes at most one actual a modulo h3.
    first_axis = [{v:i for i,v in enumerate(powers(9,p))} for p,h,k,r in pure]
    def compatible_shapes(fixed_targets):
        matches = []
        for choices in sorted(arrangements):
            common = (0,1)
            for (p,h,k,_), b, a_lookup in zip(pure,choices,first_axis):
                a = a_lookup.get((fixed_targets[p]-pow(25,b,p))%p)
                common = None if a is None else crt_pair(*common,a,h)
                if common is None:
                    break
            if common is not None:
                matches.append((choices,common))
        return matches

    matches = compatible_shapes(labels)
    assert matches == [((0,1,4,7,16,25),(0,49815))]
    different_groups = labels | dict(zip((7,19,5167,163,271,487),(5,2,269,80,6,375)))
    two_rows = compatible_shapes(different_groups)
    assert two_rows == [((0,4,7,10,1,19),(26,49815)),
                         ((0,4,7,19,1,10),(46151,49815))]
    for choices,(a,period) in two_rows:
        keep = row(TEN,different_groups,a)
        assert len(keep)==36 and {b%3 for b in keep}=={2}
    assert (46151-26)%gcd(23181795,49815) != 0
    print("ten, second fixed vector: exactly two confined residues modulo 49815,",
          "26 and 46151; 36 survivors on each displayed row")
    # Independently check all phases on the fixed labels: compute masks on
    # each native row, then count the occupied residue digits in the clean cell.
    masks=[]
    for p,h,k,_ in pure:
        log={v:i for i,v in enumerate(powers(25,p))}
        native=[]
        for a_val in powers(9,p):
            b=log.get((labels[p]-a_val)%p)
            native.append(0 if b is None else sum(1<<i for i in range(b,27,k)))
        masks.append(native)
    full=(1<<27)-1
    digits=[sum(1<<i for i in range(r,27,3)) for r in range(3)]
    bad=[]
    for a in range(49815):
        clear=0
        for table in masks:
            clear |= table[a%len(table)]
        remaining=full^clear
        if sum(bool(remaining & group) for group in digits)<2:
            bad.append(a)
    assert bad==[0]
    print("ten: 216 equality shapes, one compatible shape;",
          "complete fixed-label bad class",matches[0][1])


def prefix_counts(A, ell, events):
    # An event is empty (omitted) or a pair (residue, modulus).
    pp=1
    while A%(pp*ell)==0:
        pp*=ell
    cofactor=A//pp
    ans=[0]*ell
    for s in range(cofactor):
        active=[]
        dead=False
        for a,n in events:
            n0=n
            while n0%ell==0:
                n0//=ell
            if (s-a)%n0:
                continue
            power=n//n0
            if power==1:
                dead=True
                break
            active.append((power,a%power))
        if dead:
            continue
        kept=[]
        for power,r in sorted(set(active)):
            if all((r-r0)%q for q,r0 in kept):
                kept.append((power,r))
        for digit in range(ell):
            ans[digit]+=pp//ell-sum(pp//power for power,r in kept if r%ell==digit)
    return ans


def orbit_and_prefix():
    targets = row_targets(TEN)
    rows_tested=0
    for c in PARITIES:
        for a in (0,1,2,7,11,23181795):
            for shift in (0,1):
                events = []
                z={p:(t+shift)%p for p,t in targets.items()}
                for p,h,k,_ in TEN:
                    hits=[b for b in range(k) if value(p,c,a,b)==z[p]]
                    assert len(hits)<=1
                    events.extend((b,k) for b in hits)
                kept=row(TEN,z,a,c)
                for ell in (3,5):
                    assert prefix_counts(135,ell,events)==[sum(b%ell==r for b in kept) for r in range(ell)]
                    rows_tested+=1
    # Equality in the scalar row bound, in the native unmodified model.
    assert all(orders(p)[1]==3 for p in (7,31))
    survivors={b for b in range(3) if value(7,(0,0),0,b)!=2 and value(31,(0,0),0,b)!=26}
    assert survivors=={2}
    # All-zero lower targets: two common points, same row, both orientations.
    primes = sorted({v[0] for v in (*TEN,*EIGHTEEN)})
    periods=[lcm(*(orders(p)[axis] for p in primes)) for axis in (0,1)]
    for c,axis,sign in product(PARITIES,(0,1),(-1,1)):
        coords=[((-c[i]*pow(2,-1,periods[i]))+(sign if i==axis else 0))%periods[i]
                for i in (0,1)]
        assert all(value(p,c,*coords)!=0 for p in primes)
    print("prefix counts:",rows_tested,"native comparisons; strict orbit boundary",survivors)


def compressed_head(c):
    # Coordinates on each common mod-3 cell. Count each raw fixed target vector
    # through an equivalence class of full nine-cell profiles. Keep multiplicities.
    def misses(p,n):
        total=(n//3)**2
        arrays=[[total]*9 for _ in range(p)]
        for a,b in product(range(n),repeat=2):
            arrays[value(p,c,a,b)][3*(a%3)+b%3]-=1
        return arrays
    m7,m19,m43=(misses(p,n) for p,n in ((7,3),(19,9),(43,21)))
    left={}
    max3=ties3=0
    for z7,z19,z43 in product(range(7),range(19),range(43)):
        vec=tuple(a*b*d for a,b,d in zip(m7[z7],m19[z19],m43[z43]))
        labels=(z7,z19,z43)
        count,example=left.get(vec,(0,labels))
        left[vec]=(count+1,example)
        covered=63**2-sum(vec)
        if covered>max3:
            max3,ties3=covered,0
        if covered==max3:
            ties3+=1
    # Once (a,b) mod 3 is given, the mod-5 section is exactly a 25-point plane.
    right={}
    for z11,z31 in product(range(11),range(31)):
        vec=[0]*9
        for a,b in product(range(15),repeat=2):
            if value(11,c,a,b)!=z11 and value(31,c,a,b)!=z31:
                vec[3*(a%3)+b%3]+=1
        vec=tuple(vec)
        count,example=right.get(vec,(0,(z11,z31)))
        right[vec]=(count+1,example)
    count11=max(sum(value(11,c,a,b)==z for a,b in product(range(5),repeat=2)) for z in range(11))
    max4=315**2-(63**2-max3)*(25-count11)
    max5=ties5=0
    witness=None
    for w,(countw,exw) in left.items():
        for v,(countv,exv) in right.items():
            score=315**2-sum(x*y for x,y in zip(w,v))
            if score>max5:
                max5,ties5=score,0
                witness=(exw[0],exv[0],exw[1],exv[1],exw[2])
            if score==max5:
                ties5+=countw*countv
    assert sum(n for n,z in left.values())*sum(n for n,z in right.values())==1950179
    return max3,max4,max5,ties3,ties5,witness


def all_small_heads():
    expected=((1205,38417,43790,42,21),(1673,48713,52878,3,18),
              (1701,49329,53739,1,1),(1398,42663,48657,14,7))
    for c,answer in zip(PARITIES,expected):
        *out,witness=compressed_head(c)
        assert tuple(out)==answer
        if c==(1,0):
            assert witness==(0,6,0,23,0)
            pts=[(a,b) for a,b in product(range(63),repeat=2)
                 if any(value(p,c,a,b)==0 for p in (7,19,43))]
            assert len(pts)==1701
        print("three/four/five head:",c,*out)
    print("all raw five-target labels accounted for: 7800716")


def subgrid():
    top={11:2,31:9,71:55,211:72,331:324}
    for steps,lower,expected in [((231,385),{7:5,43:7},(5,3)),
                                 ((77,1155),{7:5,43:37},(15,1))]:
        z=top|lower
        huge=tuple(lcm(*(orders(p)[axis] for p in z)) for axis in (0,1))
        assert huge==(1155,1155)
        size=tuple(n//gcd(n,s) for n,s in zip(huge,steps))
        assert size==expected
        for i,j in product(range(size[0]),range(size[1])):
            a,b=steps[0]*i,steps[1]*j
            lo=any(value(p,(0,0),a,b)==target for p,target in lower.items())
            if not lo:
                assert sum(value(p,(0,0),a,b)==target for p,target in top.items())==1
            assert (not lo)==(j==0 if size==(5,3) else i%3==0)
        assert all(value(p,(0,0),1,0)!=target for p,target in z.items())
        # Count the actual 1155-square torus via a native period in each row.
        every=(1<<1155)-1
        rows={}
        for p,lab in z.items():
            h,k=orders(p)
            log={v:i for i,v in enumerate(powers(25,p))}
            masks=[sum(1<<b for b in range(r,1155,k)) for r in range(k)]
            rows[p]=[masks[log[(lab-u)%p]] if (lab-u)%p in log else 0 for u in powers(9,p)]
        escaped=0
        for a in range(1155):
            hit=0
            for v in rows.values():
                hit|=v[a%len(v)]
            escaped+=(every^hit).bit_count()
        assert escaped==(810195 if size==(5,3) else 804994)
        print("sublattice:",size,"full escape count",escaped)



def prime_support(n):
    factors=set()
    k=2
    while k*k<=n:
        while n%k==0:
            factors.add(k)
            n//=k
        k+=1
    if n>1:
        factors.add(n)
    return factors


def historical_23(reference=None):
    # Fixed local example from ACP 4548059, REPORT section 4.2 and src/frontier.py.
    # The local factor is 23; the global largest-order-prime hypothesis fails.
    data=((5107,69,111),(8419,4209,61),(15319,7659,333),(31051,5175,27),
          (45403,22701,987),(45863,22931,997),(51199,3657,1113),(63067,31533,1371),
          (68219,34109,1483),(111919,55959,811),(129491,12949,2815),(146603,73301,3187),
          (162703,27117,3537),(167119,83559,3633),(185243,92621,4027),
          (185519,92759,4033),(213119,106559,4633),(233083,12949,1689),
          (257371,42895,1865),(301991,150995,1313),(336767,168383,7321),
          (340447,170223,2467),(345139,57523,7503))
    def first_order(base,q):
        n=q-1
        for f in prime_support(q-1):
            while n%f==0 and pow(base,n//f,q)==1:
                n//=f
        return n
    chosen=[]
    original_filter=[]
    for q in range(47,data[-1][0]+1,46):
        if q%4!=3 or any(q%i==0 for i in range(2,isqrt(q)+1)):
            continue
        h,k=first_order(9,q),first_order(25,q)
        if pow(3,(q-1)//23,q)!=1 and pow(5,(q-1)//23,q)==1 and h%(23**2):
            original_filter.append((q,h,k))
        if h%23==0 and h%(23**2) and k%23:
            chosen.append((q,h,k))
    assert tuple(chosen)==tuple(original_filter)==data
    m=lcm(*(h//23 for p,h,k in data))
    step=m*pow(m,-1,23)
    z={}
    for r,(p,h,k) in enumerate(data):
        assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
        for base,length in ((9,h),(25,k)):
            assert pow(base,length,p)==1
            assert all(pow(base,length//q,p)!=1 for q in prime_support(length))
        assert h%23==0 and h%(23**2) and k%23
        z[p]=value(p,(1,0),step*r,0)
    for r,(expected,_,_) in enumerate(data):
        assert [p for p,target in z.items() if value(p,(1,0),step*r,0)==target]==[expected]
    # At the original active cofactor, solve every native passive row without
    # enumerating the product lcm. An off-diagonal edge i -> r records a possible
    # change from supplier i's original digit, together with the passive log.
    edges = []
    options = []
    for i,(p,h,k) in enumerate(data):
        logs = {v:j for j,v in enumerate(powers(25,p))}
        target = z[p]
        out = {}
        for r in range(23):
            j = logs.get((target-3*pow(9,step*r,p))%p)
            if j is not None:
                out[r]=j
                if i!=r:
                    edges.append((i,r,j))
        assert out[i]==0
        options.append(out)
    assert edges==[(5,10,557),(8,6,369),(10,7,2031),(12,11,2201),(15,6,867),(15,13,1509)]
    if reference:
        ref = load_reference(reference)
        for (p,h,k),out in zip(data,options):
            native={(a%23,b) for a,b in ref.fibre(p,(1,0),z[p]) if a%(h//23)==0}
            assert native==set(out.items())
    assert prod(len(out) for out in options)==48
    permutations_found = [v for v in product(*options) if len(set(v))==23]
    assert permutations_found==[tuple(range(23))]
    full_B = lcm(*(k for p,h,k in data))
    assert full_B==2129618730386042157038917037013604353061698943821139305
    # Vary only the two private 997-coordinates of the same historical instance.
    special,h,k = data[5]
    assert (special,h,k,z[special])==(45863,22931,997,25474)
    m_other = lcm(*(h1//23 for q1,h1,k1 in data if q1!=special))
    B_other = lcm(*(k1 for q1,h1,k1 in data if q1!=special))
    assert m//m_other==full_B//B_other==997
    assert gcd(m_other,997)==gcd(B_other,997)==1
    passive_log = {w:i for i,w in enumerate(powers(25,special))}
    good = []
    for s in range(997):
        a = crt_pair(s,997,5,23)[0]
        t = passive_log.get((z[special]-3*pow(9,a,special))%special)
        if t is not None:
            good.append((s,t))
    assert len(good)==len(set(t for s,t in good))==21
    assert set(good[:2])=={(0,0),(17,502)} and (17,0) not in good and (0,502) not in good
    if reference:
        native={(a%997,b) for a,b in ref.fibre(special,(1,0),25474) if a%23==5}
        assert native==set(good)
    # Check all 21 full layers on one common pair of integers per digit.
    for s,t in good:
        x = crt_pair(0,m_other,s,997)[0]
        b = crt_pair(0,B_other,t,997)[0]
        for r,(q,_,_) in enumerate(data):
            a = crt_pair(x,m,r,23)[0]
            assert [p for p,lab in z.items() if value(p,(1,0),a,b)==lab]==[q]
    print("ACP historical private 997-square:",len(good),"full layers,",
          "one off-axis pair (17,502); both crossed pairs miss digit five")
    phase_step=full_B//3
    moving=[q for q,h1,k1 in data if phase_step%k1]
    assert moving==[31051,162703]
    for q in moving:
        local=[{value(q,(1,0),step*r,j*phase_step) for r in range(23)} for j in range(3)]
        assert all(a.isdisjoint(b) for a,b in combinations(local,2))
    for j,wanted in ((0,[]),(1,[3,12]),(2,[3,12])):
        bad=[r for r in range(23) if all(value(q,(1,0),step*r,j*phase_step)!=t for q,t in z.items())]
        assert bad==wanted
    assert all(28!=target for target in z.values())
    # For the displayed small common point no calculation depends on a large exponent.
    assert all(value(p,(1,0),0,1)!=target for p,target in z.items())
    assert all(not any(value(p,(1,0),step*r,b)==target for p,target in z.items())
               for b,r in product((1,2),range(23)))
    assert prime_support(data[0][2])=={3,37}
    assert orders(31)==(15,3)
    lifts=[[r for r in range(5) if value(31,(0,0),6*r,j)==2] for j in range(3)]
    assert lifts==[[0],[1],[]]
    print("ACP local 23-line certificate: 23 distinct intercepts; first passive order 111;",
          "p31 three phases",lifts)


def polynomial_remainder(a,b):
    a=list(a)
    while len(a)>=len(b):
        q=a[-1]/b[-1]
        off=len(a)-len(b)
        for i,coeff in enumerate(b):
            a[i+off]-=q*coeff
        while a and a[-1]==0:
            a.pop()
    return a


def rational_resultant(a,b):
    # Euclidean recurrence for Res(a,b), coefficients in ascending order.
    if not b:
        return Q(0)
    m,n=len(a)-1,len(b)-1
    if n==0:
        return b[0]**m
    if m<n:
        return (-1)**(m*n)*rational_resultant(b,a)
    remainder=polynomial_remainder(a,b)
    if not remainder:
        return Q(0)
    return (-1)**(m*n)*b[-1]**(m-len(remainder)+1)*rational_resultant(b,remainder)


def integer_norms():
    values=[]
    for k in (2,3,4,5):
        S=(0,1,k)
        f=[Q(0)]*(2*k+1)
        for a in S:
            f[2*a]+=3
            for b in S:
                f[a+b]-=1
        norm=rational_resultant([Q(1)]*23,f)
        assert norm.denominator==1 and norm>0
        values.append(int(norm))
    assert values==[2218786816,85429948776448,199333588762624,122479251030016]
    assert [n%31051 for n in values]==[6560,10846,26911,1798]
    cofactor=2**22*23**2
    assert [n//cofactor for n in values]==[1,139*277,89839,55201]
    assert all(n%cofactor==0 for n in values)
    factors=(139,277,89839,55201)
    assert all(all(q%i for i in range(2,isqrt(q)+1)) for q in factors)
    assert [q for q in factors if q%4==3]==[139,89839]
    # Positive arithmetic control. Its native orders are both divisible by 23.
    assert orders(139)==(69,69) and orders(89839)==(217,44919)
    for base,expected in ((6,0),(36,118)):
        terms=[pow(base,k,139) for k in (0,1,3)]
        assert (3*sum(t*t for t in terms)-sum(terms)**2)%139==expected
    assert pow(6,23,139)==1 and 6!=1 and pow(42,3,139)==1 and 42!=1
    triple=[(28-27*pow(42,i,139))%139 for i in range(3)]
    assert triple==[1,6,77]==[pow(6,i,139) for i in (0,1,3)]
    assert (3*sum(v*v for v in triple)-sum(triple)**2)%139==0
    print("integer cyclotomic norms:",values,"; cofactor quotients and p139 positive control passed")



def complete_native_state():
    # Full K test with actual lower and upper primes. This is a local test
    # at the distinguished factor 3. It does not require 3 to be globally maximal.
    selected=(103,151,439)
    z={103:47,151:119,439:2}
    lower_start=(239,1607)
    A_start=lcm(*(orders(q)[1] for q in lower_start))
    m=lcm(*(orders(p)[1]//3 for p in selected))
    assert (A_start,m)==(95557,31025) and A_start%m
    visible_x=lcm(A_start,m)
    for x_base,expected in ((0,True),(A_start,False)):
        hits=[]
        for r in range(3):
            b,_=crt_pair(x_base,visible_x,r,3)
            assert all(value(q,(0,0),0,b)!=10 for q in lower_start)
            hits.append(any(value(p,(0,0),0,b)==z[p] for p in selected))
        assert all(hits)==expected
    for lower in ((239,3851,1607),(239,3851,1607,251)):
        for q in lower:
            assert q%4==3 and all(q%i for i in range(2,isqrt(q)+1))
            assert all(v%3 for v in orders(q))
        A=lcm(*(orders(q)[1] for q in lower))
        B=lcm(*(orders(q)[0] for q in lower))
        assert (A,B)==(2388925,(95557 if len(lower)==3 else 11944625))
        m=lcm(*(orders(p)[1]//3 for p in selected))
        assert A%m==0
        ds=tuple(orders(p)[0]//gcd(B,orders(p)[0]) for p in selected)
        assert ds==((1,25,1) if len(lower)==3 else (1,1,1))
        assert all(value(q,(0,0),0,0)!=10 for q in lower)
        d=lcm(*ds)
        step=A*pow(A,-1,3)
        incidence={p:{(j,r) for j,r in product(range(d),range(3))
                      if value(p,(0,0),B*j,step*r)==z[p]} for p in selected}
        filled=[j for j in range(d) if all(any((j,r) in a for a in incidence.values()) for r in range(3))]
        assert filled==[0] and incidence[151]=={(0,2)}
        if d==25:
            assert all(value(p,(0,0),B,step*2)!=lab for p,lab in (z|{q:10 for q in lower}).items())
            # All three logs exist with distinct digits on the j=3 row.
            # Its unique fillable x-base class is incompatible with this u.
            logs=[]
            for p in selected:
                record={v:i for i,v in enumerate(powers(25,p))}
                logs.append(record[(z[p]-pow(9,3*B,p))%p])
            assert [b%3 for b in logs]==[1,2,0] and logs[1]==44
            combined=(0,1)
            for p,b in zip(selected,logs):
                combined=crt_pair(*combined,b,orders(p)[1]//3)
            assert combined==(11169,31025) and A%31025==0
        assert (len(filled)==d) == (len(lower)==4)
        assert all(value(p,(0,0),0,1)!=t for p,t in (z|{q:10 for q in lower}).items())
        print("true native local state:",ds,"filled",len(filled),"/",d)


def universal_group_control():
    # Each of the 216 possible confined shapes determines all six pure labels
    # on a given row. The frozen four hit residues determine both moving residues.
    # Fixed parities and offsets act by invertible scaling on the two phase values.
    J=23181795
    needed={}
    for digit7 in range(3):
        for other in set(range(3))-{digit7}:
            for b19,b5167,left in permutations(range(other,9,3)):
                for b163,b271,b487 in permutations(range(left,27,9)):
                    fixed=(digit7,b19,b163,b271)
                    assert fixed not in needed
                    needed[fixed]=(b5167,b487)
    assert len(needed)==216
    phase_pairs=[(pow(9,J*j,5167),pow(9,J*j,487)) for j in range(123)]
    assert len(set(phase_pairs))==123
    for c in PARITIES:
        seen=set()
        for j in range(123):
            a=J*j
            for (b7,b19,b163,b271),(b5167,b487) in needed.items():
                bs=(b7,b19,b5167,b163,b271,b487)
                primes=(7,19,5167,163,271,487)
                key=tuple(value(p,c,a,b) for p,b in zip(primes,bs))
                assert key not in seen
                seen.add(key)
        assert len(seen)==26568
    print("ten universal row control: 216 frozen-prefix keys, 123 distinct joint phases;",
          "26568 distinct six-target vectors in the displayed group for each parity")


def verify_joint_laws():
    # Check *every* five-prime output signature, separately in each mod-3 cell.
    # Table equality implies the CRT calculation for any requested set of labels.
    from collections import Counter
    for c in PARITIES:
        def signatures(n,primes):
            cells=[Counter() for _ in range(9)]
            for a,b in product(range(n),repeat=2):
                cell=3*(a%3)+b%3
                signature=tuple(value(p,c,a,b) for p in primes)
                cells[cell][signature]+=1
            return cells
        left=signatures(63,(7,19,43))
        right=signatures(15,(11,31))
        native=signatures(315,(7,19,43,11,31))
        for cell in range(9):
            expected={u+v:n*m for u,n in left[cell].items() for v,m in right[cell].items()}
            assert expected==native[cell] and sum(expected.values())==11025
    print("whole native label histograms: 36 exact CRT cell factorizations; 396900 input points")


def equality_control():
    from collections import Counter
    z11=Counter()
    pair=Counter()
    for a,b in product(range(315),repeat=2):
        if any(value(p,(1,0),a,b)==0 for p in (7,19,43)):
            continue
        i,k=(value(p,(1,0),a,b) for p in (11,31))
        z11[i]+=1
        pair[i,k]+=1
    best=max(z11.values())
    table={}
    for i in sorted(z for z,count in z11.items() if count==best):
        remaining={k:sum(v for (j,h),v in pair.items() if j!=i and h==k) for k in range(31)}
        added=max(remaining.values())
        table[i]=(added,tuple(k for k,v in remaining.items() if v==added))
    assert table=={2:(3969,(4,)),6:(4410,(23,)),7:(3969,(4,)),8:(3969,(4,23)),10:(3969,(4,23))}
    print("c10 three-zero equality cases:",table)



def literal_extremal_audit(c, ref_path):
    """Direct whole-torus oracle on all small three-head extremizers and on
    every triple that supports a five-head extremizer. Distinct target
    vectors are tested once. The formula supplies predicted counts, not inputs
    to fibrekit's native predicate. No solver or third-party package is used.
    """
    from collections import defaultdict
    from hashlib import sha256
    from struct import pack
    ref = load_reference(ref_path)

    def native_misses(p,n):
        counts=[[0]*9 for z in range(p)]
        for a,b in product(range(n),repeat=2):
            counts[value(p,c,a,b)][3*(a%3)+b%3]+=1
        return [[(n//3)**2-x for x in row] for row in counts]

    one,two,three=(native_misses(p,n) for p,n in ((7,3),(19,9),(43,21)))
    left=defaultdict(list)
    for i,j,k in product(range(7),range(19),range(43)):
        w=tuple(x*y*z for x,y,z in zip(one[i],two[j],three[k]))
        left[w].append((i,j,k))
    right={}
    for i,j in product(range(11),range(31)):
        # Compute from native 15x15 pairs directly, including p31's dependence
        # on the common modulo-3 cells.
        v=[0]*9
        for a,b in product(range(15),repeat=2):
            if value(11,c,a,b)!=i and value(31,c,a,b)!=j:
                v[3*(a%3)+b%3]+=1
        right[i,j]=tuple(v)
    right_unique=set(right.values())
    min3=min(map(sum,left))
    five_by_left={w:min(sum(a*b for a,b in zip(w,v)) for v in right_unique) for w in left}
    min5=min(five_by_left.values())
    critical=sorted((h,w,sum(w)==min3,five_by_left[w]==min5)
                    for w,heads in left.items() if sum(w)==min3 or five_by_left[w]==min5
                    for h in heads)
    classes=tuple(sum(a==v and b==u for _,_,a,b in critical) for v,u in
                  ((True,False),(True,True),(False,True)))
    print("literal start",c,"prefix-only/both/five-only",classes,"distinct triples",len(critical),flush=True)
    dig=sha256()
    ties=0
    for index,((i,j,k),w,_,_) in enumerate(critical):
        for (z11,z31),v in right.items():
            z={7:i,11:z11,19:j,31:z31,43:k}
            predicted=sum(a*b for a,b in zip(w,v))
            actual=ref.uncovered(c,z)
            assert actual==predicted,(c,z,actual,predicted)
            dig.update(pack(">5BI",i,z11,j,z31,k,actual))
            ties+=actual==min5
        if (index+1)%10==0:
            print("literal progress",c,index+1,"/",len(critical),"triples",flush=True)
    wanted=((1205,43790,21),(1673,52878,18),(1701,53739,1),(1398,48657,7))[PARITIES.index(c)]
    assert (3969-min3,99225-min5,ties)==wanted
    expected_digest = (
        "b0754ec8e71a5ca8d72d1e0e3150a7194e2354b5a4f6ede24ed2fb62a592211e",
        "86a937ee03e4a8d30eda25c8f58af25609f7f7fa4544aae026cd5dcf964e241c",
        "25163869630d654a3218737c6b81683d770961db6a8a56e0e7d471e278fd5aef",
        "a79b8657a41d3a79ac5a4aff7962522a752bbf0ebab749a75e6521c9e7119789",
    )
    assert dig.hexdigest()==expected_digest[PARITIES.index(c)]
    print("literal pass",c,"classes",classes,"vectors",341*len(critical),
          "ties",ties,"stream sha256",dig.hexdigest(),flush=True)



def native_extremum_certificate(ref_path=None):
    """Small independent global upper certificate for all five-prime labels.
    Prune with a three-prime union and a literal 15-square two-set constraint.
    Only the surviving normalized candidates need the 315-square native oracle.
    This proof does not need the nine-cell product for the five-prime count.
    """
    from collections import Counter
    if ref_path:
        ref = load_reference(ref_path)
    def literal(c,z):
        if ref_path:
            return 99225-ref.uncovered(c,z)
        return sum(any(value(p,c,a,b)==y for p,y in z.items())
                   for a,b in product(range(315),repeat=2))
    prime_order=(7,11,19,31,43)
    scalars=tuple(pow(9,60,p) for p in prime_order)
    assert scalars==tuple(pow(25,15,p) for p in prime_order)==(1,1,11,1,21)
    reps={}
    for p,u,n in ((19,11,3),(43,21,7)):
        reps[p]={}
        for i in range(p):
            orbit={(i*pow(u,t,p))%p for t in range(n)}
            if i==min(orbit):
                reps[p][i]=len(orbit)
        assert len(reps[p])==7 and sum(reps[p].values())==p
    expected=(43790,52878,53739,48657)
    expected_prefix=(43745,52878,53739,48657)
    for nclass,(c,threshold) in enumerate(zip(PARITIES,expected)):
        triples=Counter(tuple(value(p,c,a,b) for p in (7,19,43))
                        for a,b in product(range(63),repeat=2))
        small=Counter(tuple(value(p,c,a,b) for p in (7,11,31))
                      for a,b in product(range(15),repeat=2))
        n11=Counter(value(11,c,a,b) for a,b in product(range(5),repeat=2))
        delta={(i,l,h):441*sum(n for (x,y,z),n in small.items() if x!=i and y!=l and z==h)
               for i,l,h in product(range(7),range(11),range(31))}
        uncovered3={(i,j,k):sum(n for (x,y,z),n in triples.items() if x!=i and y!=j and z!=k)
                    for i,j,k in product(range(7),reps[19],reps[43])}
        prefix_min=min(uncovered3.values())
        count=0
        champions=[]
        prefix_best=0
        cache={}
        for (i,j,k),u3 in uncovered3.items():
            for l,h in product(range(11),range(31)):
                z=(i,l,j,h,k)
                upper=99225-u3*(25-n11[l])+delta[i,l,h]
                test_peak=upper>=threshold
                test_prefix=(u3==prefix_min and upper>=expected_prefix[nclass])
                if not (test_peak or test_prefix):
                    continue
                score=literal(c,dict(zip(prime_order,z)))
                cache[z]=score
                assert score<=upper
                if u3==prefix_min:
                    prefix_best=max(prefix_best,score)
                if test_peak:
                    count+=1
                    assert score<=threshold
                    if score==threshold:
                        champions.append((z,reps[19][j]*reps[43][k],3969-u3))
        ties=sum(size for z,size,hits in champions)
        assert count==(44,9,3,28)[nclass] and ties==(21,18,1,7)[nclass]
        assert prefix_best==expected_prefix[nclass]
        if c==(0,0):
            assert {hits for z,n,hits in champions}=={1203}
            assert cache[3,8,2,2,3]==43745 and cache[3,8,2,2,2]==43790
        print("pruned native certificate:",c,"global candidates",count,
              "calls incl. best-prefix test",len(cache),"global raw ties",ties,
              "best five among maximizing triples",prefix_best)



def native_gcd_collision():
    # x=a, y=b, distinguished factor 5 on a genuine lower fibre (p=823).
    # Test co-occurrence of a single digit in two tagged suppliers. They are
    # not asserted to cover a state: here there are just two suppliers.
    p,q,lower=31,271,823
    assert orders(lower)==(411,137) and all(lower%i for i in range(2,isqrt(lower)+1))
    A,B=orders(lower)
    xstep=A*pow(A,-1,5)
    assert [orders(h)[0] for h in (p,q)]==[15,15]
    assert [orders(h)[1]//gcd(orders(h)[1],B) for h in (p,q)]==[3,27]
    possible=collision=0
    for c in PARITIES:
        for r in range(5):
            left={value(p,c,xstep*r,B*j): j for j in range(3)}
            right={value(q,c,xstep*r,B*j): j for j in range(27)}
            actual={(value(p,c,xstep*r,B*j),value(q,c,xstep*r,B*j)) for j in range(27)}
            assert (len(left),len(right),len(actual))==(3,27,27)
            predicted={(z,w) for z,j in left.items() for w,k in right.items() if (j-k)%3==0}
            assert actual==predicted
            possible+=len(left)*len(right)
            collision+=len(actual)
    assert (possible,collision)==(1620,540)
    examples=[]
    for lab in (84,249):
        examples.append([j for j in range(27)
                         if value(p,(0,0),0,B*j)==2 and value(q,(0,0),0,B*j)==lab])
    assert examples==[[],[3]]
    print("native mixed periods:",possible,"individually feasible pair-digit cases,",
          collision,"actual joint hits; p31/p271 controls",examples)


def native_witness_switching(reference=None):
    """Actual powers on all 15, 15 and 75 visible triples of one state."""
    from collections import Counter

    anchors = (1123, 1723)
    movers = (211, 691, 1291, 1831, 6871)
    primes = anchors + movers
    labels = dict(zip(primes, (1090, 1682, 189, 150, 2, 482, 4810)))
    lower = (47, 83, 239, 947, 3539, 5039)
    expected_cofactors = (187, 287, 35, 115, 215, 305, 1145)
    cofactors = {p: orders(p)[0] // 3 for p in primes}
    m = lcm(*cofactors.values())
    for p, k in zip(primes, expected_cofactors):
        assert orders(p) == (3 * k, k) and k % 3
    assert m == 3707277680645
    assert [orders(p) for p in lower] == [(k,k) for k in (23,41,119,473,1769,2519)]
    assert orders(431) == (43,215) and orders(191) == (95,19)
    for p in (*primes,*lower,431,191):
        assert p % 4 == 3 and all(p % k for k in range(2,isqrt(p)+1))
    assert max(q for p in (*primes,*lower,431,191) for n in orders(p)
               for q in prime_support(n)) == 229

    oracle = {}
    if reference:
        ref = load_reference(reference)
        for p in primes+lower+(431,191):
            assert ref.is_inert(p) and ref.periods(p)==orders(p)
            for z in ({labels[p],2} if p in labels else {10}):
                oracle[p,z] = set(ref.fibre(p,(0,0),z))

    expected = {
        431: ((5,1), (1291,211,1831,691,6871)),
        191: ((1,5), (1291,211,1831,6871,691)),
        None: ((5,5), ()),
    }
    for extra, (sizes, supply) in expected.items():
        family = lower + ((extra,) if extra else ())
        A, B = (lcm(*(orders(p)[axis] for p in family)) for axis in (0,1))
        assert A % 3 and B % 3
        n = lcm(A,m)
        I, J = n//A, lcm(B,*(orders(p)[1] for p in primes))//B
        assert (I,J) == sizes
        full_labels = {**dict.fromkeys(family,10), **labels}
        assert all(value(p,(0,0),0,1) != z for p,z in full_labels.items())
        # All lower primes are frozen at the same point on these lifts, including r.
        points = {}
        incidences = {}
        for i,j,r in product(range(I),range(J),range(3)):
            a = crt_pair(A*i,n,r,3)[0]
            b = B*j
            assert a % A == b % B == 0
            assert all(value(p,(0,0),a,b) == 2 for p in family)
            points[i,j,r] = a,b
            incidences[i,j,r] = tuple(p for p in primes if value(p,(0,0),a,b)==labels[p])
            if reference:
                hits=[]
                for p,z in full_labels.items():
                    h,k=orders(p)
                    if (a%h,b%k) in oracle[p,z]:
                        hits.append(p)
                assert tuple(hits)==incidences[i,j,r]
        if extra:
            assert len(incidences) == 15 and all(len(hit)==1 for hit in incidences.values())
            suppliers = tuple(incidences[i,j,0][0] for i,j in product(range(I),range(J)))
            assert suppliers == supply
            assert all(incidences[i,j,r] == (p,) for i,j in product(range(I),range(J))
                       for r,p in ((1,1123),(2,1723)))
            # All 127 proper subsets fail on this state with the original labels.
            for k in range(len(primes)):
                for sub in combinations(primes,k):
                    assert any(set(sub).isdisjoint(hit) for hit in incidences.values())
            # Collapse the last supplier to the first class. Total individual
            # capacity is still one at digit zero, but the common lift has a hole.
            overlap = labels | {6871:2}
            digit0 = [sum(value(p,(0,0),*points[i,j,0])==z for p,z in overlap.items())
                      for i,j in product(range(I),range(J))]
            assert sum(digit0)==5 and digit0.count(0)==digit0.count(2)==1
            hole = ((4,0,0) if extra==431 else (0,3,0))
            assert points[hole] == ((193519894929669,0) if extra==431 else (0,1225626001221237))
            assert all(value(p,(0,0),*points[hole])!=z for p,z in (full_labels|overlap).items())
            if extra == 431:
                # Every viable three-prime transversal has a hidden cofactor five.
                for p in movers:
                    m_I = lcm(cofactors[p],*(cofactors[q] for q in anchors))
                    assert m_I // gcd(A,m_I) == 5
            else:
                assert all(orders(p)[1]//gcd(orders(p)[1],B) == (1 if p in anchors else 5)
                           for p in primes)
            print("fixed native witnesses:", extra, "15/15; digit zero", suppliers,
                  "all seven primes essential in this state")
            continue

        holes = {cell for cell,hit in incidences.items() if not hit}
        assert holes == {(i,j,0) for i,j in product(range(1,5),repeat=2)}
        assert points[1,1,0] == (129013263286446,21502210547741)
        # For arbitrary labels, an anchor covers exactly one whole digit or no digit.
        # Inspect the entire single-prime label partition at each remaining digit.
        for r,p in product(range(3),anchors):
            assert len({value(p,(0,0),*points[i,j,r]) for i,j in product(range(5),repeat=2)})==1
        for p in anchors:
            assert len({value(p,(0,0),*points[0,0,r]) for r in range(3)})==3
        for r,p in product(range(3),movers):
            hist = Counter(value(p,(0,0),*points[i,j,r]) for i,j in product(range(5),repeat=2))
            assert Counter(hist.values()) == ({1:5, 2:10} if r==0 else {1:25})
        best = {**{p:labels[p] for p in anchors}, **dict(zip(movers,(56,90,320,778,3826)))}
        scored = [sum(any(value(p,(0,0),*points[i,j,r])==z for p,z in best.items())
                      for i,j in product(range(5),repeat=2)) for r in range(3)]
        assert scored == [10,25,25]
        # Enumerate exactly the vectors passing each of two axial sections.
        # A single mover (691) has 15 distinct values on either section. If the
        # anchors leave two digits, each of the five movers would need both.
        def section_vectors(vertical):
            def coord(k,r):
                return points[0,k,r] if vertical else points[k,0,r]
            assert len({value(691,(0,0),*coord(k,r)) for k,r in product(range(5),range(3))})==15
            possible = set()
            for r,s,t in permutations(range(3)):
                anchor_targets = (value(anchors[0],(0,0),*coord(0,r)),
                                  value(anchors[1],(0,0),*coord(0,s)))
                for seq in permutations(range(5)):
                    mover_targets = tuple(value(p,(0,0),*coord(k,t)) for p,k in zip(movers,seq))
                    possible.add(anchor_targets + mover_targets)
            assert len(possible)==720
            return possible
        both = section_vectors(False) & section_vectors(True)
        assert len(both)==16 and tuple(labels[p] for p in primes) in both
        assert all(sum(any(value(p,(0,0),a,b)==z for p,z in zip(primes,vec))
                       for a,b in points.values())==59 for vec in both)
        print("native two-coordinate state: fixed labels 59/75, both sections full;",
              "arbitrary-label sharp upper bound 60/75 attained",scored,
              "720 vectors per section, 16 in both, all exactly 59/75")


def native_fixed_target_rows(reference=None):
    """Three specified primes, one active cofactor, all 31,025 passive rows."""
    from collections import Counter

    primes = (103,151,439)
    lower = (239,3851,1607,251)
    h = tuple(orders(p)[0] for p in primes)
    m = lcm(*h)
    assert h == (17,25,73) and m == prod(h) == 31025
    A, B = (lcm(*(orders(p)[axis] for p in lower)) for axis in (1,0))
    assert A % m == B % m == 0
    # Coefficients for the selected top family may be computed mod m.
    # Lifts which also preserve b=0 mod A exist since gcd(A,3)=1.
    b_values = [crt_pair(0,m,r,3)[0] for r in range(3)]
    assert b_values == [0,62050,31025]
    tables = [tuple(tuple(value(p,(0,0),y,b) for b in b_values) for y in range(k))
              for p,k in zip(primes,h)]
    permutations3 = list(permutations(range(3)))
    observed = Counter()
    for y in range(m):
        local = [table[y % k] for table,k in zip(tables,h)]
        for edges in permutations3:
            target = tuple(vals[r] for vals,r in zip(local,edges))
            observed[target] += 1
    histogram = Counter(observed.values())
    histogram[0] = prod(primes)-len(observed)
    assert histogram == {0:6648974,1:171854,2:6537,3:386,4:16}
    # Independent proof by local digit supports and a 3-by-3 permanent.
    profiles = []
    for table,p in zip(tables,primes):
        mask = [0]*p
        for y,vals in enumerate(table):
            for r,z in enumerate(vals):
                mask[z] |= 1<<r
        profiles.append(Counter(mask))
    reconstructed = Counter()
    for masks in product(*(prof.keys() for prof in profiles)):
        row_count = sum(all(mask & (1<<r) for mask,r in zip(masks,edges)) for edges in permutations3)
        reconstructed[row_count] += prod(prof[mask] for prof,mask in zip(profiles,masks))
    assert reconstructed == histogram
    assert sum(v*k for k,v in histogram.items()) == 6*m

    def assignments(y):
        cell = [table[y%k] for table,k in zip(tables,h)]
        return {tuple(vals[r] for vals,r in zip(cell,edges)):edges for edges in permutations3}

    exceptional = (19,51,283)
    filled = [(y,perm) for y in range(m) if (perm:=assignments(y).get(exceptional)) is not None]
    assert filled == [(1149,(1,2,0)),(10687,(2,0,1)),(14070,(2,1,0)),(26887,(1,0,2))]
    for y in (26,451,164,215):
        assert all(value(p,(0,0),y,0)!=10 for p in lower)
    if reference:
        ref=load_reference(reference)
        actual_b = [crt_pair(0,A,r,3)[0] for r in range(3)]
        for y,p,r in product((26,451,164,215),primes,range(3)):
            target = tables[primes.index(p)][y%orders(p)[0]][r]
            h0,k0=orders(p)
            assert (y%h0,actual_b[r]%k0) in ref.fibre(p,(0,0),target)
        for y,p in product((26,451,164,215),lower):
            h0,k0=orders(p)
            bad=set(ref.fibre(p,(0,0),10))
            assert all((y%h0,b%k0) not in bad for b in actual_b)
    left,right = (assignments(y) for y in (26,451))
    assert len(left) == len(right) == 6 and left.keys().isdisjoint(right)
    for prim_index,table in enumerate(tables):
        first = table[26%h[prim_index]]
        second = table[451%h[prim_index]]
        edges = [(i,j,x) for i,x in enumerate(first) for j,w in enumerate(second) if x==w]
        if prim_index < 2:
            assert {e[:2] for e in edges} == {(0,0),(1,1),(2,2)}
        else:
            assert edges == [(1,0,261)]
    left,right = (assignments(y) for y in (164,215))
    common = left.keys() & right.keys()
    assert common == {(67,91,299)}
    assert left[67,91,299] == (0,2,1) and right[67,91,299] == (0,1,2)
    print("fixed targets across real rows:",sorted(histogram.items()),
          "two lower survivors separately fillable at 26/451,",
          "common labels (67,91,299) at 164/215")


def phase_31051(reference=None, exhaustive_reference=False):
    """All genuinely native slices; a second calculation uses scaled coset pairs."""
    from collections import Counter

    p = 31051
    D = (3,9,27)
    ref = None
    if reference:
        ref = load_reference(reference)
    # F_p^* has size 2 * 3^3 * 5^2 * 23. Multipliers of two coprime-order
    # subgroups identify the corresponding target partitions after scaling.
    gen = 11
    assert 2*27*25*23 == p-1 and all(pow(gen,(p-1)//q,p)!=1 for q in (2,3,5,23))
    H = {pow(9,225*r,p) for r in range(23)}
    assert len(H)==23
    coset_counts = {3:{1:428,2:22},9:{1:78,2:72},27:{2:49,3:1}}
    for d in D:
        V = {pow(gen,((p-1)//d)*j,p) for j in range(d)}
        peaks = Counter()
        for k in range((p-1)//(23*d)):
            ratio = pow(gen,k,p)
            targets = Counter((h+ratio*v)%p for h in H for v in V)
            peaks[max(targets.values())] += 1
        assert peaks == coset_counts[d]

    def expected_hist(c,d):
        if d==3:
            return {1:139527,2:99}
        if d==9:
            return {1:138933,2:396}
        return {1:137178,2:1260,3:9} if c[0]==0 else {1:137151,2:1287}

    histograms = {}
    for c in PARITIES:
        if exhaustive_reference:
            # This path never constructs native power tables and uses only the
            # frozen function's list of points for each original target.
            if not ref:
                raise ValueError("a frozen reference is required")
            for d in D:
                histograms[c,d] = Counter()
            ref_counts = ref.fibre_counts(p,c)
            for z in range(p):
                pts = ref.fibre(p,c,z)
                assert len(pts)==ref_counts[z]
                for d in D:
                    sections = Counter((a%225,b%(27//d)) for a,b in pts)
                    histograms[c,d].update(sections.values())
        else:
            A = [3**c[0]*x%p for x in powers(9,p)]
            B = [5**c[1]*x%p for x in powers(25,p)]
            for d in D:
                histograms[c,d] = Counter()
                for u,y in product(range(225),range(27//d)):
                    labels = Counter((A[a]+B[b])%p for a in range(u,5175,225)
                                     for b in range(y,27,27//d))
                    histograms[c,d].update(labels.values())
        for d in D:
            assert histograms[c,d] == expected_hist(c,d)
            assert sum(k*v for k,v in histograms[c,d].items())==5175*27
        if exhaustive_reference:
            print("all 31051 reference fibres and local traces passed:",c,flush=True)
    witness = {(699,26),(3174,11),(4299,21)}
    assert len({b%9 for a,b in witness})==3 and all(a%225==24 for a,b in witness)
    assert {a%23 for a,b in witness}=={0,9,21}
    native = ({(a,b) for a,b in ref.fibre(p,(0,0),10887) if a%225==24} if ref else
              {(a,b) for a in range(24,5175,225) for b in range(27) if value(p,(0,0),a,b)==10887})
    assert native==witness
    print("31051 phase sweep:",coset_counts,"three arbitrary hits at cofactor 24 and target 10887,",
          "on three distinct order-three orbits")


def sharp_hand_bounds():
    """All labels in the two small hand bounds, including their zero branches."""
    from collections import Counter

    residual43 = Counter()
    overlap43 = Counter()
    total43 = Counter()
    for a,b in product(range(63),repeat=2):
        x,y,z = (value(p,(1,0),a,b) for p in (7,19,43))
        total43[z] += 1
        overlap43[z] += x==0
        residual43[z] += x!=0 and y!=0
    assert (total43[0],overlap43[0],residual43[0])==(189,63,84)
    assert Counter((total43[z],overlap43[z],residual43[z]) for z in range(1,43)) == {
        (90,18,63):14, (90,36,51):14, (90,36,48):14}
    # Recover the three signed mu_7 orbits of nonzero labels without assuming
    # where a root of a preselected polynomial occurs.
    roots = set(powers(pow(9,3,43),43))
    signed = roots | {(-v)%43 for v in roots}
    assert len(signed)==14
    assert {t*s%43 for t in (1,9,38) for s in signed} == set(range(1,43))
    assert all((pow(9,4*b,43)-pow(9,a,43))%43==z and (a-2*b)%3==0
               for z,a,b in ((1,1,17),(9,9,0),(38,12,9)))
    for c in ((0,1),(1,0)):
        n = Counter()
        intersect = Counter()
        for a,b in product(range(15),range(3)):
            z = value(31,c,a,b)
            n[z] += 1
            intersect[z] += value(7,c,a,b)==0
        three = {z:intersect[z] for z in range(31) if n[z]==3}
        assert three == ({2:1,10:1,19:1} if c==(0,1) else {0:3,16:2,18:2,28:2})
        assert max(n[z]-intersect[z] for z in range(31))==2
    assert Q(8,21)+(1-Q(8,21))*Q(3,25)+Q(1,15)==Q(274,525)<Q(853,1575)
    assert Q(87,175)+Q(2,45)==Q(853,1575)
    print("hand bounds: all 43 labels on a common 63x63 torus and all 31 labels",
          "in the two applicable parities; exact 43 incremental maxima 84 (zero), 63 (nonzero)")


def literal_ten_groups(c, reference, anchor):
    """All target vectors making the specified pure row confined, all real row phases.

    Three checks on the frozen six-prime subpanel. Direct native reference sum,
    independent native row count, and inversion of all 216 equality shapes.
    """
    from collections import Counter
    from hashlib import sha256
    from struct import pack

    ref = load_reference(reference)
    pure = [entry for entry in TEN if entry[2] in (3,9,27)]
    ps = [p for p,h,k,b in pure]
    assert ps==[7,19,5167,163,271,487]
    patterns = sorted((u,x,y,e,f,g) for u,v in permutations(range(3),2)
                      for x,y,w in permutations(range(v,9,3))
                      for e,f,g in permutations(range(w,27,9)))
    assert len(patterns)==216
    # The first log looks up native rows when a residue is prescribed, while
    # the second looks up b on a prescribed row. Both tables retain parity.
    loga = [{v:i for i,v in enumerate(powers(9,p))} for p in ps]
    aterms = [[3**c[0]*v%p for v in powers(9,p)] for p in ps]
    bterms = [[5**c[1]*v%p for v in powers(25,p)] for p in ps]
    bitrows = [{v:sum(1<<j for j in range(i,27,len(B))) for i,v in enumerate(B)}
               for B in bterms]
    J = 23181795
    A = lcm(*(h for p,h,k,b in pure))
    periods = [h for p,h,k,_ in pure]
    assert A==49815 and gcd(A,J)==405
    digits = [sum(1<<i for i in range(r,27,3)) for r in range(3)]
    counts = Counter()
    digest = sha256()
    for pos,pat in enumerate(patterns):
        lab = {p:value(p,c,anchor,b) for p,b in zip(ps,pat)}
        candidates = []
        for other in patterns:
            common = (0,1)
            for i,b in enumerate(other):
                p = ps[i]
                rhs = (lab[p]-bterms[i][b])*pow(3**c[0],-1,p)%p
                a = loga[i].get(rhs)
                common = None if a is None else crt_pair(*common,a,periods[i])
                if common is None:
                    break
            if common is not None:
                candidates.append(common[0])
        candidates.sort()
        assert anchor%A in candidates and len({a%405 for a in candidates})==len(candidates)
        local = []
        for p,Avals,Bbits in zip(ps,aterms,bitrows):
            local.append([Bbits.get((lab[p]-av)%p,0) for av in Avals])
        native_bad = []
        survivors = 0
        for a in range(A):
            union = 0
            for mask in local:
                union |= mask[a%len(mask)]
            remaining = ((1<<27)-1)^union
            survivors += remaining.bit_count()
            if sum(bool(remaining & digit) for digit in digits)<=1:
                native_bad.append(a)
        assert native_bad==candidates
        assert ref.uncovered(c,lab)==survivors
        counts[len(native_bad)]+=1
        digest.update(pack(">6HII",*(lab[p] for p in ps),survivors,len(native_bad)))
        for a in native_bad:
            digest.update(pack(">I",a))
        if (pos+1)%36==0:
            print("pure rows",c,pos+1,"/ 216 vectors passed;",sorted(counts.items()),flush=True)
    assert sum(counts.values())==216
    if anchor==0:
        assert counts=={1:216}
    if anchor==26:
        assert counts==({1:212,2:4} if c[0]==0 else {1:216})
    print("pure row raw pass",c,"anchor",anchor,"per-vector bad-row distribution",sorted(counts.items()),
          "digest",digest.hexdigest(),flush=True)


def two_lift_permutations():
    """After fixing a single lower state, targets must agree at both phases."""
    from collections import Counter
    samples = {
        (7,3): {1:6},
        (11,5): {2:10},
        (19,3): {1:6},
        (31,5): {1:20},
        (43,7): {1:14,2:14},
        (139,23): {2:46,4:46,5:46},
        (31051,23): {1:506},
    }
    for (p,M),counts in samples.items():
        root = next(x for x in range(2,p) if pow(x,M,p)==1)
        H = {pow(root,i,p) for i in range(M)}
        differences = Counter((x-y)%p for x,y in permutations(H,2))
        assert len(H)==M and 0 not in differences and Counter(differences.values())==counts
        assert max(differences.values())<=(M-1)//2
    print("two-lift digit choices: all nonzero differences, seven fields;",
          "20 distinct differences for (31,5), 506 for (31051,23)")


def named_row_gate_table():
    """All ternary-tree shapes on one real row of the nine/ten named panels."""
    def canonical(groups):
        return tuple(sorted(tuple(sorted(row)) for row in groups))
    def placements(shape,period):
        out = {shape}  # The event can be empty.
        for i,j in product(range(3),repeat=2):
            rows = [list(row) for row in shape]
            if period==3:
                rows[i] = [0,0,0]
            elif period==9:
                rows[i][j] = 0
            elif rows[i][j]:
                rows[i][j] -= 1
            out.add(canonical(rows))
        return out
    def occupied(shape,d):
        if d==1:
            return int(any(any(row) for row in shape))
        if d==3:
            return sum(any(row) for row in shape)
        if d==9:
            return sum(n>0 for row in shape for n in row)
        return sum(sum(row) for row in shape)

    shapes = {((3,3,3),)*3}
    for step,k in enumerate((3,9,9,27,27,27),1):
        shapes={s for shape in shapes for s in placements(shape,k)}
        if step>=5:
            dist = {}
            for d in (1,3,9,27):
                narrow = []
                mixed = []
                for shape in shapes:
                    n=occupied(shape,d)
                    one=placements(shape,9)
                    two={s for after_one in one for s in placements(after_one,9)}
                    w=min(occupied(s,d) for s in one)
                    ww=min(occupied(s,d) for s in two)
                    narrow.append(n)  # A clean modulo-five cell always remains.
                    mixed.append(min(n+2*w,2*n+ww))
                dist[d]=min(narrow)
                dist[5*d]=min(mixed)
            all_bounds=tuple(dist[d] for d in (1,3,5,9,15,27,45,135))
            expected = (56,(1,2,3,4,4,10,10,24)) if step==5 else (112,(1,1,3,3,3,9,7,21))
            assert (len(shapes),all_bounds)==expected
            print("single-row ternary shapes:", len(shapes),"gate profile",all_bounds)


def raw_three_heads(reference):
    """Unmodified native oracle for every raw label in all four 63-square tori."""
    from collections import Counter
    from hashlib import sha256
    from struct import pack

    ref = load_reference(reference)
    digest = sha256()
    for c,wanted,number in zip(PARITIES,(1205,1673,1701,1398),(42,3,1,14)):
        spectra = Counter()
        for i,j,k in product(range(7),range(19),range(43)):
            z={7:i,19:j,43:k}
            covered=3969-ref.uncovered(c,z)
            spectra[covered]+=1
            digest.update(pack(">5BH",*c,i,j,k,covered))
        assert sum(spectra.values())==5719
        assert max(spectra)==wanted and spectra[wanted]==number
        n11=ref.fibre_counts(11,c)
        assert {z for z,n in enumerate(n11) if n==max(n11)}=={2,6,7,8,10}
        assert max(n11)==3
        print("raw all-three pass:",c,"5719 vectors; max",wanted,
              "three/four raw maximizer counts",number,5*number,flush=True)
    assert digest.hexdigest()=="361abd69d02ecee232355b191d4956ad5da9b2282ae1d9df17bb97e662e62bf3"
    print("raw all-three native stream sha256",digest.hexdigest(),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference",help="optional path to the frozen fibrekit.py")
    parser.add_argument("--literal", choices=("00","01","10","11"), help="optional slow, native whole-torus check for one parity; needs --reference")
    parser.add_argument("--phase-reference",action="store_true",
                        help="read every target fibre directly from the reference for p=31051")
    parser.add_argument("--rows-reference",choices=("00","01","10","11"),
                        help="all 216 fixed vectors making one pure row confined, native reference")
    parser.add_argument("--row-anchor",type=int,default=0,help="initial actual row for --rows-reference")
    parser.add_argument("--three-reference",action="store_true",
                        help="test all 22,876 three-head target vectors with the native oracle")
    args=parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    if args.three_reference:
        if not args.reference or args.rows_reference or args.literal or args.phase_reference:
            parser.error("--three-reference needs --reference and a separate invocation")
        raw_three_heads(args.reference)
        return
    if args.rows_reference:
        if not args.reference or args.literal or args.phase_reference:
            parser.error("--rows-reference needs --reference and a separate invocation")
        literal_ten_groups(tuple(map(int,args.rows_reference)),args.reference,args.row_anchor)
        return
    if args.phase_reference:
        if not args.reference or args.literal:
            parser.error("--phase-reference needs --reference and a separate invocation from --literal")
        phase_31051(args.reference,exhaustive_reference=True)
        return
    if args.literal:
        if not args.reference:
            parser.error("--literal requires --reference")
        literal_extremal_audit(tuple(map(int,args.literal)),args.reference)
        return
    certify_orders_and_controls(args.reference)
    check_row_identities()
    check_matchings()
    two_lift_permutations()
    native_gcd_collision()
    native_witness_switching(args.reference)
    native_fixed_target_rows(args.reference)
    subgroup_control()
    phase_31051(args.reference)
    integer_norms()
    historical_23(args.reference)
    complete_native_state()
    lower_panels()
    named_row_gate_table()
    exact_shapes()
    universal_group_control()
    orbit_and_prefix()
    all_small_heads()
    verify_joint_laws()
    equality_control()
    sharp_hand_bounds()
    native_extremum_certificate(args.reference)
    subgrid()
    print("PASS")


if __name__=="__main__":
    main()
