"""Recheck fixed holes for partners changing both true exponents."""
import csv
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import sys

N = 20_000_000_000
S = isqrt(N)
ss = bytearray(b'\1')*(S+1)
ss[:2] = b'\0\0'
for i in range(2,isqrt(S)+1):
    if ss[i]:
        ss[i*i::i] = b'\0'*((S-i*i)//i+1)
primes = [i for i in range(2,S+1) if ss[i]]

def prime(q):
    if q <= S:
        return bool(ss[q])
    m = isqrt(q)
    for p in primes:
        if p > m:
            break
        if q%p==0:
            return False
    return True

def p1(r):
    while r%2==0:
        r//=2
    while r%5==0:
        r//=5
    z = isqrt(r)
    if z*z==r:
        return True
    if r%4!=1:
        return False
    if prime(r):
        return True
    for s in range(3,z+1,2):
        q,t = divmod(r,s*s)
        if t==0 and q%4==1 and prime(q):
            return True
    return False

@lru_cache(maxsize=None)
def norm_small(h):
    return any(isqrt(h-a*a)**2==h-a*a for a in range(isqrt(h//2)+1))

weights = [(3**c+5**d,c,d) for c in range(23) for d in range(16)
           if 3**c+5**d<N]

def search(n, bound, need_p1_h):
    rows = [(n-w,c,d) for w,c,d in weights if w<n]
    p1_cached = lru_cache(maxsize=None)(p1)
    for (r,c,d),(R,C,D) in combinations(rows,2):
        if c==C or d==D:
            continue
        h=gcd(r,R)
        if not 1<h<min(r,R) or (bound and h>bound):
            continue
        if need_p1_h and not p1_cached(h):
            continue
        first = p1_cached(r//h)
        if not (first or p1_cached(R//h)):
            continue
        if norm_small(h):
            return (r,c,d,R,C,D,h) if first else (R,C,D,r,c,d,h)

def certify_sharp_cap():
    """All genuinely two-axis proper gcds up to the proposed sharp cap."""
    n=3379129346
    rows=[(n-w,c,d) for w,c,d in weights if w<n]
    assert len(rows)==280
    p1_cached=lru_cache(maxsize=None)(p1)
    checked=nonnorm=bad_quotient=0
    found=[]
    for (r,c,d),(R,C,D) in combinations(rows,2):
        if c==C or d==D:
            continue
        h=gcd(r,R)
        if not 1<h<min(r,R) or h>7858:
            continue
        checked+=1
        if not norm_small(h):
            nonnorm+=1
        elif not (p1_cached(r//h) or p1_cached(R//h)):
            bad_quotient+=1
        else:
            found.append((h,r,c,d,R,C,D))
    assert (checked,nonnorm,bad_quotient)==(34572,8775,25796)
    assert found==[(7858,3379128592,6,2,3376999074,11,9)]
    assert p1(7858) and p1(3379128592//7858)
    print('PASS sharp cap 7858, even allowing arbitrary norm h rather than P1(h)')

def main():
    with Path(sys.argv[1]).open() as f:
        old=list(csv.DictReader(f))
    assert len(old)==2387
    single=[int(r['n']) for r in old if r['c']==r['C'] or r['d']==r['D']]
    fixed={}
    retry=[]
    for n in single:
        got=search(n,1098,True)
        if got is None:
            retry.append(n)
            continue
        fixed[n]=got
        print('strict within original cap',n,*got)
    print('original one-axis picks',len(single),'strict misses at 1098',retry)
    for n in retry:
        got=search(n,None,False)
        assert got is not None
        fixed[n]=got
        print('unrestricted strict',n,got)
    assert retry == [3379129346]
    for row in old:
        n=int(row['n'])
        if n not in fixed:
            continue
        r,c,d,R,C,D,h=fixed[n]
        a=next(a for a in range(isqrt(h//2)+1) if isqrt(h-a*a)**2==h-a*a)
        b=isqrt(h-a*a)
        row.update(n=n,c=c,d=d,C=C,D=D,r=r,R=R,h=h,a=a,b=b,quotient=r//h)
    assert all(int(w['c'])!=int(w['C']) and int(w['d'])!=int(w['D']) for w in old)
    assert max(int(w['h']) for w in old)==7858
    with open(sys.argv[2], 'w', newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(old[0]))
        out.writeheader()
        out.writerows(old)
    certify_sharp_cap()

if __name__=='__main__':
    main()
