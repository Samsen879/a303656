#!/usr/bin/env python3
from fractions import Fraction as F
from math import ceil, floor, gcd

G, L = 216*65, 864*65


def edges(T, theta, delta):
    return ceil(T*(-delta-theta)), floor(T*(delta-theta))


def counts(a, phase, g):
    out = []
    for l, shared in ((32,g),(27,1),(5,1),(13,1)):
        n = 0
        inv = pow(a//shared,-1,l)
        for B in range(l*shared):
            if gcd(B,shared)>1:
                continue
            for C in range(l*shared):
                if (4+B*C)%shared:
                    continue
                E = ((4+B*C)//shared)*inv%l
                if l==32:
                    good = C%4==E%4==0
                    if good:
                        z = 9*(a*a+B*B)+(C*C+E*E)//4-12
                        good = z%8==phase%8
                else:
                    z = 9*(a*a+B*B)+(C*C+E*E)*pow(4,-1,l)-12
                    good = z%27==phase%27 if l==27 else z*(z+24)%l==0
                n += good
        out.append(n)
    return tuple(out)


if __name__ == '__main__':
    for phase,g,aa in ((73,2,(58,56102)),(181,4,(182524,210596))):
        assert all(counts(a,phase,g)==(64*g,36,15,48) for a in aa)
    first,last = edges(32,F(1,32),F(1,16))
    assert (first,last)==(-3,1)
    assert [F(1+j,32) for j in range(first,last+1)] == [
        -F(1,16),-F(1,32),F(0),F(1,32),F(1,16)
    ]
    assert F(64*36*15*48,L)==F(384,13)
    print('Both shared local count tables and both closed-strip edges passed')

