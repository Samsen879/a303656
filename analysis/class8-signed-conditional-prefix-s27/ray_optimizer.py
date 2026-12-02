"""Directed rational optimization along a centered phase contrast."""
from fractions import Fraction as F
from itertools import combinations


def contract(matrix, score):
    return sum(x*y for row, weights in zip(matrix,score) for x,y in zip(row,weights))


def negated(score):
    return tuple(tuple(-x for x in row) for row in score)


def sym_outer(g, h):
    return tuple(tuple((a*d+b*c)/2 for a,c in zip(g,h)) for b,d in zip(g,h))


def upper_margin(tables, envelopes, score, divisor):
    total=F(0)
    for (b,i),weight in envelopes.items():
        losses=[]
        for k in (0,2):
            losses.append(sum(sum(sorted(max(0,a*s) for a,s in zip(row,weights))[-2:])
                              for row,weights in zip(tables[b,i,k],score)))
        total+=weight*max(losses)/divisor
    return total


def lower_contraction(prefix, tables, envelopes, score, divisor):
    return contract(prefix,score)-upper_margin(tables,envelopes,negated(score),divisor)


def at(line,t):
    a,b=line
    return a+b*t


def intersect(line,other):
    a,b=line
    c,d=other
    if b!=d:
        return (c-a)/(b-d)


def top_two_sum(rows,t):
    total_a=total_b=F(0)
    for row in rows:
        first,second=sorted(row,key=lambda l:at(l,t))[-2:]
        total_a+=first[0]+second[0]
        total_b+=first[1]+second[1]
    return total_a,total_b


def split_intervals(lines, limit):
    points={F(0),limit}
    for rows in lines.values():
        for row in rows:
            for left,right in combinations(row,2):
                crossing=intersect(left,right)
                if crossing is not None and 0<crossing<limit:
                    points.add(crossing)
    points=sorted(points)
    return list(zip(points,points[1:]))


def optimize_ray(prefix, tables, envelopes, g, limit, divisor):
    """Maximize the directed drop for v = 1 - t*g, exactly for 0 <= t <= limit."""
    one=tuple(F(1) for _ in g)
    H=contract(prefix,sym_outer(g,one))
    Q=contract(prefix,sym_outer(g,g))
    lines={
        ty:tuple(tuple((-k*(x+y),k*x*y) for k,x in zip(row,g))+((F(0),F(0)),)*2
                 for row,y in zip(matrix,g))
        for ty,matrix in tables.items()
    }
    best=(F(0),F(0))
    pieces=0
    for left,right in split_intervals(lines,limit):
        midpoint=(left+right)/2
        typed={ty:top_two_sum(rows,midpoint) for ty,rows in lines.items()}
        points={left,right}
        for b,i in envelopes:
            crossing=intersect(typed[b,i,0],typed[b,i,2])
            if crossing is not None and left<crossing<right:
                points.add(crossing)
        points=sorted(points)
        for lower,upper in zip(points,points[1:]):
            pieces+=1
            mid=(lower+upper)/2
            hit0,hit1=F(0),F(0)
            for (b,i),weight in envelopes.items():
                a,d=max((typed[b,i,0],typed[b,i,2]),key=lambda l:at(l,mid))
                hit0+=weight*a/divisor
                hit1+=weight*d/divisor
            const=2*H-hit0
            slope=-Q-hit1
            candidates=[lower,upper]
            if slope<0:
                critical=-const/(2*slope)
                if lower<critical<upper:
                    candidates.append(critical)
            for t in candidates:
                best=max(best,(t*(const+slope*t),t))
    value,step=best
    weight=tuple(1-step*x for x in g)
    score=tuple(tuple(1-x*y for x in weight) for y in weight)
    assert lower_contraction(prefix,tables,envelopes,score,divisor)==value
    return value,step,pieces
