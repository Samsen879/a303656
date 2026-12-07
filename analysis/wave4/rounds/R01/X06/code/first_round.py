"""Compute the six-prime first round by exact integer polynomial convolution."""
from fractions import Fraction
from itertools import product


def characteristic(base,scale,p):
    table=bytearray(2*p)
    x=scale%p
    while not table[2*x]:
        table[2*x]=1
        x=x*base%p
    return table


def mass(p,c):
    a=characteristic(9,3**c[0],p)
    b=characteristic(25,5**c[1],p)
    packed=(int.from_bytes(a,"little")*int.from_bytes(b,"little")).to_bytes(4*p,"little")
    counts=[packed[i]+256*packed[i+1] for i in range(0,4*p,2)]
    assert sum(counts)==sum(a)*sum(b)
    return Fraction(max(x+y for x,y in zip(counts[:p],counts[p:])),sum(counts))


if __name__=="__main__":
    scores=[sum(mass(p,c) for p in (7,19,163,487,1459,39367))**2*Fraction(4,3)
            for c in product(range(2),repeat=2)]
    assert list(map(str,scores))==["885326682724/7625597484987","21339366400/94143178827",
                                 "331240000/1162261467","1210875758404/7625597484987"]
    print("S1 first-round true four-class costs",*scores)
