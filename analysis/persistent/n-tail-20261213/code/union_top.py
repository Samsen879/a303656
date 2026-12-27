#!/usr/bin/env python3
"""Here: python3 -I -B -S code/union_top.py"""
from fractions import Fraction as F
from itertools import permutations,product
from math import prod,isqrt
from random import Random

def run():
    P=(3,5,7,11,13)
    R=Random(76514); W=0
    for _ in range(20):
        c={p:F(R.randint(1,20),R.randint(1,20)) for p in P}
        d={p:F(R.randint(1,10),20) for p in P}
        w={p:(c[p]**2+2*c[p])/p for p in P}
        b={p:(c[p]/p)**2 for p in P}
        def value(pi):
            t=0
            for p in pi[::-1]:
                t=(1+w[p]/(1-d[p]))*t+b[p]/(4*d[p]*(1-d[p]))
            return t
        first=tuple(sorted(P,key=lambda p:p*d[p]*(1+2/c[p])))
        allcost=[value(order) for order in permutations(P)]
        assert value(first)==min(allcost)
        for order in (first,tuple(reversed(first))):
            t=0
            for vector in product((0,1,2,3),repeat=5):
                a=[p for p,h in zip(order,vector) if h in (1,3)]
                y=[p for p,h in zip(order,vector) if h in (2,3)]
                if not a or not y or a[-1]!=y[-1]:continue
                z=a[-1]
                t+=prod(c[p] for p in a)*prod(c[p] for p in y)*prod(
                      1/(p*(1-d[p])) for p in set(a+y))/(4*d[z]*z)
                W+=1
            assert t==value(order)
        for p in P:
            x=F(R.randint(0,50),R.randint(1,12))
            def cost(u):
                return (1+w[p]/(1-u))*x+b[p]/(4*u*(1-u))
            a=b[p]/4; v=a+w[p]*x
            g=10**30
            s=F(isqrt(int(g*g*a/v)),g)
            t=s/(1+s)
            assert t<=F(1,2)
            for j in range(1,101):assert cost(F(j,200))+F(1,g)>=cost(t)
            assert abs(cost(t)-x-a-v-2*F(isqrt(int(g*g*a*v)),g))<=F(3,g)
    print("orders",20*120,"ordered pairs",W,"local grid",10000,"PASS")
if __name__=="__main__":run()
