"""Independent divisor aggregation of the second class-free S1 bound."""
from collections import defaultdict
from functools import cache, lru_cache
from gzip import open as gzopen
from math import isqrt
import json
import sys

GRID=10**18
DENOM=4**10


@cache
def exponents(n):
    out={}
    for q in range(3,isqrt(n)+1,2):
        while n%q==0:
            out[q]=out.get(q,0)+1
            n//=q
        if q*q>n:
            break
    if n>1:
        out[n]=1
    return out


@lru_cache(maxsize=8000)
def coefficients(value):
    # Multiplicative divisor differences of d * product(keep(q) for q|d).
    table=[(1,DENOM)]
    for q,e in exponents(value).items():
        keep=3 if q<=31 else 2
        start=table[:]
        for order in range(1,e+1):
            power=q**order
            numerator=keep*power-(4 if order==1 else keep*(power//q))
            for d,coefficient in start:
                assert coefficient*numerator%4==0
                table.append((d*power,coefficient*numerator//4))
    return table


def main(option):
    rows=defaultdict(list)
    with gzopen("code/periods.tsv.gz","rt") as source:
        next(source)
        for row in source:
            p,h,k,top,_,maximum=map(int,row.split())
            if top//2%12!=option:
                continue
            r,t=h,k
            while r%top==0:
                r//=top
            while t%top==0:
                t//=top
            primes=exponents(r).keys()|exponents(t).keys()
            early=sum(q<=31 for q in primes)
            weight=-(-(GRID*4**early*2**(len(primes)-early))//(maximum*3**early))
            rows[top].append((r,t,int(k>h),weight,max(h//r,k//t)))
    total=0
    for top,items in rows.items():
        contribution=0
        # A new weight queries the previous distribution on each congruence axis.
        prior,oriented=([defaultdict(int) for _ in (0,1)] for _ in (0,1))
        for r,t,axis,weight,length in items:
            contribution+=-(-weight//length)*GRID*DENOM
            for side,period in enumerate((r,t)):
                for divisor,coefficient in coefficients(period):
                    prev=oriented[side][divisor]
                    if side==axis:
                        prev+=prior[side][divisor]
                    contribution+=prev*coefficient*weight
                    prior[side][divisor]+=weight
                    if side==axis:
                        oriented[side][divisor]+=weight
        total+=contribution*(4 if top<=31 else 3)
    print(json.dumps(dict(shard=option,count=sum(map(len,rows.values())),rounds=len(rows),
                          numerator=total,denominator=3*GRID*GRID*DENOM)))


if __name__=="__main__":
    main(int(sys.argv[1]))
