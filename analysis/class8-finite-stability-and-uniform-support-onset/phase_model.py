"""One physical class of the joint phase series and its directed tables."""
from fractions import Fraction as F
from itertools import product

from pair_input import STATES, compatible, divisor_weight, joint_counts, kernel_numerator, valuations

COEFFICIENT_SCALE = 720
DIRECTED_SCALE = 16 * COEFFICIENT_SCALE
PREFIX_CUTOFF = 4096


def first_profile(physical_class):
    counts = tuple(sum((a*a+b*b+x-physical_class)%60==0 for a,b in product(range(60),repeat=2))
                   for x in STATES)
    total = sum(counts)
    return F(total, len(STATES)*60**2), tuple(F(x,total) for x in counts)


def kernel_tables(physical_class):
    tables={}
    for b,i,k in product((0,4),(0,2),(0,2)):
        tables[b,i,k]=tuple(tuple(kernel_numerator(b,i,k,physical_class,x,y)
                                   if compatible(b,i,k,x,y) else 0
                                   for x in STATES) for y in STATES)
    return tables


def prefix_matrix(tables, cutoff=PREFIX_CUTOFF):
    n=len(STATES)
    result=[[F(0) for _ in STATES] for _ in STATES]
    for m in range(1,cutoff+1):
        b,i,k=valuations(m)
        weight=divisor_weight(m,b)
        if not weight or i==1 or k==1:
            continue
        nums=tables[min(b,4),min(i,2),min(k,2)]
        counts,den=joint_counts(m)
        rows=[counts[x] for x in STATES]
        for p in range(n):
            for q in range(p,n):
                if nums[p][q]:
                    dot=sum(x*y for x,y in zip(rows[p],rows[q]))
                    value=weight*F(nums[p][q]*dot,COEFFICIENT_SCALE*den**2)
                    result[p][q]+=value
                    if p!=q:
                        result[q][p]+=value
    return tuple(map(tuple,result))


def center(raw, proportions):
    average=sum(a*b for a,b in zip(raw,proportions))
    return tuple(a-average for a in raw)
