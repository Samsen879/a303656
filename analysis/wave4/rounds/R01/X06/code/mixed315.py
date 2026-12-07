"""Test the submitted directions using independent residue-support arithmetic."""
from collections import Counter
from itertools import combinations, product
from math import gcd,isqrt
import json
import sys

DIRECTIONS=((0,1),(1,0),(1,1),(1,3),(1,4),(1,9),(1,12),(1,15),
            (3,-17),(3,-10),(3,-2),(3,1),(3,2),(3,5),(3,7),
            (7,-2),(7,1),(7,3),(7,6),(7,10),(9,-7),(9,4),(9,7),
            (11,-1),(11,6),(13,-9),(13,4),(13,12),(15,2),(15,11),
            (15,14),(17,3),(17,12))
POINTS=[(r*sign*2**j,s*sign*2**j)
        for r,s in DIRECTIONS for j in range(8) for sign in (1,-1)]
PARITIES=tuple(product(range(2),repeat=2))
CUTOFF=10**6


def candidates():
    sieve=bytearray(b"\1")*(CUTOFF+1)
    sieve[:2]=bytes(2)
    for p in range(2,isqrt(CUTOFF)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((CUTOFF-p*p)//p+1)
    return [p for p in range(2,CUTOFF+1) if sieve[p]]


def parity_sign(a,p):
    return 1 if pow(a,(p-1)//2,p)==1 else -1


def values(p,c):
    e,f=parity_sign(3,p)**c[0],parity_sign(5,p)**c[1]
    return [(e*pow(9,x,p)+f*pow(25,y,p))%p for x,y in POINTS]


def zero_targets():
    count=0
    for r,s in DIRECTIONS:
        a=3**max(r,0)*5**max(-s,0)
        b=3**max(-r,0)*5**max(s,0)
        for remaining in (a+b,abs(a-b)):
            assert remaining>0
            p=2
            while p*p<=remaining:
                if remaining%p==0:
                    if p>3 and p%4==3:
                        assert pow(3,(p-1)//2,p)==pow(5,(p-1)//2,p)==1
                        count+=1
                    while remaining%p==0:
                        remaining//=p
                p=3 if p==2 else p+2
            if remaining>3 and remaining%4==3:
                assert pow(3,(remaining-1)//2,remaining)==pow(5,(remaining-1)//2,remaining)==1
                count+=1
    assert len(set(POINTS))==528
    for sign in (1,-1):
        integer_values=[9**(x+2176)*25**2176+sign*25**(y+2176)*9**2176
                        for x,y in POINTS]
        assert len(set(integer_values))==528
        assert (max(integer_values)-min(integer_values)).bit_length()==27108
    print("S4 zero targets: 33 directions, 528 distinct points, inert factor occurrences",count)


def stripped(base,primes):
    remain=base**315-1
    small=set()
    for p in primes:
        if remain%p==0:
            if p>3 and p%4==3:
                small.add(p)
            while remain%p==0:
                remain//=p
    return remain,small


def supports(modulus):
    if modulus==1:
        return
    a=[pow(9,x,modulus) for x,_ in POINTS]
    b=[pow(25,y,modulus) for _,y in POINTS]
    tables=[[(u+sign*v)%modulus for u,v in zip(a,b)] for sign in (1,-1)]
    for table in tables:
        for u,v in combinations(sorted(set(table)),2):
            d=gcd(v-u,modulus)
            if d==1:
                continue
            whole=gcd(modulus,pow(d,modulus.bit_length(),modulus))
            if whole==modulus:
                yield from supports(d)
            else:
                assert gcd(whole,modulus//whole)==1
                yield from supports(whole)
                yield from supports(modulus//whole)
            return
    yield modulus,tables


def peak(table,indices):
    return max(Counter(table[i] for i in indices).values())


def certificate(base,root_sign,order):
    primes=candidates()
    remainder,small=stripped(base,primes)
    pieces=[]
    # A factor at its first occurrence divides the corresponding cyclotomic value.
    # Successive exact divisibility assigns repeated prime powers conservatively.
    root=isqrt(base)
    for sign in (1,-1):
        for h in range(1,316,2):
            if 315%h:
                continue
            piece=gcd(remainder,abs((sign*root)**h-1))
            remainder//=piece
            pieces.append((sign,h,piece))
    assert remainder==1
    modulus=next(m for s,h,m in pieces if (s,h)==(root_sign,order))
    rows=[[i for i,v in enumerate(values(7,c)) if v!=z]
          for c,z in product(PARITIES,range(7))]
    costs=[0]*28
    blocks=0
    for block,tables in supports(modulus):
        blocks+=1
        k=0
        while (CUTOFF+1)**(k+1)<=block:
            k+=1
        for j,indices in enumerate(rows):
            costs[j]+=k*max(peak(table,indices) for table in tables)
    print(json.dumps(dict(base=base,sign=root_sign,order=order,blocks=blocks,
                          costs=costs,small=sorted(small))))


def known():
    primes=candidates()
    small=set().union(*(stripped(base,primes)[1] for base in (9,25)))
    assert len(small)==26
    matrices={c:{p:values(p,c) for p in small} for c in PARITIES}
    scores=[]
    for c,z in product(PARITIES,range(7)):
        m=matrices[c]
        left=[i for i,y in enumerate(m[7]) if y!=z]
        scores.append(len(left)-sum(peak(t,left) for p,t in m.items() if p!=7))
    print(json.dumps(dict(small=sorted(small),residual=scores)))


if __name__=="__main__":
    if sys.argv[1]=="certificate":
        certificate(*map(int,sys.argv[2:]))
    else:
        globals()[sys.argv[1]]()
