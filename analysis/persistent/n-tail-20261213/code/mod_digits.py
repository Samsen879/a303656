#!/usr/bin/env python3
"""Here: python3 -I -B code/mod_digits.py"""
# Countercheck for LOG's rejected small-digit injection, not used to certify any prime.
from itertools import product

for L,b in ((3,1),(9,2)):
    M=3**L
    U=3**(b+1)
    J=(L+b)//(b+1)
    Y=25**L
    assert (Y-1)%U==0 and (Y-1)%(3*U)!=0
    values=[]
    for base in [Y,Y-1]:
        S={sum(c*pow(base,j,M) for j,c in enumerate(v))%M
           for v in product(range(U),repeat=J)}
        values.append(len(S))
    print(L,U,J,values)
    assert values==([27,27] if L==3 else [11115,19683])
