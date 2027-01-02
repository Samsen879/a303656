#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/audit.py .work/model .work/inert.bin .work/cyclo.csv"""
import csv
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4/tools"))
import fibrekit as fk

Q = 1 << 64
THETA = ("0/1", "1/20", "1/10", "1/6", "1/5", "1/4", "1/3", "2/5", "1/2", "3/5")
GROUPS = ("all", "sf", "sf7", "sf31", "sf7-251", "sf31-997")
D_END = (2001, 10000, 30000, 50000, 100000)
E_BEG = (1, 2, 3, 10, 30, 100, 1000)
P_END = (100000, 1000000, 10000000, 100000000, 1000000000, 2000000000, 4000000000)


def read(path):
    with Path(path).open(encoding='ascii') as f:
        yield from csv.DictReader(f)


@lru_cache(maxsize=101000)
def mask_phi(d):
    a = fk.factorize(d)
    sf = all(e == 1 for e in a.values())
    mask = sum(1 << i for i, ok in enumerate((
        True, sf, sf and min(a)>7, sf and min(a)>31,
        sf and min(a)>7 and max(a)<=251, sf and min(a)>31 and max(a)<=997,
    )) if ok)
    return mask, prod((p-1) * p**(e-1) for p,e in a.items())


def small(prefix, binary):
    # Independent, direct integer powers, all primes p in [7,100000].
    alpha = list(map(Fraction, THETA))
    ps = fk.primes_upto(100000)[3:]
    counts = Counter()
    dmod = {}
    pmod = {}
    overlap = []
    with open(binary, 'rb') as f:
        for p in ps:
            m = (p-1)//2
            sign = 0
            equal = 0
            if p % 4 == 3:
                h,g = fk.periods(p)
                assert struct.unpack('<III', f.read(12)) == (p,h,g)
                sign = 1 + int(pow(5,g,p)==p-1)
                if h==g:
                    equal = h
                    overlap.append((p,equal,sign))
            counts[sign] += 1
            # Find every odd d>1 dividing m by trial, without the C++ factor sieve.
            ds = set()
            for i in range(1,isqrt(m)+1):
                if m % i == 0:
                    ds.update((i,m//i))
            for d in ds:
                if d==1 or d%2==0:
                    continue
                mask,phi = mask_phi(d)
                exact = Q*phi**2//m**2
                rough = Q*d**2//(p-1)**2
                if sign:
                    t = max(j for j,a in enumerate(alpha)
                            if d**a.denominator <= p**(a.denominator-a.numerator))
                    r = pmod.setdefault((THETA[t],mask,sign),[0,0,0])
                    r[0] += 1
                    r[1] += exact
                    r[2] += d == equal
                di = min(x for x in D_END if x>=d)
                ei = max(y for y in E_BEG if y<=m//d)
                r = dmod.setdefault((di,ei,mask,sign),[0,0,0])
                r[0] += 1
                r[1] += exact
                r[2] += rough
    n = {int(r['sign']):int(r['primes']) for r in read(prefix+'_n.csv') if int(r['p_hi'])==100000}
    assert n == counts
    assert pmod == {(r['theta'],int(r['mask']),int(r['sign'])):
                    [int(r[k]) for k in ('trials','exact_q64','observed')]
                    for r in read(prefix+'_p.csv') if int(r['p_hi'])==100000}
    assert overlap == [tuple(map(int,r.values())) for r in read(prefix+'_overlap.csv') if int(r['p'])<=100000]
    # d bins extend across p. Check the full d-model on a dedicated 10^5 run.
    if Path(binary).stat().st_size == 12*(counts[1]+counts[2]):
        assert dmod == {tuple(int(r[k]) for k in ('d_hi','e_lo','mask','sign')):
                        [int(r[k]) for k in ('trials','exact_q64','rough_q64')]
                        for r in read(prefix+'_d.csv')}
        print('small d-model bins',len(dmod))
    print('p<=100000',len(ps),dict(counts),'p-model bins',len(pmod),'overlap',len(overlap))


def sample(binary):
    n,tail = divmod(Path(binary).stat().st_size,12)
    assert not tail
    take = sorted(set(range(0,n,65521))|{n-1})
    with open(binary,'rb') as f:
        for i in take:
            f.seek(12*i)
            p,h,g = struct.unpack('<III', f.read(12))
            assert fk.is_inert(p) and fk.periods(p)==(h,g)
            assert (p%5 in (2,3)) == (pow(5,g,p)==p-1)
    print('rows',n,'sampled',len(take))


def trial(n, primes):
    factors = {}
    for p in primes:
        if p*p>n:
            break
        while n%p==0:
            factors[p] = factors.get(p,0)+1
            n //= p
    if n>1:
        assert n<=primes[-1]**2, ('increase trial limit',n)
        factors[n] = factors.get(n,0)+1
    return factors


def cyclo_pairs(path):
    # Independent factorization by trial. No probable primes in the output.
    primes = fk.primes_upto(5300000)
    prev = 0
    for r in read(path):
        d,g,n = map(int,r.values())
        assert prev<d<=100000 and d%2 and g>1 and g%n==0
        prev = d
        f = trial(g,primes)
        assert prod(p**k for p,k in f.items())==g
        for p,k in f.items():
            j = 0
            while n%p==0:
                n//=p
                j+=1
            if p<=d or d==1:
                assert d%p==0 or (d,p,k,j)==(1,2,3,1)
                continue
            assert (p-1)%(2*d)==0 and p>5
            # Every p>d counted is primitive for both bases.
            for a in (9,25):
                assert pow(a,d,p)==1 and all(pow(a,d//q,p)!=1 for q in fk.factorize(d))
            assert (j==k if pow(5,d,p)==p-1 else j==0)
            yield d,p,(p-1)//(2*d),k,int(j>0)
        assert n==1


def cyclo(prefix,path):
    # Independently divide x^d-1 by all previously computed Phi_j(x), j|d, j<d.
    table = {int(r['d']):(int(r['gcd9_25']),int(r['gcd9_minus5'])) for r in read(path)}
    c = {}
    for d in range(1,2002,2):
        divs = [j for j in c if d%j==0]
        c[d] = [(a**d-1)//prod(c[j][k] for j in divs) for k,a in enumerate((9,25,-5))]
        a,b,h = c[d]
        assert (gcd(a,b),gcd(a,h))==table.get(d,(1,1))
    pairs = list(cyclo_pairs(path))
    overlap = sorted((p,d,1+z) for d,p,e,k,z in pairs if p%4==3 and p<=4000000000)
    assert overlap == [tuple(map(int,r.values())) for r in read(prefix+'_overlap.csv')]
    assert len(set(p for d,p,e,k,z in pairs))==len(pairs)
    print('gcd rows',len(table),'pairs',len(pairs),'overlap',len(overlap),
          'largest p',max(p for d,p,e,k,z in pairs),'largest e',max(e for d,p,e,k,z in pairs))


if __name__ == '__main__':
    small(*sys.argv[1:3])
    sample(sys.argv[2])
    if len(sys.argv)==4:
        cyclo(sys.argv[1],sys.argv[3])
    print('PASS')
