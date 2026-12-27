"""Check order-cover comparisons by explicit one-period occupancy."""
from collections import Counter
from functools import cache
from math import gcd, lcm
import sys


@cache
def supply(order,inert):
    rem=(1<<order)-1
    primes=[]
    k=3
    while k*k<=rem:
        if rem%k==0:
            primes.append(k)
            while rem%k==0:
                rem//=k
        k+=2
    if rem>1:
        primes.append(rem)
    return sum((not inert or p%4==3) and next(i for i in range(1,order+1)
               if pow(2,i,p)==1)==order for p in primes)


def walk(limit,inert):
    solutions=set()
    nodes=Counter()
    upper=0
    def branch(period,live,orders):
        nonlocal upper
        nodes[len(orders)]+=1
        remaining=limit-len(orders)
        bound=period*remaining//len(live)
        upper=max(upper,bound)
        for order in range(orders[-1] if orders else 2,bound+1):
            if order<=32 and orders.count(order)>=supply(order,inert):
                continue
            common=gcd(period,order)
            expanded=lcm(period,order)
            for residue in {a%common for a in live}:
                killed=sum(a%common==residue for a in live)
                # Materialize only feasible children by using the exact occupancy count.
                left=len(live)*(expanded//period)-killed
                if not left:
                    solutions.add((*orders,order))
                elif left*order<=(remaining-1)*expanded:
                    points={a for i in range(0,expanded,period) for b in live
                            if (a:=i+b)%order!=residue}
                    assert len(points)==left
                    branch(expanded,points,(*orders,order))
    branch(1,{0},())
    return solutions,sum(nodes.values()),upper


if sys.argv[1]=="six":
    expected={(2,3,4,8,12,24)}
    result=walk(6,False)
    assert result[:2]==(expected,187)
else:
    result=walk(11,True)
    assert result==(set(),39775,40)
print(result)
